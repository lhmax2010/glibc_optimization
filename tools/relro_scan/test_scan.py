"""Static accounting regressions. Fixtures describe ARM mappings without executing code."""
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from tools.relro_scan.scan import (
    Segment, account, footprint_totals, main, page_shape, read_elf, relocation_counts,
    relro_payload, section_composition, read_smaps,
)


class LayoutTests(unittest.TestCase):
    def test_unaligned_start_and_boundary(self):
        self.assertEqual(page_shape(0x10FF0, 16)["pages"], 1)
        self.assertEqual(page_shape(0x10FF0, 16)["bytes_to_drop_page"], 16)
        self.assertEqual(page_shape(0x10FF0, 17)["pages"], 2)
        self.assertEqual(page_shape(0x10FF0, 17)["bytes_to_drop_page"], 1)
        self.assertEqual(page_shape(0x11000, 4096)["bytes_to_drop_page"], 4096)

    def test_runtime_relocations_and_alias_coverage(self):
        rows = """
Relocation section '.rel.dyn' contains 1 entry:
00003010 00000017 R_ARM_RELATIVE
Relocation section '.relr.dyn' contains 1 entry:
00003018
Relocation section '.rel.debug' contains 1 entry:
00003020 00000017 R_ARM_RELATIVE
"""
        relocations = relocation_counts(rows, {".rel.dyn", ".relr.dyn"})
        self.assertEqual(dict(relocations), {0x3010: 1, 0x3018: 1})
        sections = [("7", ".data.rel.ro", "PROGBITS", 0x3000, 0x2000, 32, "WA")]
        symbols = {
            (0x3000, 8, "OBJECT", "GLOBAL", "7", "_ZTV1X"),
            (0x3000, 8, "OBJECT", "WEAK", "7", "_ZTV1Y"),
            (0x3008, 8, "OBJECT", "GLOBAL", "7", "_ZTI1X"),
            (0x3010, 8, "OBJECT", "GLOBAL", "7", "table"),
        }
        self.assertEqual(section_composition(sections, symbols, relocations),
                         {"vtable": 8, "typeinfo": 8, "other_pointer_tables": 8, "unattributed": 8})

    def test_straddling_sections_clip_and_remove_boundary_estimate(self):
        relro = Segment("GNU_RELRO", 0, 0x3000, 0x1000, 0x1000, "R")
        sections = [
            ("1", ".start", "PROGBITS", 0x2F00, 0, 0x200, "A"),
            ("2", ".inside", "PROGBITS", 0x3100, 0, 0x100, "A"),
            ("3", ".end", "PROGBITS", 0x3FFF, 0, 0x200, "A"),
        ]
        payload, end, effort = relro_payload(sections, relro)
        self.assertEqual(payload, {".start": 0x100, ".inside": 0x100, ".end": 1})
        self.assertEqual(end, 0x4000)
        self.assertIsNone(effort)
        self.assertEqual(relro_payload(sections[1:2], relro)[2], 0x200)

    def test_readelf_hex_symbol_size_and_comment_scope(self):
        readelf = """
  LOAD      0x002000 0x00003000 0x00003000 0x01000 0x01000 RW 0x1000
  GNU_RELRO 0x002000 0x00003000 0x00003000 0x01000 0x01000 R  0x1
  [ 7] .data.rel.ro PROGBITS 00003000 002000 000020 00 WA 0 0 4
  4: 00003000 0x186a0 OBJECT GLOBAL DEFAULT 7 _ZTV1X
  [ 8] .gnu.prelink_undo PROGBITS 00000000 003000 000020 00      0 0 4
  [ 9] .gnu.conflict PROGBITS 00003100 002100 000010 00 A 0 0 4
 0x6ffffdf5 (GNU_PRELINKED) 2026-01-01T00:00:00

String dump of section '.comment':
  [     0]  GCC fixture

String dump of section '.different':
  [     0]  Other fixture
"""
        header = bytearray(20)
        header[:6] = b"\x7fELF\x01\x01"
        header[16:20] = b"\x03\x00\x28\x00"
        fixture = Path(__file__).resolve().parents[2] / "temp"
        fixture.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=fixture) as directory:
            elf = Path(directory) / "case.so"
            elf.write_bytes(header)
            with patch("tools.relro_scan.scan.subprocess.run", return_value=SimpleNamespace(stdout=readelf)):
                layout, _, _ = read_elf(elf, "readelf")
        self.assertEqual(layout["data_rel_ro_composition_B"]["vtable"], 32)
        self.assertEqual(layout["comment_tags"], ["GCC fixture"])
        self.assertEqual(layout["prelink_markers"], [".gnu.conflict", ".gnu.prelink_undo", "GNU_PRELINKED"])


