# CodaRoq GPU OS

**The GPU is the Computer.**

## Research Alpha 1

[Download the complete source package](research-alpha-1-37b96477.zip?raw=true) including shaders, runtime, tests and recorded results. The files displayed here are a reading guide. Extract the linked package before following any commands. GitHub's Code download contains the package as a nested ZIP.

SHA-256 of the linked ZIP
```text
37b96477131a71a9fe40fbddac999f4e54b05a2f5926c455a101539ea9d6f6c0
```

This alpha requires a host. It demonstrates GPU scheduling and bytecode execution. The desktop images document separate experiments. No bootable OS or desktop installer is included.

[Source license](COPYING) · GPL-2.0-only

A general-purpose GPU-native operating system and processor execution architecture under active research.

[Explore recorded results offline](showcase.html) · [Run the experiments](WALKTHROUGH.md)

**No P2200 available?** Use Python alone to [recompute the scheduler results](WALKTHROUGH.md). Change the seed to see how a result determines the next set of tasks.

In a [matched comparison](HANDOFF.md), moving one scheduling decision to the GPU reduced explicit compute submissions from two to one. Both paths returned the same results and memory accounting. In [12 warm pairs](HANDOFF.md) on a Quadro P2200, median elapsed time was 10.018 ms with GPU selection and 11.285 ms with host selection. Both paths ran the reductions on the GPU.

![The accepted host-assisted desktop on the Quadro P2200](attended-063.png)

*19 December 2026. Native 1920 x 1080 X11 window capture from the attended v0.4 session. The desktop executable is separate from this compute package.*

![Files and Notes after synthetic key events on the P2200](editor.png)

*Real GPU texture, 1280 × 800, 22 December 2026. The GPU routed synthetic input to Files. The host read back the result without X11. It does not establish physical display output.*

## What can a GPU decide after a submission?

In the [scheduler experiment](SCHEDULER.md), the GPU rejected one missing dependency, used earlier results to create child tasks and reported 28 logical page grants and 28 releases. The host sent one batch and read the answer once.

A separate experiment gives two producers work and makes a third stage wait for their results. In the balanced variant, a GPU shader decides where to send the next result and whether to start the dependent stage. The host records a bounded graph once per case and checks the answer after completion.

On a Quadro P2200, both schedules returned **3409036879**. The balanced case needed 36 input bytes and 200 bytes of results. The baseline used 72 and 264. Those figures describe a small correctness experiment. They do not predict general application speed.

[Set up the experiment](INSTALL.md) · [Inspect the measurements](BENCHMARKS.md) · [Read the architecture](ARCHITECTURE.md)

## What can I run?

Start with [three bytecode programs](PROGRAMS.md) to inspect the GPU allocator, instruction execution and completion order. Then test dependent work with the serial join benchmark below.

With the pinned dependencies and a compatible Linux host, run the following command from the source root.

```sh
python3 -B -m research.direct_gpu.alpha_demo
```

A successful run prints one JSON object with two validated cases. A missing or ambiguous P2200 stops the experiment. The runner has no software renderer.

The desktop is a separate research track. An attended desktop alpha ran with two windows, native applications and host-assisted programs. The current Files and Notes experiment has a known display failure. See [hardware evidence](HARDWARE.md) before attempting to reproduce any result.

## How much time was spent in the compute pass?

In a [64-program batch](CAPACITY.md), device timestamps measured 1.547 ms for a single compute pass. The host measured 1,060.419 ms including setup, validation and cleanup. The GPU completed 1,984 bytecode instructions and all 6,112 words matched the independent calculation. The compiled CPU loop took 0.132 ms on the same programs with memory already allocated. It was faster in this single observation. The GPU pass also handled task scheduling and allocation.

## Where the CPU still participates

Linux, the NVIDIA driver, Vulkan, Python submission, transfer and final verification remain essential. The desktop additionally uses host input and presentation services. Independent boot and sustained CPU-free execution are research goals.

[Release notes](RELEASE_NOTES.md) · [Limitations](LIMITATIONS.md) · [Roadmap](ROADMAP.md)
