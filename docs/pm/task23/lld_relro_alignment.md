# RELRO start alignment across the archived TV shared libraries

At TV addresses, the estimated saving is **12 KiB at idle and 12 KiB during playback**. The archive has 1,385 shared-library identities (1,385 distinct ELF byte sequences). 1,318 have a 4 KiB-aligned RELRO start, 36 have a nonzero offset, and 31 have no RELRO header. 0 layouts have writes in the protected prefix and therefore have no translated estimate. H-prefixed aliases designate distinct historical ELF bytes for an alias with a newer local image. Historical images receive no current-process credit. [Full image and mapper ledger](evidence/alignment.json)

The model keeps the relative offsets of all existing relocation writes in the loader-protected pages and moves the payload start to the next page boundary. The end can be padded to preserve protection. It counts distinct destination pages at 4 KiB, including writes crossing a page boundary, packed relative relocations and the ARM TLS descriptor's second word. An image with a write before the nominal start cannot be translated from the payload alone. Page-level savings are capped independently at each process's observed RELRO Private_Dirty. Mixed or unattributed VMAs receive no credit. These figures estimate the reduction from selecting beneficial layouts, with unchanged mapping populations. They are not observations of a rebuilt TV. [ELF model and process cap](evidence/alignment.py)

## Top 20 images

Ranking uses the larger state-specific ceiling, then the larger mapper count, then the alias. Zero rows are ties. Each pair of mapper counts and estimates is ordered idle / playback.

| Image | Start offset B | Written RELRO pages before / aligned | Mappers | Estimated saving KiB | Leading pad B |
| --- | --- | --- | --- | --- | --- |
| L2951 | 2368 | 577 / 576 | 1 / 1 | 4 / 4 | 1728 |
| L2953 | 3536 | 41 / 40 | 1 / 1 | 4 / 4 | 560 |
| L58 | 4004 | 3 / 2 | 1 / 1 | 4 / 4 | 92 |
| L01 | 0 | 2 / 2 | 107 / 108 | 0 / 0 | 0 |
| L02 | 0 | 2 / 2 | 107 / 108 | 0 / 0 | 0 |
| L03 | — | 0 / 0 | 107 / 108 | 0 / 0 | 0 |
| L1711 | 0 | 1 / 1 | 101 / 102 | 0 / 0 | 0 |
| L2118 | 0 | 5 / 5 | 101 / 102 | 0 / 0 | 0 |
| L1056 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1159 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1160 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1269 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1270 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1271 | 0 | 2 / 2 | 100 / 101 | 0 / 0 | 0 |
| L1272 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1276 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1279 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1281 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1282 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |
| L1348 | 0 | 1 / 1 | 100 / 101 | 0 / 0 | 0 |

## File size and virtual address span

Padding only the initial boundary would require 0–4,095 bytes per image, adding 49,400 bytes across the listed identities before any existing gap is consumed. This is the sum of local padding requests. Actual file bytes and PT_LOAD span depend on the other segment starts, maximum page size and end padding. A target-wide LLD option can affect several segments. File length and mapped span therefore need separate measurements.

| Public thorvg link | Start offset B | Written RELRO pages | ELF file B | File change B | PT_LOAD span KiB | Span change KiB |
| --- | --- | --- | --- | --- | --- | --- |
| c0 | 3744 | 3 | 3800216 | 0 | 704 | 0 |
| separate load segments | 0 | 2 | 3933576 | 133360 | 644 | -60 |
| 4K separate load segments | 0 | 2 | 3806600 | 6384 | 520 | -184 |

The baseline translation predicts 2 protected pages with relocation writes for the control, matching both actual separated-segment links. PT_LOAD span includes virtual holes between the first and last loadable pages. Its change is not RSS. Across current mappings the adverse destination-page count before any dirty cap is 0 at idle and 0 during playback. A product relink is still needed to measure file offsets, the final relocation stream and memory use for a candidate. [Public same-object link procedure](../task22/evidence/layout_trials.py) · [Original control](../task22/llvm_vs_gcc_relro.md)
