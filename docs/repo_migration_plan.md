> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# glibc Optimizing project open warehouse relocation audit

- Implementation date: 2026-08-14
- Target: Open GitHub warehouse `lhmax2010/glibc_optimization`
- Boundaries: Only host local file operations for the whole process, without connecting any development boards; the original workspace file has not been changed except for this report

## 1. S 1 Inventory and Classification

The count is based on the workspace prior to migration, with four categories of cross-repeated; detailed document-by-document manual only maintains a local migration audit directory.

|Category|Number of documents|Total volume|Inclusion in open warehouse|
|---|---:|---:|---|
|Documentation| 60 |1,028,336 B (approximately 1005 KiB)|yes.  59  Grandpa.  `docs/*.md`  The geno catalogue feasibility report, which is moved into  `docs/`|
|Code/Tool| 74 |431,188 B (approximately 422 KiB)|Yes; 9 core source/build file and 65 collection, analysis runner|
|Source data| 45 |102,770 B (approximately 101 KiB)|Yes; matrices, histograms, syntheses and `derived/*.tsv`|
|Original evidence| 7,646 |473,194,571 B (approximately 452 MiB)|No; retaining only locally|

It is proposed to publish initially 179 text files, 1,562,294 B; the additional public index and this migration audit are included separately in the final warehouse statistics.

## 2. S 2 Sensitive Information Scanning and De-sensitization

### 2.1. First hit.

The first sweep covers documents, tools and derivative data to be released.

|Type|Hits|
|---|---:|
|Internet IPv 4| 75 |
|Product BUILD_ID| 7 |
|Product/test mirror identification| 102 |
|Internal application ID| 139 |
|Internal `DN_*` Process Name| 203 |
|Internal service/process name| 689 |
|Absolute local path| 64 |
|Hostname/account/personname| 56 |
|Documentary category| 1 |
|Address of the internal warehouse| 1 |
|Other internal hostnames| 0 |
|** Total**| **1,337** |

### 2.2 Unanimous replacement rule

`desensitize_map.tsv` of real value to code is only kept locally and is explicitly excluded by `.gitignore`. The public rules only specify type:

|Type|Public form|
|---|---|
|Address of test/productboard|`<TEST_BOARD_IP>` / `<PRODUCT_BOARD_IP>`; context consistent mapping by panel role in the report|
|Product BUILD_ID and mirror string| `<PRODUCT_BUILD_ID>` / `<PRODUCT_IMAGE*>` |
|Test mirror string|`<TEST_IMAGE_*>`, preserves a comparable boundary between different mirrors|
|Internal application/process/service|`App*` / `AppProc*` / `Service*`, same entity, identical text|
|Local workspace and user directory| `<WORKSPACE>` / `<USER_HOME>` |
|Host, account number and person name| `<HOST>` / `<USER>` |
|Internal repository and domain name| `<INTERNAL_REPO>` |
|Evidence| `<REDACTED>` |

All measurements, performance and memory conclusions, source code `file:line` anchor, command synonyms and failure records are maintained. The historical board labels are also replaced with role codes; each open Markdown is marked as the original evidence only locally.

### 2.3 Hard door after dissensitisation

Rerun all modes of the full text and file path after dissensitisation, with the following results:

|Mode|The rest of the hit.|
|---|---:|
|IP / BUILD_ID / Mirror Identification| 0 |
|Internal application, process and service name| 0 |
|Local Path / Host / User / Name| 0 |
|Certificate / Private Key Snippets| 0 |
|Internal repository/ domain name| 0 |
|Total**| **0** |

Read the old plate labels, sensitive file names and Markdown publicly indicating the coverage, respectively, 0, 0 residues and 61/61, as indicated. Add README to the present report and re-scanning 181 text files, with all modes still hitting 0 and pushing hard doors through.

### 2.4 binary disposal

Discover and exclude  6  Compiled products: 3  individual  alloc_bench ,  2  individual  reclaim_probe ,  1  individual  gst_loop_decode .Implementation of the Convention  `strings -a`  Then we hit each other.  22  Identity information:

|Production Group|Number of documents|`strings` hit.|Disposal|
|---|---:|---:|---|
| alloc_bench | 3 | 6 |Do not push, release only source code and Makefile|
| reclaim_probe | 2 | 4 |Do not push, release only source code and Makefile|
| gst_loop_decode | 1 | 12 |No transfer, only release source|
|** Total**| **6** | **22** |** All excluded**|

The type of document that is publicly assembled is reviewed without the discovery of binary or non-text files.

## 3. S 3 Final repository structure

```text
README.md
docs/
tools/
  alloc_bench/
  reclaim_probe/
  gst_loop_decode/
  inventory/
  runners/
data/
  derived/
```

Open repository `.gitignore` content:

```gitignore
# Local migration audit material and the real-value replacement map.
.migration-local/
desensitize_map.tsv

# Build products are reproducible from the published sources.
*.armv7l
*.host
*.host-asan
*.o

# Raw board evidence stays in the private local archive.
board_results/
raw/
**/raw/
data/raw/
*.xml
*.dlog
*.dmesg
*.log
```

The old workspace ignores `docs/`; the open repository explicitly records the document.

## 4. S 4 Submission and transmission results

Subject submission:

|Submit|Hash.|Contents|
|---|---|---|
|Documentation| `22ca17db781cbb4a0866e3d79d71baef40bcb485` |Design, evaluation and laboratory reports after dissensitisation|
|Tools| `8224138a3f594aff062978729e19931bd079cc50` |Measurement Tool Source with Runner|
|Source data| `11a136522227672666743634813c94dc461db86e` |Matrix, Histogram and Derivative TSV|
|Warehouse indexing and migration audit| `7d999d2d9d0992eb291a8a48fe77fb8d648a7e77` |README, `.gitignore` and the first release of the report|

The original text is `main -> main` (new branch), the remote `refs/heads/main` is then interpreted as `7d999d2d9d0992eb291a8a48fe77fb8d648a7e77`. The results of the clean cloning check from GitHub:

|Item|Result|
|---|---:|
|Track File| 182 |
|General bytes for tracking files| 1,576,334 B |
|Clean clone work tree (including `.git`)| 3.0 MiB |
|`.git` Contents| 776 KiB |
| Git pack | 565.64 KiB |
|Unintended Compiled Product| 0 |
|Original evidence path| 0 |
|The real map that is being tracked| 0 |

This section of the report is issued by the last audit; it is submitted to the Hashi himself at a remote `main` and cannot be quoted in this document without manufacturing the next submission.

## 5 . Not forwarded

|Contents|Reason|
|---|---|
|`board_results/` Original evidence|About 452 MiB, which contains large logs and high sensitivity operating environment details; locally reserved|
| `desensitize_map.tsv` |Include a correlation between real values and open codes; only locally retained and ignored|
| `.migration-local/` |Contains document-by-file document, original scanning clips, scanned scripts and audit intermediates; only locally retained|
| `*.armv7l` / `*.host*` / `*.o` |Rebuildable and `strings` check out local path/user identification|
|malloc_info XML, smaps/dlog/dmesg, T 0-T 5|Original evidence, summary and derived figures in the report are publicly available|
|glibc upstream source tree and build cache|Not part of the project output and will be unnecessarily duplicated in the upstream warehouse|

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/repo_migration_plan.md)
