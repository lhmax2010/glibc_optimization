"""Static accounting regressions. Fixtures describe ARM mappings without executing code."""
from pathlib import Path
import tempfile
import unittest

from tools.relro_scan.scan import (
    Segment, account, page_shape, relocation_counts, section_composition,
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


class SnapshotTests(unittest.TestCase):
    def test_split_relro_rw_and_bss(self):
        data = [
            ("10000-12000 r-xp 00000000 00:01 1 /lib/test.so", 8, 0, 0),
            ("13000-15000 r--p 00002000 00:01 1 /lib/test.so", 8, 4, 4),
            ("15000-16000 rw-p 00004000 00:01 1 /lib/test.so", 4, 4, 0),
            ("16000-17000 rw-p 00000000 00:00 0", 4, 4, 0),
            ("17000-18000 r--p 00000000 00:01 2 /lib/test.so.extra", 4, 4, 0),
        ]
        body = "".join(f"{header}\nSize: {size} kB\nRss: {size-swap} kB\n"
                       f"Pss: {size-swap} kB\nPrivate_Dirty: {dirty} kB\n"
                       f"Anonymous: {dirty} kB\nSwap: {swap} kB\nSwapPss: {swap} kB\n"
                       for header, size, dirty, swap in data)
        key = "/lib/test.so"
        objects = {key: ({}, [Segment("LOAD", 0, 0, 0x2000, 0x2000, "RE"),
                              Segment("LOAD", 0x2000, 0x3000, 0x3000, 0x4000, "RW")],
                         (0x3000, 0x5000))}
        fixture = Path(__file__).resolve().parents[2] / "temp"
        fixture.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=fixture) as directory:
            capture = Path(directory) / "case.smaps"
            capture.write_text(body)
            result, coverage = account(objects, {key: key}, [capture])
        self.assertEqual(coverage["matched_path_vmas"], 3)
        self.assertEqual(coverage["attributed_RELRO_vmas"], 1)
        self.assertEqual(coverage["attributed_RW_vmas"], 2)
        self.assertEqual(result[key]["pids"], {"case"})
        self.assertEqual(result[key]["RELRO"]["Private_Dirty"], 4)
        self.assertEqual(result[key]["RELRO"]["Swap"], 4)
        self.assertEqual(result[key]["RELRO"]["tail_dirty_pages_min"], 0)
        self.assertEqual(result[key]["RELRO"]["tail_dirty_pages_max"], 1)
        self.assertEqual(result[key]["RW"]["Private_Dirty"], 8)
        self.assertEqual(result[key]["rw_tail"][0x3000]["tail_dirty_pages_min"], 1)


if __name__ == "__main__":
    unittest.main()
