# Task 39 · Boot-time shared RELRO on TV-D

**Stopped at S0 before installation.** The stock failure set contained **F2 plus X02**. X02 is absent from both reference sets. The seven failures had the same count as F3, but X02 took the place of the on-demand unit in F3 minus F2. X01 was absent. The trial made no changes to packages, policy, boot configuration or services.

## S0 · Entry and health

| Checkpoint | Observed | Reference | Decision |
| --- | --- | --- | --- |
| Stock entry, before any test playback | F2 + X02, seven units | F2, six units | Stop. One unexpected unit. |
| Same snapshot checked against the previous handoff | F2 + X02 | F3, seven units | X02 also lies outside F3. |
| Stock service controls | All three active and running | Resident controls running | Passed |
| Dump directories | Zero dump files | No new dump | Passed |

The comparison used unit identities. The [Task 38](../task38/README.md) stock entry and final handoff both matched F3. The additional failure was present on the existing stock boot, before the candidate, trial unit or cache could affect it. Its cause, onset and persistence after a reboot are **unverified**. The failure state was left intact. The exact unit identity and set differences are in the private record.

| Entry check | Result |
| --- | --- |
| Device | Both registered hardware identifiers matched on the first shell request. |
| Stock runtime | Both package versions, loader and libc digests, relative link and versioned performance target matched. |
| File inventory | All 314 entries matched the prior handoff. The same 39 paths were absent. Both package verification outputs matched byte for byte, including existing differences. |
| Delivery | All 26 USB checks passed on device. The manifest and report matched Task 38, including the approved build, patches 0001–0009, configuration marker 1 and three empty section differences. No USB binaries were transferred to the host. |
| Policy | 6,987 loaded rules and the policy file digests matched the previous stock handoff. No selection file or trial cache was present. |

The service command succeeded. The unexpected member was identified during the host comparison of the recorded snapshot. A later bulk manager query timed out. A targeted read of surviving processes and their individual units supplied the timing observations below. The timeout occurred after the failure snapshot.

## S1 · Read-only observations from the existing stock boot

Times are seconds since boot. Manager timestamps use the monotonic clock. Z02 uses the earliest surviving instance's start tick at 250 ticks/s, following [Task 34](../task34/README.md). This boot predates the experiment and is excluded from D.

| Boot | Manager security start–end | Z02 | Generators start–end | U01 start | U01 active | System initialization target active | Manager finish | Q01 / P01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Stock entry | 3.854873–3.865803 | 4.000 | 4.429094–4.519441 | 11.618306 | 11.618492 | 15.564591 | 116.061993 | Absent |

Z02 preceded generator completion on this boot. Five surviving main processes passed the account, group, label and capability screen and had service start times before the initialization target. Their library overlap with a new D ranking remains unverified.

| Service | Main process start (s) | Default dependencies |
| --- | --- | --- |
| Y01 | 5.345522 | Off |
| U17 | 5.630271 | Off |
| Y05 | 11.613906 | Off |
| U01 | 11.618306 | Off |
| Y03 | 11.641171 | Off |

The host syntax check accepted a provisional oneshot with default dependencies disabled, ordering after the runtime mount and before the initialization target and all five candidate units. The target would want the unit. Manager dependency resolution, cycle checks, the manual rehearsal and directory publication on TV-D remain **unverified**.

**State handoff requires a decision before a rerun.** The device reported tmpfs for both runtime storage and temporary storage. The runtime mount was present even though its named mount unit reported no loaded definition. A state file written there before reboot would disappear before P01 could read it. Under the specified missing-file behavior, E2 and E30 would both run as D. A proposed alternative is a root-only, single-use state file in the trial directory on the persistent overlay, with logs and cache kept volatile. This alternative was neither deployed nor tested.

## S2 and S3 · Measurement status

| State | Completed boots / planned | Idle sweeps | Playback sweeps | Selected RELRO, D01, system dirty and Pss |
| --- | --- | --- | --- | --- |
| D | 0 / 3 | 0 | 0 | Unverified |
| E2 | 0 / 3 | 0 | 0 | Unverified |
| E30 | 0 / 3 | 0 | 0 | Unverified |

No first D idle sweep exists to establish the current top 30, their mapping counts, per-process page budgets or aggregate ceiling. No cache drops or playback runs took place. Coverage, misses, producer concurrency, image digests, cache storage, realized savings, startup and playback CPU, EOS and X01 playback timelines remain **unverified**. Neither state contrast can be computed. The late-start subset measured in Task 38 is excluded from these results.

## S4 · Device handoff

The recorded session lasted 243.77 s. No installation, reboot, service restart, failure reset, rule load, helper deployment, clip transfer, Q01 link, P01 script or state file was performed on TV-D. There was no trial transaction to reverse. The final runtime version and both digests matched stock. The full entry inventory was not repeated at exit. No post-rollback boot or playback is claimed.

Root mode was switched off, UID 5001 was confirmed and the directed disconnect was verified. Both project locks were released. The shared server remained running. X02 was present at the last failure-set observation. Its state at handoff was not sampled again.

## Assessment

| Dimension | Finding |
| --- | --- |
| Functional and stability risk | X02 was already present on stock. Candidate boot behavior and the effect of Q01 on other units remain unverified. |
| Memory benefit | No eligible boot measurements. E2 and E30 savings remain unverified. |
| Performance cost | Only existing stock timestamps are available. Incremental startup and playback costs remain unverified. |
| Implementation effort | The next run needs a passing stock gate, a reboot-safe state handoff and on-device ordering verification. Production deployment still requires the route B review. |
