# Three programs, one compute dispatch

The CodaRoq processor executes its own 32-bit bytecode inside a WGSL interpreter. Each program gets a private range in a common arena. GPU invocations claim tickets, reserve words with an atomic counter, execute instructions and append task IDs to the completion queue. The host supplies a fixed batch and a five-instruction budget. This experiment needs no second compute dispatch or CPU decision between instructions.

## Reproduce

After [setup](INSTALL.md), run from the extracted source root on the supported GPU.

```sh
python3 -B -m research.direct_gpu.alpha_programs --seed 4294967295
```

Use a dedicated test machine with an external runtime limit. The runner rejects out-of-range seeds and fails if any completion, word, offset, instruction count or reduction differs from the reference. The [observed JSON](programs.json) includes source and capture metadata alongside the runner output.

| Task | Instructions before HALT | Words | Observed unsigned sum |
|---|---|---:|---:|
| 0 | Fill with seed, add 7, multiply by 9, sum | 256 | 13,824 |
| 1 | Fill with 4,294,967,295, add 2, XOR with seed, sum | 128 | 4,294,967,040 |
| 2 | Fill with seed, sum | 64 | 4,294,967,232 |

Arithmetic wraps modulo 2³². The seed deliberately exercises overflow. Try another unsigned 32-bit seed to change the inputs. The host checks each word with closed-form arithmetic. Task order can change. The recorded completion order was 2, 0, 1. Offsets may also change but must cover all 448 words exactly once.

## What the measurement means

One Quadro P2200 run on 22 December 2026 used one workgroup and one explicit compute submission. The host uploaded 268 bytes of descriptors, code and queue state. After completion it read 1,940 bytes across three buffers. These are API payload counts. Driver traffic and physical PCIe bytes were not measured.

Elapsed time was 1,069.448 ms and host process CPU time was 1,060.408 ms from runtime construction through verification and cleanup. The synchronous queue wait took 34.549 ms. None of these is GPU kernel time. The host loads bindings, creates resources, submits, waits, reads back and verifies. Each task terminates within its first quantum. This run does not demonstrate reclamation, preemption, sustained CPU independence or direct execution of arbitrary machine code.
