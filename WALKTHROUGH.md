# Research Alpha demonstration

The package contains five runnable compute experiments and three recorded frames. Use a dedicated Quadro P2200 host and complete [installation](INSTALL.md) before the live demonstration. Run each command from the extracted package root. Stop on error. Never substitute recorded output for a failed live run.

## Explore the scheduler offline

From the verified package root, use CPython 3.12 with its standard library. Skip the dependency installer for this step.

```sh
python3 -I -S -B explore.py --seed 116
```

The CPU recalculates the reduction trees for three recorded seeds and compares the replies with [the baseline](scheduler.json), [two boundary cases](scheduler-extremes.json) and the four [handoff words](handoff.json). The expected rejection is a fixed value. A mismatch stops the script. This checks arithmetic and accounting, without validating the device, submission counts or timings.

Try seeds from 0 through 255. Look at `selected_slots` and `host_literal`. Seed 23 selects three slots. Its explicit command occupies 36 ASCII bytes. Seed 116 selects all eight and needs 71 bytes, beyond the 40-byte single-command limit. A short GPU-side reference can still request that expansion. The output under `prediction` is calculated locally, even for seeds that have hardware records.

## 1. Run a program batch

```sh
python3 -B -m research.direct_gpu.alpha_programs --seed 4294967295
```

Find `compute_dispatches` and `verified_words` in the output. Expect one dispatch and 448 verified words. Read the three tasks' offsets and lengths. Together they must cover the arena without overlap. Completion order may vary. The [instruction walkthrough](PROGRAMS.md) explains why the largest unsigned seed produces a small first result.

### Measure a full batch

On a device supporting timestamp queries, run `python3 -B -m research.direct_gpu.alpha_capacity`. Expect 64 completed tasks, 1,984 bytecode instructions and 6,112 verified words. Compare the device interval and host elapsed time using the [timing guide](CAPACITY.md).

For a separate CPU measurement, follow the compiler requirements and command in [the same guide](CAPACITY.md). Check that all 64 task sums match. Compare the two execution intervals with their different setup and scheduling costs in mind.

## 2. Follow a dependency

```sh
python3 -B -m research.direct_gpu.alpha_demo
```

Compare the two JSON cases. Each has one explicit compute submission, three dispatches and one final readback. The balanced variant lets GPU work determine subsequent dispatch counts. Both digests must be 3409036879. The [measurement notes](BENCHMARKS.md) separate API payload sizes, elapsed time and CPU time. The demonstration makes no speedup claim.

## 3. Let the GPU choose the next tasks

~~~sh
python3 -B -m research.direct_gpu.alpha_scheduler --seed 23
~~~

Expect one intentional rejection followed by two successful commands. Compare the GPU page counts with the [scheduler walkthrough](SCHEDULER.md). All four replies arrive together.

## 4. Compare the same work with and without an intermediate host decision

```sh
python3 -B -m research.direct_gpu.alpha_handoff
```

Check that both paths return the same four verified words. The host-directed path submits twice and reads twice. The GPU-directed path submits once and reads once. [Measurement boundaries](HANDOFF.md) explain why the timings do not establish a speedup.

For a repeated measurement, run `python3 -B -m research.direct_gpu.alpha_paired`. Compare the 12 pairs with the [recorded series](paired.json). Each path goes first six times. The two warm-ups are excluded from the medians.

## 5. Inspect the attended desktop and GPU editor

Open the [v0.4 desktop](attended-063.png) to see the actual X11 window at startup. This earlier host-assisted session is separate from the following editor experiment.

These images come from separate P2200 runs. Neither is a mock-up. Both are offscreen texture readbacks. The desktop executable is outside this compute package.

| Empty workspace | After synthetic input |
|---|---|
| [![Empty Files and Notes](desktop.png)](desktop.png) | [![GPU ready in Files](editor.png)](editor.png) |
| [Initial render log](offscreen.json) | [Input and render log](editor.json) |

Open the second image at full size. The active Files pane on the left contains **GPU ready** and reports 9 bytes. Notes on the right still reports 0 bytes. The host supplied 18 synthetic key events. The GPU routed them to the focused editor, updated its contents and rendered the result. The host submitted and waited for each stage, then copied the frame back. No physical keyboard, saved document or monitor output was verified by this experiment.

## What remains open

The processor still requires host setup, submission and verification. The desktop still needs physical display and input validation after an earlier white-screen failure. See [hardware evidence](HARDWARE.md) and [known limitations](LIMITATIONS.md).
