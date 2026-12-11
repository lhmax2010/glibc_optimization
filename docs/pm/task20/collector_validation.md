# Playback collector validation

Five whole-system sweeps ran on the dedicated board before the TV session. The device-tree serial matched the private registration. The project held its board lock through verification of ordinary privileges and targeted disconnect. The collector used read-only shell requests and created no board files. [Validation receipt](evidence/collector_validation.json)

| Sweep | Start offset (s) | Duration (s) | Complete responses | Processes with Pss / attempted |
| --- | ---: | ---: | ---: | ---: |
| 1 | 0.000 | 3.649 | 11/11 | 49/198 |
| 2 | 60.000 | 3.783 | 11/11 | 50/198 |
| 3 | 120.000 | 3.675 | 11/11 | 48/200 |
| 4 | 180.000 | 3.896 | 11/11 | 50/201 |
| 5 | 240.000 | 3.594 | 11/11 | 49/200 |

Each response included the expected trailing status marker with exit code zero. All eight role requests also returned their end marker. The sweep records a process with Pss only when its address space supplies a Pss field. The directly readable process count is retained separately in the JSON. [Request generator](evidence/playback_collector.py) · [Per-request byte counts](evidence/collector_validation.json)

| Board process alias | Sweep | Collector Pss / Private_Dirty (KiB) | Direct Pss / Private_Dirty (KiB) |
| --- | ---: | ---: | ---: |
| S02 | 1 | 1392 / 904 | 1392 / 904 |
| S03 | 1 | 1093 / 904 | 1093 / 904 |
| S04 | 1 | 3468 / 2424 | 3468 / 2424 |

The spot check read each process’s rollup independently and matched its start time across both observations. Board aliases in this table refer only to validation processes. [Spot checks](evidence/collector_validation.json)

## TV shell request sizes

The host checked the previous run’s applicable requests and generated the revised requests for the seven candidate units. The size includes the status wrapper when used and a six-byte transport allowance. The dispatcher measures each fully expanded shell request again immediately before sending it. Source files and drop-ins are handled individually, and configuration text is written in bounded chunks. [Command-size inventory](evidence/collector_validation.json)

| Command family | Requests checked | Largest (bytes) |
| --- | ---: | ---: |
| Prior connection, inventory, reboot, health and cleanup requests | 86 | 301 |
| Unit backup, drop-in lifecycle and preflight | 77 | 249 |
| Memory sweep | 11 | 441 |
| Counter sweep | 10 | 208 |
| Playback, decoder logs and focus | 13 | 238 |
| Process environment | 1 | 170 |
