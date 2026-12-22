# Let a GPU result choose the next tasks

How much can a queue decide before the host reads it? The host supplies four command strings in one batch. The GPU chooses active children from earlier results and handles a missing dependency without asking the host for a replacement.

## Run

After [setup](INSTALL.md), use a dedicated test host with an external runtime limit.

~~~sh
python3 -B -m research.direct_gpu.alpha_scheduler --seed 23
~~~

The decimal seed becomes hexadecimal `17` on the wire. Values from 0 to 255 are accepted. Changing the seed can change the third command's task count.

| Command | GPU action | Observed result | Page grants / releases |
|---|---|---:|---:|
| `17 - 2 3 - 5 - 7` | Reduce five occupied slots through a tree | 1429428306 | 12 / 12 |
| `%1.2*` | Request children from an absent slot | Rejected, 0xd0000001 | No success record |
| `%1*` | Derive children from the first root | 3229874082 | 9 / 9 |
| `%1.3*` | Derive children from the third slot of command one | 702642723 | 7 / 7 |

The missing input is intentional. It checks that rejection preserves valid state. The low byte of a source selects up to eight children. If the mask is zero, the first slot is selected. The independent CPU reference predicts three children for the root and two for the selected leaf. The host checks digests, logical ticks, page balances and the rejection code after the readback. Child counts in the JSON are reference calculations.

## Change the work without changing the submission count

Run the same command with `--seed 33` and then `--seed 116`. These inputs exercise both extremes of the selection mask. The initial tree still occupies five slots. Only the first value changes. The GPU computes the first result before deciding which children to run for command three.

| Decimal seed | First result | Low byte | Predicted children | Third result | Third grants / releases |
|---:|---:|---:|---:|---:|---:|
| 33 | 252505856 | 0x00 | 1 | 305458396 | 4 / 4 |
| 116 | 1012085759 | 0xff | 8 | 1529192090 | 15 / 15 |

[Both P2200 runs](scheduler-extremes.json) used one 36-byte upload, one explicit compute submission and one 32-byte readback per batch. A zero mask activates the first child to keep the reduction defined. A full mask activates all eight. The fourth result stayed at 702642723 because its source slot was unchanged. The CPU reference predicted the child counts and checked the returned digests and allocation counters. The device does not report a separate child count.

The two batches ran sequentially in one process with separate devices and no cache reset. Timing differences cannot be attributed to fan-out alone.

## Measurement boundary

The [Quadro P2200 run](scheduler.json) used 36 bytes of command data, one explicit compute submission and one 32-byte readback. No host read or scheduling decision occurred between commands. The successful commands reported 28 grants and 28 releases from a logical page pool. The host still allocates the backing buffers.

Upload through final readback took 128.817 ms. Total elapsed time was 1,515.079 ms including bindings, device setup, compilation, checks and teardown. Host process CPU time was 1,514.212 ms. These are single observations. They do not measure kernel time, physical PCIe traffic or CPU savings. The bounded queue still needs a host to initiate the next batch.
