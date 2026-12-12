"""Enumerate direct consumers in the archived mounted ELF tree. Keep names private."""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from elftools.elf.elffile import ELFFile

PM = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PM / "task9/evidence"))
from dependencies import symbols

raw = Path("temp/private/weekend")
mirror = Path("temp/task3c/mirror")
aliases = json.loads(Path("temp/task4/joined.private.json").read_text())["alias"]
target = next(path for path, key in aliases.items() if key == "L1252")
old = mirror / target[1:]
with old.open("rb") as f:
    soname = next(
        t.soname
        for t in ELFFile(f).get_section_by_name(".dynamic").iter_tags("DT_SONAME")
    )
definitions, _ = symbols(old)


def family(s):
    prefix = s.partition("@")[0].split("_")[0]
    for group, prefixes in [
        ("Provider and algorithm selection", "ENGINE OSSL OPENSSL EVP"),
        (
            "Low-level digest or cipher",
            "AES BF CAST CMAC DES HMAC MD2 MD4 MD5 RC2 RC4 RIPEMD160 SHA1 SHA224 SHA256 SHA384 SHA512",
        ),
        ("Keys and parameters", "BN DSA DH EC ECDH ECDSA RSA PEM PKCS12 PKCS8"),
        (
            "Certificates and encoding",
            "X509 X509V3 ASN1 ASN1CONST OCSP CMS PKCS7 d2i i2d",
        ),
        ("I/O and diagnostics", "BIO ERR"),
        ("Randomness", "RAND"),
    ]:
        if prefix in prefixes.split():
            return group
    return "Other ABI"


def migration_checks(imports):
    names = [s.partition("@")[0] for s in imports]
    checks = []
    tests = [
        (
            "Low-level digest or cipher",
            "Replace algorithm-specific context calls with EVP digest, cipher or MAC operations; compare outputs and error handling.",
        ),
        (
            "Keys and parameters",
            "Review low-level key construction, accessors and ownership. Exercise EVP_PKEY operations with provider-backed keys.",
        ),
        (
            "Certificates and encoding",
            "Round-trip the deployed key and certificate formats. Check decoder availability, validation policy and error paths.",
        ),
        (
            "I/O and diagnostics",
            "Exercise BIO callbacks and failure cases; validate error handling against the new error queue.",
        ),
        (
            "Randomness",
            "Exercise entropy and random-byte failure paths with the deployed provider configuration.",
        ),
    ]
    kinds = {family(s) for s in names}
    checks.extend(note for category, note in tests if category in kinds)
    if any(s.startswith("ENGINE_") for s in names):
        checks.append(
            "Identify the engine implementation and test its provider replacement or documented compatibility path."
        )
    if any(s.startswith("EVP_") for s in names):
        checks.append(
            "Verify all requested EVP algorithms can be fetched under the target provider and property configuration."
        )
    return checks or [
        "Rebuild against the new headers and ABI and exercise every imported operation."
    ]


def main():
    owners_path = raw / "rpm-owners.json"
    owners = json.loads(owners_path.read_text()) if owners_path.exists() else {}
    if not owners_path.exists() and (raw / "crypto_owners.md").exists():
        for line in (raw / "crypto_owners.md").read_text().splitlines():
            match = re.match(
                r"Image file `([^`]+)`\. Observed on TV-C: (?:True|False)\. Package `([^`]+)` \(TV RPM file-owner query\)",
                line,
            )
            if match:
                owners[match[1]] = match[2]
    rows = []
    unowned_groups = defaultdict(list)
    scanned = executables = 0
    private_lines = [
        "# Archived consumers of the legacy crypto ABI",
        "",
        "Package names require a successful device RPM file-owner query. Unverified rows are grouped by installation path and SONAME.",
        "",
    ]
    inputs = {
        k: (mirror / p[1:], p, False)
        for p, k in aliases.items()
        if (mirror / p[1:]).is_file()
    }
    fresh = raw / "board/verified-inputs.json"
    if fresh.exists():
        for k, item in json.loads(fresh.read_text()).items():
            inputs[k] = (Path(item["path"]), item["image_path"], True)
    for alias, (path, board_path, current) in sorted(inputs.items()):
        if path.is_symlink() or not path.is_file():
            continue
        with path.open("rb") as f:
            if f.read(4) != b"\x7fELF":
                continue
            f.seek(0)
            elf = ELFFile(f)
            dyn = elf.get_section_by_name(".dynamic")
            if dyn is None:
                continue
            scanned += 1
            exe = (
                any(s["p_type"] == "PT_INTERP" for s in elf.iter_segments())
                or elf["e_type"] == "ET_EXEC"
            )
            executables += exe
            if soname not in {t.needed for t in dyn.iter_tags("DT_NEEDED")}:
                continue
            sn = next((t.soname for t in dyn.iter_tags("DT_SONAME")), "")
        _, undefined = symbols(path)
        imports = sorted(undefined & definitions)
        cats = Counter(map(family, imports))
        pkg = owners.get(board_path)
        source = "TV RPM file-owner query" if pkg else "unverified"
        owner = pkg or "unverified"
        if not pkg:
            unowned_groups[(str(Path(board_path).parent), sn or "no SONAME")].append(
                alias
            )
        directory_group = (
            "application directory"
            if "/apps/" in board_path
            else "system library directory"
            if Path(board_path).parent.as_posix() in ("/usr/lib", "/lib")
            else "module or other directory"
        )
        rows.append(
            dict(
                alias=alias,
                kind="executable" if exe else "library",
                count=len(imports),
                categories=dict(cats),
                importer_verified=True,
                package_verified=bool(pkg),
                installation_class=directory_group,
                owner_evidence=source,
                observed_current=current,
            )
        )
        private_lines.extend(
            [
                f"## {alias}",
                "",
                f"Image file `{board_path}`. Observed on TV-C: {current}. Package `{owner}` ({source}). Group: {directory_group}, SONAME `{sn or 'absent'}`. Importer verified in the ELF.",
                "",
                f"{len(imports)} compatible undefined names, including symbol versions.",
                "",
                *[f"- {name} ({family(name)})" for name in imports],
                "",
                *migration_checks(imports),
                "",
            ]
        )
    package_aliases = {
        name: f"K{i:03}" for i, name in enumerate(sorted(set(owners.values())), 1)
    }
    ordered_packages = [
        owners.get(re.match(r"Image file `([^`]+)`", line)[1])
        for line in private_lines
        if line.startswith("Image file `")
    ]
    for row, name in zip(rows, ordered_packages, strict=True):
        row["package_alias"] = package_aliases.get(name)
    private_lines += [
        "## Unverified package ownership by installation directory and SONAME",
        "",
        "| Installation directory | SONAME | Consumers |",
        "| --- | --- | --- |",
    ]
    for (directory, library), keys in sorted(unowned_groups.items()):
        private_lines.append(f"| `{directory}` | `{library}` | {', '.join(keys)} |")
    if not unowned_groups:
        private_lines.append("| — | — | All observed owners verified |")
    (raw / "crypto_owners.md").write_text("\n".join(private_lines) + "\n")
    out = Path(__file__).with_name("crypto.json")
    out.write_text(
        json.dumps(
            dict(dynamic_elf=scanned, executables=executables, importers=rows), indent=1
        )
        + "\n"
    )


if __name__ == "__main__":
    main()
