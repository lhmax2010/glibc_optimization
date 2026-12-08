#!/usr/bin/env python3
"""Host-only tests for the deterministic offline Demo report builder."""

from __future__ import annotations

import subprocess
import importlib.util
import statistics
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
BUILDER = HERE / "build_demo_report.py"


class DemoReportTests(unittest.TestCase):
    def test_n13_g2_first_and_all_cycle_scopes_are_distinct(self) -> None:
        import csv
        with (REPO / 'data/raw/system_level_before_after_20260908/accepted_matrix/cycles.tsv').open() as stream:
            rows = [r for r in csv.DictReader(stream, delimiter='\t') if r['group']=='G2' and r['arm']=='trim']
        self.assertEqual(len(rows), 6)
        ratio = lambda r: 100 * int(r['rss_drop_kib']) / int(r['rss_pre_kib'])
        self.assertEqual(f'{statistics.median(map(ratio, rows)):.6f}', '45.177290')
        self.assertEqual(f'{statistics.median(ratio(r) for r in rows if r["cycle"]=="1"):.6f}', '45.322245')
        for relative in ('docs/demo_report.html', 'docs/system_level_before_after_20260908.md',
                         'docs/demo_narrative_20260901.md', 'docs/demo_package_20260902.md',
                         'docs/demo_reproduction_guide_20260901.md',
                         'tools/report/demo_README.md', 'tools/report/demo_README.zh-CN.md'):
            document = (REPO / relative).read_text()
            for value in ('45.177290', '45.322245'):
                self.assertIn(value, document, (relative, value))

    def test_n12_customer_scopes_and_not_detected_are_consistent(self) -> None:
        for relative in ('docs/demo_report.html', 'docs/system_level_before_after_20260908.md',
                         'docs/demo_narrative_20260901.md', 'docs/demo_package_20260902.md',
                         'docs/demo_reproduction_guide_20260901.md',
                         'tools/report/demo_README.md', 'tools/report/demo_README.zh-CN.md'):
            document = (REPO / relative).read_text()
            for value in ('16.038164', '13.282648', '21.043165', '9.394531',
                          '8.136719', '2.816406', '0.089844', 'NOT-DETECTED', '2-51'):
                self.assertIn(value, document, (relative, value))
        html = (REPO / 'docs/demo_report.html').read_text().split('<section id="system-effect">')[1].split('</section>')[0]
        g3 = html.split('<tr><td>G3 ')[1].split('</tr>')[0]
        self.assertIn('cycle=1', g3)
        self.assertIn('16.038164%', g3)
        self.assertIn('NOT-DETECTED', g3)
        self.assertNotIn('36 KiB / 8–20 KiB Same', html)

    def test_n12_builder_rejects_changed_display_inputs(self) -> None:
        spec = importlib.util.spec_from_file_location('n12_builder', BUILDER)
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        original = builder.read_tsv
        for target in ('g1-full', 'g2-full', 'g3-range', 'system-spread', 'g4-spread'):
            def changed(path):
                rows = original(path)
                if path.name == 'cycles.tsv' and path.parent.name == 'accepted_matrix':
                    if target in ('g1-full', 'g2-full'):
                        for row in rows:
                            if row['group']==target[:2].upper() and row['arm']=='trim' and row['cycle']=='2':
                                row['rss_drop_kib'] = '0'
                    elif target == 'g3-range':
                        row = next(r for r in rows if r['group']=='G3' and r['arm']=='trim' and r['cycle']=='2')
                        row['rss_drop_kib'] = '0'
                    elif target == 'system-spread':
                        row = next(r for r in rows if r['group']=='G2' and r['arm']=='trim' and r['cycle']=='1')
                        row['memavailable_net_kib'] = '999999'
                    else:
                        row = next(r for r in rows if r['group']=='G4')
                        row['rss_drop_kib'] = '0'
                return rows
            with self.subTest(target=target), patch.object(builder, 'read_tsv', side_effect=changed):
                with self.assertRaises(AssertionError):
                    builder.build(REPO, 'TEST-COMMIT')

    def test_gst_legacy_max_field_is_documented_without_data_change(self) -> None:
        import csv
        root = REPO / 'data/raw/system_level_before_after_20260908/accepted_matrix'
        def rows(name):
            with (root / name).open() as stream:
                return list(csv.DictReader(stream, delimiter='\t'))
        trim = [r for r in rows('gst_cycles.tsv') if r['arm']=='trim-at-loop-release']
        maxima = [max(float(r['trim_elapsed_ms']) for r in trim if r['rep']==rep)
                  for rep in sorted({r['rep'] for r in trim})]
        arm = next(r for r in rows('gst_arms.tsv') if r['arm']=='trim-at-loop-release')
        self.assertEqual(statistics.median(maxima), float(arm['trim_max_ms_across_repeats']))
        self.assertEqual(max(maxima), 1.376555)
        note = (root / 'README.md').read_text()
        for value in ('median of', 'per-repeat maxima', '1.097408', '1.376555'):
            self.assertIn(value, note)

    def test_system_absolute_values_agree_across_customer_surfaces(self) -> None:
        paths = ['docs/demo_report.html','docs/demo_narrative_20260901.md',
            'docs/demo_package_20260902.md','docs/demo_reproduction_guide_20260901.md',
            'docs/system_level_before_after_20260908.md','tools/report/demo_README.md',
            'tools/report/demo_README.zh-CN.md']
        for relative in paths:
            text = (REPO / relative).read_text()
            for number in ('13.015625','7.718750','40.696279','13.152344','7.191406','45.322245',
                '8.671875','6.859375','21.009919','0.167969','5.304688','1.855469',
                '0.843612','1899.209517','0.033659','1.652834','11.794149'):
                self.assertIn(number,text,(relative,number))
            self.assertIn('ptrace',text,relative)
            self.assertTrue('Non-empty' in text or 'nonempty' in text,relative)
            self.assertTrue('Non-products' in text or 'Product earnings' in text or 'not product' in text or 'not a product' in text,relative)
        html=(REPO/'docs/demo_report.html').read_text()
        self.assertLess(html.index('<section id="summary">'),html.index('<section id="system-effect">'))
        self.assertLess(html.index('<section id="system-effect">'),html.index('<section id="finding-one">'))

    def build(self, output: Path, source: str = "TEST-COMMIT") -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["python3", str(BUILDER), "--repo-root", str(REPO), "--output", str(output), "--source-commit", source],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_report_is_deterministic_and_self_contained(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, second = root / "first.html", root / "second.html"
            one, two = self.build(first), self.build(second)
            self.assertEqual(one.returncode, 0, one.stderr)
            self.assertEqual(two.returncode, 0, two.stderr)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            document = first.read_text(encoding="utf-8")
            self.assertIn("<svg", document)
            self.assertNotIn("<script", document.lower())
            self.assertNotIn("https://", document)
            self.assertNotIn("http://", document)
            self.assertNotIn("<img", document.lower())
            self.assertIn("TEST-COMMIT", document)

    def test_headline_contract_is_present(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "report.html"
            result = self.build(output)
            self.assertEqual(result.returncode, 0, result.stderr)
            document = output.read_text(encoding="utf-8")
            for expected in (
                "52.79% / 50.67%",
                "52.794499% ±4.304705 pp",
                "50.669791% ±4.918088 pp",
                "80.18%–85.45%",
                "1.233269 ms",
                "1.218361 ms",
                "6212 KiB（6.07 MiB）",
                "+6.229 ms &lt; 6.784 ms",
                "margin 0.556 ms",
                "Threshold 91.8%",
                "+359 minflt/Loop",
                "Unchecked;margin",
                "REGISTERED/NOT-EVALUATED",
                "Same seed No, no, no, no. arena Assign",
                "68.169197%",
                "release-ratio Tab",
                "plateau/cyclic Tab",
                "ServiceD",
                "&lt;TEST_IMAGE_B&gt;/glibc-2.40-2.8",
                "272 / 4 / 4 KiB",
                "5.84 MiB rest",
                "119.806876910/119.856460299 s",
                "8 / 16 / 16 / 20 / 16 KiB",
                "120.122271759–120.142672892 s",
                "6019572 B",
                "3324 → 3288 KiB",
                "2200–7976 KiB",
                "15/15",
                "The product must be activated through four hard doors in a row.",
                "Same goal/Same-specified gain ≥ Prior fixed threshold",
                "The benefits of the decorative presence of the dæmon are small.",
                "Estimator not used as a enabler",
                "S4 A v4",
                "Tizen Native B/B2",
                "GBS held-out 4/4",
                "49.492012%",
                "51.806724%",
                "54.266910%",
                "49.656064%",
                "gbs-heldout-contract-20260904",
                "GBS As Default L2 Path (by way) held-out Authentication)",
            ):
                self.assertIn(expected, document)

    def test_record_source_commit_uses_git_head(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            output, marker = root / "report.html", root / "source_commit.txt"
            result = subprocess.run(
                ["python3", str(BUILDER), "--repo-root", str(REPO), "--output", str(output),
                 "--record-source-commit", "--marker-output", str(marker)],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            head = subprocess.run(
                ["git", "-C", str(REPO), "rev-parse", "HEAD"],
                text=True, capture_output=True, check=True,
            ).stdout.strip()
            self.assertEqual(marker.read_text(encoding="utf-8"), head + "\n")
            self.assertIn(head, output.read_text(encoding="utf-8"))

    def test_customer_surfaces_share_headline_contract(self) -> None:
        surfaces = {
            "narrative": REPO / "docs/demo_narrative_20260901.md",
            "package": REPO / "docs/demo_package_20260902.md",
            "guide": REPO / "docs/demo_reproduction_guide_20260901.md",
            "s4-report": REPO / "docs/s4_reference_and_retention_trim_20260901.md",
            "status": REPO / "docs/glibc_memopt_program_status_report_zh.md",
            "demo-en": REPO / "tools/report/demo_README.md",
            "demo-zh": REPO / "tools/report/demo_README.zh-CN.md",
        }
        documents = {name: path.read_text(encoding="utf-8") for name, path in surfaces.items()}
        documents["report"] = (REPO / "docs/demo_report.html").read_text(encoding="utf-8")
        for name, document in documents.items():
            self.assertIn("1.233269 ms", document, name)
            self.assertIn("1.218361 ms", document, name)
            self.assertNotIn("Merge Middle", document, name)
            self.assertNotIn("merged median", document.lower(), name)
        for name in ("narrative", "package", "guide", "demo-en", "demo-zh"):
            document = documents[name]
            self.assertIn("<TEST_IMAGE_B>", document, name)
            self.assertIn("glibc-2.40-2.8", document, name)
        for name in ("narrative", "package", "demo-en", "demo-zh"):
            document = documents[name]
            self.assertTrue("Four hard doors." in document or "four hard gates" in document, name)
            self.assertTrue("Prior fixed threshold" in document or "precommitted threshold" in document, name)
        for name in ("package", "guide", "demo-en", "demo-zh"):
            document = documents[name]
            self.assertIn("0.555556 ms", document, name)
            self.assertIn("91.8%", document, name)
            self.assertIn("+359", document, name)
        for name in ("narrative", "package", "guide", "status", "demo-en", "demo-zh"):
            document = documents[name]
            self.assertIn("52.794499", document, name)
            self.assertIn("50.669791", document, name)
        a2_report = (REPO / "docs/a_anchor_replication_20260904.md").read_text(encoding="utf-8")
        self.assertIn("52.794499", a2_report)
        self.assertIn("50.669791", a2_report)
        for name in ("report", "package", "guide", "status", "demo-en", "demo-zh"):
            document = documents[name]
            self.assertTrue("held-out" in document, name)
            self.assertTrue("calibration" in document.lower() or "Calibration" in document, name)
        self.assertIn("GBS As Default L2 Path (by way) held-out", documents["package"])
        self.assertIn("GBS Default L2 Path (independent) held-out", documents["guide"])
        self.assertIn("GBS As Default\nL2 Path (by way) held-out Authentication)", documents["demo-zh"])
        self.assertIn("GBS is the default L2 path after held-out validation", documents["demo-en"])

    def test_native_evidence_customer_surfaces_match(self) -> None:
        surfaces = (
            REPO / "docs/tizen_native_evidence_20260904.md",
            REPO / "docs/demo_narrative_20260901.md",
            REPO / "docs/demo_reproduction_guide_20260901.md",
            REPO / "tools/report/demo_README.md",
            REPO / "tools/report/demo_README.zh-CN.md",
        )
        for path in surfaces:
            document = path.read_text(encoding="utf-8")
            for expected in ("5.84 MiB", "272", "4", "1/5", "0/1", "119.806876910", "119.856460299"):
                self.assertIn(expected, document, path.name)
            for expected in ("5/5", "6019572", "36 KiB", "120.122271759", "15/15"):
                self.assertIn(expected, document, path.name)

    def test_gbs_delivery_surfaces_share_status_and_manifest(self) -> None:
        for path in (
            REPO / "README.md",
            REPO / "packaging/README.md",
            REPO / "docs/demo_reproduction_guide_20260901.md",
            REPO / "tools/report/demo_README.md",
            REPO / "tools/report/demo_README.zh-CN.md",
        ):
            document = path.read_text(encoding="utf-8")
            self.assertIn("gbs_llvm.conf", document, path.name)
            self.assertTrue("held-out" in document, path.name)
            self.assertTrue(
                "default HQ L2 path" in document
                or "default L2 path" in document
                or "Current HQ Default Path" in document
                or "L2 Default Path" in document
                or "Default L2 path" in document,
                path.name,
            )
            self.assertIn("4/4", document, path.name)

    def test_packaging_single_entry_and_customer_anchor_centers(self) -> None:
        packaging = (REPO / "packaging/README.md").read_text()
        for value in ("reproduce.sh gbs --output-dir", "unique temporary buildroot",
                      "source_commit", "alloc_bench-only", "execution_provenance.json"):
            self.assertIn(value, packaging)
        self.assertNotIn("gbs -c config/", packaging)
        self.assertNotIn("pending", packaging)
        for name in ("demo_README.md", "demo_README.zh-CN.md"):
            document = (HERE / name).read_text()
            self.assertIn("50.67% / 52.79%", document)
            self.assertNotIn("51%–53%", document)
            heading = next(line for line in document.splitlines() if line.startswith("### ") and "GBS" in line)
            self.assertIn("alloc_bench", heading)

    def test_heldout_scope_is_explicit_across_delivery_surfaces(self) -> None:
        for relative in (
            "docs/gbs_heldout_validation_20260904.md", "docs/demo_report.html",
            "docs/demo_reproduction_guide_20260901.md", "tools/report/demo_README.md",
            "tools/report/demo_README.zh-CN.md",
        ):
            document = (REPO / relative).read_text(encoding="utf-8")
            self.assertRegex(document, r"(only|Overwrite Only|Authentication Only)\s*\*?\*?`?alloc_bench|alloc_bench only", relative)
            self.assertIn("gst_retry2/README.md", document, relative)

    def test_checked_in_report_matches_rebuild(self) -> None:
        checked_in = REPO / "docs/demo_report.html"
        marker = REPO / "tools/report/source_commit.txt"
        if not checked_in.is_file() or not marker.is_file():
            self.skipTest("generated report/source marker not checked in yet")
        with tempfile.TemporaryDirectory() as directory:
            rebuilt = Path(directory) / "demo_report.html"
            result = subprocess.run(
                ["python3", str(BUILDER), "--repo-root", str(REPO), "--output", str(rebuilt)],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(checked_in.read_bytes(), rebuilt.read_bytes())


if __name__ == "__main__":
    unittest.main()
