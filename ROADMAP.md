# Roadmap

1. **Reproduce the execution boundary.** Run the same dependency graph on a clean host, record driver and toolchain versions, and compare repeated trials with randomized order and separate GPU timestamps.
2. **Recover the visible desktop.** Confirm a first frame on the physical display, then verify the first keystroke, text persistence, focus changes and application relaunch. Preserve the attended desktop as a fallback reference.
3. **Reduce host decisions.** Extend GPU scheduling, dependency resolution, process lifetime and dynamic allocation. Measure how long useful work continues without further submissions or host reads.
4. **Build an installable beta.** Require a reproducible image, dedicated test disk, recovery path, rollback and developer kit before offering installation.
5. **Investigate direct I/O.** Demonstrate controlled single-device storage and networking before expanding the architecture. Multi-GPU work follows v1 acceptance.

Each milestone needs independent evidence. The alpha carries no delivery date for the later milestones.
