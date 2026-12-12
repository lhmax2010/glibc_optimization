# Task 23 evidence

Run the Python entry points from the repository root with pyelftools 0.33 and GNU readelf. The source and ELF archives, process snapshots, device identities, actual unit names and full device command transcript are private inputs. Use the shared host build lock for full-image analysis.

| Output | Inputs and producer |
| --- | --- |
| coverage.json | New state snapshots, pathname SHA-256 and matching ARM ELF program headers. Run attribute.py. The reducer retains the private per-process attribution locally. |
| domains.json | Task 22 attribution, new per-process attribution, self-relative pages, stable credentials and private role aliases. Run domains.py after attribute.py. The bounds vector is D1, D2, D2 + exact CapEff, D3, in KiB. RELRO and RW Private_Dirty are separate KiB fields. |
| alignment.json | Task 4 ELF archive, Task 22 SHA-verified supplements, per-process dirty observations and actual public thorvg link outputs. Run alignment.py. The per-image offsets use a 4 KiB page. |
| series.json | Public Tizen glibc revision and ordered patch files. Run verify_series.py with a private scratch directory available. |
| capture.json | Private device-controller receipt and timestamped command transcript. Run capture_receipt.py after ordinary privilege and disconnect checks. |

Run report.py to regenerate the three measurement reports. Run validate.py to cross-check the estimates, public tables' inputs, session limit, qualifying conditions and cleanup evidence. The source-port instructions are maintained separately. The estimates use a single sequential observation of each workload.
