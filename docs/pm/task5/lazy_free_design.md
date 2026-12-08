# Lazy release of free arena pages

The prototype adds `glibc.malloc.lazy_free_pages`. Zero is the default and disables the advice. A positive value sets the minimum number of whole interior pages in a consolidated free chunk before newly released pages can be marked `MADV_FREE`. The scope is public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`). [Allocator patch](../../../patches/lazy_free/0001-advise-newly-freed-arena-pages.patch)

## Placement and ownership

In the pinned source, normal arena free validates and merges a chunk at `malloc/malloc.c:4664–4701`. Fastbin drainage consolidates deferred chunks at `malloc/malloc.c:4810–4900`. The explicit `mtrim` path starts after the free-chunk metadata, aligns to a whole page and releases complete interior pages with `MADV_DONTNEED` at `malloc/malloc.c:5167–5195`.

The new helper runs after the merged headers, links and boundary tags are installed, under the existing arena serialization. It intersects the merged chunk's interior with the full pages of the portion newly freed by this event. That portion can be advised at most once during this free generation. Merging an already-free neighbor does not re-advise its old interior pages. If malloc reuses a chunk and the application later frees it again, the new free can advise its eligible pages. This conservative construction leaves out pages that only become whole across the edges of several smaller frees. It avoids storing extra chunk metadata inside memory that the kernel can discard.

Tcache entries are eligible when they return to arena consolidation. Separately mapped chunks retain their existing unmap path. Failed advice preserves the free operation and the caller's errno. There is no immediate discard fallback. The experiment leaves explicit trim and top trimming available.

## Cost and interpretation

Each eligible release adds one system call while holding the arena lock. The kernel can reclaim marked anonymous pages under pressure. Until reclaim, the same pages can stay resident. A later write cancels lazy-free eligibility. On ARMv7, clearing the page-table dirty bit can cause a minor fault on the next write even while the page remains resident. Reclaim can add allocation and zero-fill cost on reuse. Pages can retain prior contents until reuse or reclaim. [Linux madvise semantics](https://man7.org/linux/man-pages/man2/madvise.2.html), [Linux v6.6 MADV_FREE implementation](https://github.com/torvalds/linux/blob/v6.6/mm/madvise.c#L687-L702), [RPi4 results](lazy_free_results.md)

At the post-release valley, record process `Rss`, `Private_Dirty` and `LazyFree` from smaps_rollup. LazyFree is a kernel observation of eligible pages, with timing limits. It is not an RSS saving by itself. Compare the release duration and minor faults on the next allocation rise. The benchmark uses the same patched loader and libc with the tunable set to zero or four.

The main risks are arena lock time, partial coverage of fragmented free ranges, future changes to allocator metadata layout, and reuse latency under pressure. Treat smaps accounting, resident footprint and correctness as separate gates. The shared RPi4 experiment uses no forced memory pressure and makes no product applicability claim.
