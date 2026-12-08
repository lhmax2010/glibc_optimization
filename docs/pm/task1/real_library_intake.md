# Real library intake

- Absolute installation path, exact ARM ELF binary and any separate debug symbols.
- Product model, image BUILD_ID, glibc RPM version and relevant build provenance.
- Residency intent and the owner or document defining it. Record expected to unload, intended resident, or unknown.
- Every relevant open, close and symbol lookup call site, with source revision, flags, namespaces and reference ownership.
- Minimal reproduction, usage/finalize sequence, thread lifecycle, warm-up and cycle count.
- Accepted post-warm-up bytes per cycle and drift budget for expected-to-unload cases, or the plateau criterion for intended-resident cases.
- Access to a matching TV and the approved signing/deployment procedure for a future harness run.
