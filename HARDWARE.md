# Hardware evidence and compatibility

Evidence reviewed locally on 22 December 2026. The [serial join experiment](BENCHMARKS.md) passed on a Quadro P2200 with Vulkan.

## Demonstrated configuration

The [post-run inventory](environment.json) records Ubuntu 24.04 x86-64, CPython 3.12.3, NVIDIA driver 580.196.07 and Vulkan loader package 1.3.275.0-1build1 on the compute host. These versions describe the machine after the experiments. Minimum supported versions have not been established.

The accepted desktop target is the dedicated NVIDIA Quadro P2200 system running Linux, X11 and Vulkan through the project's pinned wgpu-native installation. This is a tested configuration, not a portability matrix. Other GPUs, Wayland, Windows desktop execution, multi-GPU operation and an independent bootable OS are not established by this evidence.

The preserved `v0.4-accepted` reference is `e75f7e8ba755d8a58837a474f2705c367549d89f`. The private tag was verified against GitHub on 22 December 2026.

[Original X11 frame 120](attended-063.png) shows the dock at 1920 x 1080 on 19 December. The captured window establishes the desktop appearance at startup. The operator report covers physical interaction.

The acceptance run verified 1,993 release files and startup. The operator exited after 446.60 seconds and 9,781 submitted frames, with browser, Doom and native cleanup returning. Operator use and the scoped Claude review support an **attended, host-assisted desktop alpha**. They do not establish autonomous GPU ownership or production reliability.

Linux/systemd ownership, X11 input and presentation, host submission/wait, Chromium process management, NVML sampling and SDL software rendering for Doom remain host dependencies. Whole-device utilization is not evidence that Doom executes on the GPU. Native Files/Notes/Pinball keyboard delivery and broader storage navigation were specifically unresolved at acceptance.

## First frame on the P2200

On 22 December the isolated [capture](desktop.png) at `456c62db05269c6e793b1e7688e65c4f711b330b` completed all four submissions. The [phase log](offscreen.json) records host wall time. Bootstrap encoding took 103.804 seconds before the first submit. The measured interval includes resource and pipeline creation. No single compiler or driver operation has been isolated as its cause. The readback shows two empty windows, labels, window controls and a caret. The PNG preserves the original RGBA bytes. No display server, physical monitor or keyboard was exercised.

## Editor transition

In a separate [editor capture](editor.png) from source 26678df0840960ecc8a1c8652268a59d54007736, the host sent a fixed sequence of nine key presses and releases after the initial composition. The [phase log](editor.json) records seven completed submissions. Files displays the expected nine characters and a caret. Notes remains empty. The host waited between stages for diagnosis. No physical input device was involved.

## Physical display remains unresolved

An experimental Files and Notes build showed a white screen and pointer on the monitor. The NVIDIA driver reported Xid 8. A completed offscreen frame isolates the rendering stages but does not clear that incident. Physical presentation, keyboard input and recovery still need testing. The archive includes the frame and measurements only. It contains no desktop launcher.
