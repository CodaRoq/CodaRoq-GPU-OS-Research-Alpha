# Research Alpha 1 · Candidate notes

This candidate pairs a reproducible GPU scheduling experiment with evidence from a separate desktop prototype.

| Component | Evidence | Scope |
|---|---|---|
| Offline scheduler explorer | [Python walkthrough](WALKTHROUGH.md) | CPU recomputation of three recorded seeds and four handoff words without GPU dependencies |
| Compiled CPU reference | [Separate observation](cpu-reference.json) | Same program list, 64 task sums checked, zero GPU submissions |
| Full bytecode batch | [GPU timestamps](CAPACITY.md) | One dispatch, 64 tasks, 6,112 verified words and separate host timing |
| Host decision comparison | [Matched reductions](HANDOFF.md) | Identical results with one fewer host readback and submission |
| Paired decision timing | [All 12 pairs](paired.json) | Host elapsed and process CPU time with balanced ordering on one warm console |
| Dynamic scheduler | [Four commands](SCHEDULER.md) | Data-dependent child tasks, rejection and page accounting within one submission |
| CodaRoq bytecode | [Three programs](PROGRAMS.md) | One dispatch, three disjoint allocations, 448 verified words |
| Resident producer and consumer graphs | [P2200 results](p2200.json) | Checked stage counters, FIFO state and digests against a CPU reference |
| GPU editor | [Recorded demonstration](WALKTHROUGH.md) | Offscreen rendering after synthetic key events |
| Host-assisted desktop | [Hardware notes](HARDWARE.md) | Earlier attended alpha with operator exit |
| Current Files and Notes presentation | [Known limitations](LIMITATIONS.md) | Physical display unresolved |

The finite runner isolates scheduling from the interactive console. Each case has an independent final check and reports elapsed and process CPU time. Refer to [benchmarks](BENCHMARKS.md) for measurement boundaries.

This is source-level research. No operating system installation, driver replacement, commercial support or compatibility guarantee is included.
