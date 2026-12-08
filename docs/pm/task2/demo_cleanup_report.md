# Demo English reports release

The separate demo checkout advanced from `7289a47b9d24791944cd3b02c00f24b8cb76aa3b` to `4b0dea42cc0b02a57d32f642a19649f59d62892b` by one forward commit. Its English subject is “Publish English-only demo reports” and its message has no trailers. The frozen `demo-v14` release still points to the original delivery. [Published demo commit](https://github.com/lhmax2010/glibc_optimization/commit/4b0dea42cc0b02a57d32f642a19649f59d62892b)

- Removed 32 paths. These comprised 19 review files with prohibited tool names, 11 localized files and two marked raw evidence files. The main checkout’s Task 1 reviewer directory was untouched.
- Edited 98 surviving files. The README, document index and HTML report received English editorial revisions. Other archived reports were translated with numeric and formatting safeguards. Some archival phrasing has not had independent line-by-line review. The frozen release preserves the original wording, exact artifact manifests and replay workflow.
- Resolved links to unavailable current-tree files and anchors. The final scan verified 1,109 local links with zero broken links. The three external URLs returned HTTP 200. Frozen paths were checked against the tagged Git objects.
- Scanned all 4,407 tracked files using the Task 1 terminology and language-marker criteria. The final tree returned zero hits. Eight changed Python files, two JSON files and one shell file passed syntax checks. All 41 selected request and cleanup tests passed. The endpoint scan found zero matches in the 98 edited files.

The exact changed-path inventory and verification receipts are retained in `temp/task2/`. Frozen reproduction remains available at the archive tag. [English demo entry](https://github.com/lhmax2010/glibc_optimization/blob/demo/README.md) · [Frozen release](https://github.com/lhmax2010/glibc_optimization/tree/demo-v14)
