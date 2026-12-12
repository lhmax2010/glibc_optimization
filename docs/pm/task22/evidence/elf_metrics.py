"""Count final ARM image pages at 4 KiB, using the Task 10 relocation decoder."""

import sys
from pathlib import Path
from elftools.elf.elffile import ELFFile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "task10/evidence"))
from inventory import inspect


def page_set(intervals):
    return {
        i
        for start, end in intervals
        if end > start
        for i in range(start // 4096, (end - 1) // 4096 + 1)
    }


def measure(path):
    image = inspect(path)
    relro = page_set([(image["begin"], image["end"])])
    writes = {addr // 4096 for addr, kind, symbol in image["locations"]}
    with path.open("rb") as stream:
        elf = ELFFile(stream)
        comment = elf.get_section_by_name(".comment")
        tags = comment.data().lower() if comment else b""
        sections = {}
        for name in (".dynamic", ".data.rel.ro", ".got", ".got.plt"):
            sec = elf.get_section_by_name(name)
            if sec:
                sections[name] = [sec["sh_addr"], sec["sh_size"]]
    return dict(
        relro_B=image["size"],
        relro_pages=len(relro),
        rw_pages=len(page_set(image["rw"]) - relro),
        got_pages=len(page_set(image["got"])),
        relro_written=len(writes & relro),
        outside_written=len(writes - relro),
        relocations=len(image["locations"]),
        exports=len(
            {
                name
                for name, _, _, info, vis, sh in image["syms"]
                if name and sh and info >> 4 in (1, 2, 10) and vis in (0, 3)
            }
        ),
        gcc=b"gcc:" in tags,
        clang=b"clang" in tags,
        relro_start=image["lo"],
        sections=sections,
    )