class SnapshotTests(unittest.TestCase):
    def test_shared_resident_fields(self):
        fixture = Path(__file__).resolve().parents[2] / "temp"
        fixture.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=fixture) as directory:
            sample = Path(directory) / "sample.smaps"
            sample.write_text("10000-13000 r--p 00000000 00:01 1 /test.image\n"
                              "Shared_Clean: 4 kB\nShared_Dirty: 8 kB\n")
            mapping, = read_smaps(sample)
        self.assertEqual(mapping.fields["Shared_Clean"], 4)
        self.assertEqual(mapping.fields["Shared_Dirty"], 8)

    def scan(self, tail, before=(), writable_perms="rw-p", expect_partial=None, relro_end=0x5000):
        data = [*before,
            ("10000-12000 r-xp 00000000 00:01 1 /lib/test.so", 8, 0, 0),
            ("13000-15000 r--p 00002000 00:01 1 /lib/test.so", 8, 4, 4),
            (f"15000-16000 {writable_perms} 00004000 00:01 1 /lib/test.so", 4, 4, 0),
            *tail,
            ("18000-19000 r--p 00000000 00:01 2 /lib/test.so.extra", 4, 4, 0),
        ]
        body = "".join(f"{header}\nSize: {size} kB\nRss: {size-swap} kB\n"
                       f"Pss: {max(0, size-swap-1)} kB\nPrivate_Dirty: {dirty} kB\n"
                       f"Anonymous: {dirty} kB\nSwap: {swap} kB\nSwapPss: {swap} kB\n"
                       for header, size, dirty, swap in data)
        key = "/lib/test.so"
        layout = {"relro": {"section_bytes_to_drop_protected_page": 32}, "rw": []}
        objects = {key: (layout, [Segment("LOAD", 0, 0, 0x2000, 0x2000, "RE"),
                                  Segment("LOAD", 0x2000, 0x3000, 0x3000, 0x4000, "RW")],
                         (0x3000, relro_end))}
        fixture = Path(__file__).resolve().parents[2] / "temp"
        fixture.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=fixture) as directory:
            capture = Path(directory) / "case.smaps"
            capture.write_text(body)
            result, coverage = account(objects, {key: key}, [capture])
            if expect_partial is not None:
                output = Path(directory) / "result.json"
                args = ["scan.py", directory, "--readelf", "readelf", "--smaps", directory, "--output", str(output)]
                with (
                    patch("sys.argv", args),
                    patch("tools.relro_scan.scan.inventory", return_value=(objects, {key: key}, [])),
                ):
                    self.assertEqual(main(), 0)
                document = json.loads(output.read_text())
                self.assertIs(document["partial_coverage"], expect_partial)
                self.assertIs(document["libraries"][0]["snapshot"]["partial_coverage"], expect_partial)
        return result[key], coverage

    def test_split_relro_rw_and_bss(self):
        result, coverage = self.scan([("16000-17000 rw-p 00000000 00:00 0", 4, 4, 0)], expect_partial=False)
        self.assertEqual(coverage["matched_path_vmas"], 3)
        self.assertEqual(coverage["attributed_RELRO_vmas"], 1)
        self.assertEqual(coverage["attributed_RW_vmas"], 2)
        self.assertEqual(result["pids"], {"case"})
        self.assertEqual(result["RELRO"]["Private_Dirty"], 4)
        self.assertEqual(result["RELRO"]["Swap"], 4)
        self.assertEqual(result["RELRO"]["tail_dirty_pages_min"], 0)
        self.assertEqual(result["RELRO"]["tail_dirty_pages_max"], 1)
        self.assertEqual(result["RW"]["Private_Dirty"], 8)
        self.assertEqual(result["rw_tail"][0x3000]["tail_dirty_pages_min"], 1)
        totals = footprint_totals([result])
        self.assertEqual(totals["RELRO_plus_RW_Pss_KiB"], 9)
        self.assertNotIn("RELRO_Rss_KiB", totals)

    def test_merged_bss_is_partial_without_prorating(self):
        result, coverage = self.scan([("16000-18000 rw-p 00000000 00:00 0", 8, 8, 0)], expect_partial=True)
        self.assertEqual(result["RW"]["Private_Dirty"], 4)
        self.assertEqual(result["bss_coverage"]["merged"], 1)
        self.assertEqual(coverage["merged_bss_continuations"], 1)

    def test_missing_bss_is_partial(self):
        result, coverage = self.scan([], expect_partial=True)
        self.assertEqual(result["bss_coverage"]["omitted"], 1)
        self.assertEqual(coverage["omitted_bss_continuations"], 1)

    def test_unassigned_ordinary_read_only_mapping_is_excluded(self):
        ordinary = [("f000-10000 r--p 00000000 00:01 1 /lib/test.so", 4, 4, 0)]
        result, coverage = self.scan([], ordinary)
        self.assertEqual(coverage["matched_path_vmas"], 4)
        self.assertEqual(coverage["unattributed_file_vmas"], 0)
        self.assertFalse(result["unattributed_kib"])

    def test_unassigned_mapping_intersecting_writable_load_is_counted(self):
        result, coverage = self.scan([], writable_perms="r--p")
        self.assertEqual(coverage["unattributed_file_vmas"], 1)
        self.assertEqual(result["unattributed_kib"]["Private_Dirty"], 4)

    def test_writable_load_with_relro_through_file_edge_owns_bss(self):
        result, coverage = self.scan(
            [("16000-17000 rw-p 00000000 00:00 0", 4, 4, 0)],
            writable_perms="r--p", expect_partial=False, relro_end=0x6000,
        )
        self.assertEqual(coverage["attributed_RELRO_vmas"], 2)
        self.assertEqual(coverage["attributed_RW_vmas"], 1)
        self.assertEqual(result["RW"]["Private_Dirty"], 4)


if __name__ == "__main__":
    unittest.main()
