# How long does one full bytecode batch take?

On 22 December 2026 a Quadro P2200 executed 64 programs in one Vulkan compute dispatch. Two GPU timestamps bracketed the compute pass. The host measured the larger operation separately. See the [original measurements](capacity.json).

| Measurement | Single observation | Scope |
|---|---:|---|
| GPU interval | 1.547104 ms | One compute pass, including the interpreter |
| Host elapsed | 1,060.419 ms | Runtime construction through device teardown |
| Host process CPU | 1,057.488 ms | CPU time across process threads over the same interval |

These intervals overlap. Subtracting the GPU interval from wall time does not measure CPU work. One observation cannot establish throughput, a typical latency or a speedup.

## Reproduce

Follow [installation](INSTALL.md) on the dedicated host. The adapter must expose `timestamp-query`. From the package root, under an external time limit, run

```sh
python3 -B -m research.direct_gpu.alpha_capacity
```

Read `compute_pass.total_ns` for the device interval. The general runtime metric `gpu_execution_seconds` remains null. The timestamp reader multiplies the difference between the two query values by the reported period in nanoseconds. The observed difference was 1,547,104 units at 1 ns per unit. The runner stops if timestamps are unavailable or the measured interval is not positive.

## Compare with the CPU on the same host

The [compiled CPU reference](cpu-reference.json) ran the same 64 programs on the same machine in a separate session. Its single-threaded interpreter loop took **0.132094 ms**, less than the GPU pass. It started after input parsing and arena allocation. The GPU pass also claimed tickets, assigned memory ranges and recorded completions. These are different execution boundaries.

The CPU subprocess took 2.290673 ms including process launch and data exchange. This excludes compilation, input generation and Python verification. Do not compare it directly with the GPU runner's full lifecycle. Neither observation is a statistical estimate.

From a writable extraction on Linux x86-64 with CPython 3.12 and GCC's C++ driver at `/usr/bin/c++`, run

```sh
python3 -B -S -m research.direct_gpu.alpha_cpu_reference
```

The runner compiles the included C++17 source in a temporary directory, sends a 16,396-byte instruction packet and checks 64 task sums and terminal states. It submits no GPU commands. The source's original pre-build comment is preserved so its bytes match the measurement. The recorded compiler version was 13.3.0 with `-O3 -DNDEBUG -std=c++17`. Check `input_sha256` and `source_sha256` against the record. The GPU and CPU use different descriptor layouts for the same program list.

## What runs on the device

The host supplies 64 programs, the current batch limit, and requests two workgroups of 32 invocations. Ticket order and arena offsets can vary. A request for two workgroups does not guarantee simultaneous execution.

Program i, numbered from 0, reserves 64 + i words. It fills each word with 2^32 − 1 − i, then repeats multiply by three and add i + 5 fourteen times. SUM and HALT finish the program. That makes 31 bytecode instructions per program and 1,984 across the batch. These counts describe CodaRoq bytecode, not GPU machine instructions.

The host checks each word against the following closed form modulo 2^32.

```text
(-1 - i) * 3^14 + (i + 5) * ((3^14 - 1) / 2)
```

It also checks the sum, all 64 completion IDs and an exact partition of 6,112 words. The application arena occupies 24,448 bytes. The host uploaded 18,720 bytes through the API, read 27,280 bytes for validation and read another 256 bytes for timing. Timestamp resolution and readbacks occur outside the measured pass. One compute dispatch still requires host initialization, submission, waiting and data collection.
