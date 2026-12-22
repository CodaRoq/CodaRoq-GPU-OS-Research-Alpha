# Architecture

## Execution boundary

The central question is how much work can progress between host decisions. We count explicit compute submissions, intermediate CPU reads and payload bytes separately. A single submission can contain several dispatches. It says nothing about how much CPU time the driver or the reference calculation consumes.

```text
Host      select P2200 → allocate queues → upload seeds → submit graph
                                                           │
GPU       producer A ──→ FIFO A ──┐                        │
          producer B ──→ FIFO B ──┴→ ordered join → result FIFO
                                                       │
Host                                read final state ←─┘
                                    validate against independent reference
```

### Bounded scheduling

The baseline uses independent source queues. The balanced graph starts from one wrapped queue. The first dispatch emits work and writes indirect arguments. The second producer and the join follow device decisions. The queue head and item count belong to the GPU during the graph. A join cannot consume a lone input or overwrite a full destination. Source order determines the reduction even if the producers finish in another order.

Each serial stage stores phase, digest, completion count and two pairs of generation and child counters in seven 32-bit words. A bounded four-turn slice parks unfinished work. A subsequent dispatch must be available for continuation. This is a specific protocol for dependency resolution rather than a general preemptive kernel.

### Program and data model

The current processor research uses WGSL compute entry points, typed buffers and an explicit instruction and state model. The compute demo exercises the resident stream path directly. It does not execute a general native application binary. The host allocates Vulkan resources through wgpu. Device code manages logical work and reuse within those pools. The system still needs a host for persistent storage and display transport.

### Desktop

The accepted desktop uses a Linux and X11 host. The newer two-editor path splits startup into background preparation, compute, per-window rendering and composition. GPU-side editing, routing and layout are distinct from host input acquisition and presentation. A successful texture readback proves rendering up to that boundary only.
