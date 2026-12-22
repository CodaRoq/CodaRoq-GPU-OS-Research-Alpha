# Known limitations

- **Platform.** The published compute protocol targets a single NVIDIA Quadro P2200 with a working Linux Vulkan stack. No portability or multi-GPU claim is made.
- **CPU dependence.** Device-side decisions are bounded by the recorded graph. Host process time includes driver and verification work. No measured idle-CPU guarantee exists.
- **Scope.** The serial join has two fixed seeds and one final digest. The 64-program measurement covers a single compute pass. The paired decision timings cover one input in one session. There is no energy measurement or verified comparison with another project.
- **Display.** A later Files and Notes session showed a white screen and a pointer. The NVIDIA driver logged Xid 8. The submission returned without confirmed queue completion. A separate system memory exhaustion report does not establish the cause.
- **Applications.** The attended alpha had incomplete text entry, restart and integration behavior. Browser and game execution relied on host components. No game data is required for the compute demonstration.
- **Deployment.** This research snapshot has no supported bare-metal installer, secure isolation guarantee, direct NVMe stack, autonomous networking or production recovery guarantee. Keep it away from production workloads.
