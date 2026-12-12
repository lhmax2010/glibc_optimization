# Same-domain RELRO ceilings with an exact capability mask

At idle, adding an exact effective-capability match to D2 changes the ceiling from 30,640 to **24,860 KiB**. During playback it changes from 30,788 to **24,860 KiB**. The Task 22 idle references of 15,260 and 30,640 KiB correspond to two different eligibility rules, D1 and D2. Playback has its own D2 reference. [Task 22 reference](../task22/tv_domain_coverage.md) · [State and image ledger](evidence/domains.json)

| State | Stable PIDs | Complete credentials | D1 KiB | D2 KiB | D2 + mask KiB | D3 KiB | Change from D2 KiB | Above D1 KiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Idle (Task 22) | 325 | 325 | 15260 | 30640 | 24860 | 51936 | -5780 | 9600 |
| Playback +300 s (Task 22) | 322 | 322 | 15260 | 30788 | 24860 | 54528 | -5928 | 9600 |
| Long idle | 318 | 318 | 15256 | 30652 | 24856 | 51628 | -5796 | 9600 |
| Four applications | 334 | 334 | 15260 | 30808 | 24864 | 58304 | -5944 | 9604 |
| After playback | 324 | 324 | 15260 | 30660 | 24864 | 51636 | -5796 | 9604 |

| Grouping | Minimum across 5 observed states (KiB) | Maximum across 5 observed states (KiB) |
| --- | --- | --- |
| D1 | 15256 | 15260 |
| D2 | 30640 | 30808 |
| D2 + mask | 24856 | 24864 |
| D3 | 51628 | 58304 |

D1 uses non-root, capability-free processes with matching effective UID and Smack label. D2 uses that identity pair for all processes, including root. D2 + mask also requires the exact effective capability bitmap to match. D3 groups all mapped processes. The masks come from a single observation per process. Root-group aliases are consistent across the states in this report. A process can have additional permitted or inheritable capabilities. The port has stricter admission requirements. [Admission rules](product_port_plan.md)

For an image with S protected 4 KiB pages whose writes are exclusively self-relative, let B = 4 × S KiB. For each eligible group of N mappers the estimate is the smaller of B × (N − 1) and the sum of min(B, observed RELRO Private_Dirty) over its members. The retained copy is counted once per domain and image. RW Private_Dirty is measured separately. The estimates do not establish which individual dirty pages held equal bytes. [Reducer](evidence/domains.py) · [ELF and smaps join](evidence/attribute.py)

## Root groups by label and effective capability mask

Each state lists up to ten observed groups in descending KiB. The process count includes stable kernel threads with credentials. The mapper count includes processes with at least one attributed image. Category counts cover every process. I denotes the system manager, K a kernel thread, and P an otherwise unclassified direct child of the system manager. U denotes an unresolved role. S01–S08 identify the known playback roles by exact process-name matching. MEDIA, NET, DEV, LOG, APP, IPC and TIME identify unambiguous subsystem words in a running unit’s description, joined through its main process name. A cross-boot name match is a role proxy. Parentage gives a supervision category only. The ledger retains every observed group. [Reducer and category definitions](evidence/domains.py) · [Playback roles](../task21/dedicated_tv_allocator_ab.md)

| State | Root group | Processes | Mappers | Ceiling KiB | Category × processes |
| --- | --- | --- | --- | --- | --- |
| Idle (Task 22) | G02 | 26 | 25 | 8396 | APP × 3, DEV × 3, LOG × 1, NET × 2, P × 15, S06 × 1, U × 1 |
| Idle (Task 22) | G01 | 5 | 5 | 924 | P × 4, S05 × 1 |
| Idle (Task 22) | G05 | 220 | 3 | 8 | K × 217, P × 3 |
| Idle (Task 22) | G03 | 1 | 1 | 0 | S03 × 1 |
| Idle (Task 22) | G04 | 1 | 1 | 0 | P × 1 |
| Playback +300 s (Task 22) | G02 | 26 | 25 | 8396 | APP × 3, DEV × 3, LOG × 1, NET × 2, P × 15, S06 × 1, U × 1 |
| Playback +300 s (Task 22) | G01 | 5 | 5 | 924 | P × 4, S05 × 1 |
| Playback +300 s (Task 22) | G05 | 216 | 3 | 8 | K × 213, P × 3 |
| Playback +300 s (Task 22) | G03 | 1 | 1 | 0 | S03 × 1 |
| Playback +300 s (Task 22) | G04 | 1 | 1 | 0 | P × 1 |
| Long idle | G02 | 26 | 25 | 8396 | APP × 3, DEV × 3, LOG × 1, NET × 2, P × 15, S06 × 1, U × 1 |
| Long idle | G01 | 5 | 5 | 924 | P × 4, S05 × 1 |
| Long idle | G05 | 214 | 3 | 8 | K × 211, P × 3 |
| Long idle | G03 | 1 | 1 | 0 | S03 × 1 |
| Long idle | G04 | 1 | 1 | 0 | P × 1 |
| Four applications | G02 | 25 | 25 | 8396 | APP × 3, DEV × 3, LOG × 1, NET × 2, P × 15, S06 × 1 |
| Four applications | G01 | 5 | 5 | 924 | P × 4, S05 × 1 |
| Four applications | G05 | 226 | 4 | 12 | K × 222, P × 3, U × 1 |
| Four applications | G03 | 1 | 1 | 0 | S03 × 1 |
| Four applications | G04 | 1 | 1 | 0 | P × 1 |
| After playback | G02 | 26 | 25 | 8396 | APP × 3, DEV × 3, LOG × 1, NET × 2, P × 15, S06 × 1, U × 1 |
| After playback | G01 | 5 | 5 | 924 | P × 4, S05 × 1 |
| After playback | G05 | 220 | 4 | 12 | K × 216, P × 3, U × 1 |
| After playback | G03 | 1 | 1 | 0 | S03 × 1 |
| After playback | G04 | 1 | 1 | 0 | P × 1 |

All totals use the hash-matched accounting population. Missing, ambiguous and non-attributable mappings remain outside the estimate. The capture report gives coverage for the new states. Task 22 recorded four unresolved library paths per state with zero additional read-only private dirty allowance in those sweeps. The observations describe one device and one capture per state. These opportunities overlap layout changes and other page-sharing estimates. [Capture coverage](tv_multistate_capture.md) · [Prior coverage](../task22/evidence/domains.json)
