# Removing one host decision

From the extracted package root after setup, run `python3 -B -m research.direct_gpu.alpha_handoff` on the dedicated test host.

Both paths reduce the same five initial values on the GPU. In the first path, Python reads the root, selects child slots and sends their values back. In the second, a GPU workgroup resolves the successor from the root before the host reads either result. Both replies matched an independent CPU calculation, including the two page accounting words.

| Recorded API activity | Host selects children | GPU selects children |
|---|---:|---:|
| Explicit compute submissions | 2 | 1 |
| Upload calls | 2 | 1 |
| Readback calls | 2 | 1 |
| Command bytes uploaded | 60 | 24 |
| Reply bytes read | 16 | 16 |

The [P2200 observation](handoff.json) shows one fewer host round trip and 60% fewer uploaded command bytes for this input. The device still needs host initialization, submission and final collection. API counts exclude internal driver operations and do not measure physical bus traffic.

Seed 23 keeps the explicit child list within the single-command limit of 40 bytes. The host path ran first. Each path used a separate console on the same device. Timings cover command recording through final readback, including any lazy pipeline setup. The CPU reference runs afterwards. Cache state and fixed order prevent a speedup claim from that first observation.

## Repeat the comparison on a warm console

Run `python3 -B -m research.direct_gpu.alpha_paired` in a fresh process after installation. This variant uses one console for both paths. It warms each path once, then runs 12 pairs with six starts per path in shuffled order (shuffle seed 20261222). Each trial checks all four reply words and the API counts above. A mismatch stops the experiment.

On 22 December 2026 the GPU-selected path had lower elapsed time in each of the 12 pairs on one Quadro P2200. The host still submitted the work and read the results. Both paths performed the reductions on the GPU.

| Median over 12 trials | Host selects children | GPU selects children |
|---|---:|---:|
| Elapsed time | 11.285 ms | 10.018 ms |
| Process CPU time | 2.993 ms | 1.453 ms |

The host clocks cover command recording, intermediate decisions and blocking reads. Process CPU time includes process threads. Neither clock measures GPU execution time alone. This single session used one input and a shared cache. It cannot establish a general speedup or predict another machine's latency.

### Elapsed time by pair

| Pair | First decision | Host (ms) | GPU (ms) |
|---:|---|---:|---:|
| 1 | Host | 11.099 | 10.147 |
| 2 | Host | 10.796 | 10.166 |
| 3 | Host | 11.345 | 10.319 |
| 4 | GPU | 12.014 | 10.761 |
| 5 | GPU | 12.175 | 10.688 |
| 6 | Host | 11.889 | 10.033 |
| 7 | GPU | 10.413 | 9.413 |
| 8 | Host | 10.572 | 9.874 |
| 9 | Host | 11.323 | 9.900 |
| 10 | GPU | 11.429 | 10.003 |
| 11 | GPU | 11.246 | 9.914 |
| 12 | GPU | 11.031 | 9.637 |

[Raw nanosecond measurements](paired.json) include both excluded warm-ups. To reproduce the table, group the entries in `pairs` by `decision`, take the median of each clock separately and divide by 1,000,000. Compare output words and API counts exactly. Expect timings to vary.
