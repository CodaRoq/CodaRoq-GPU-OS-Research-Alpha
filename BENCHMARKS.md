# Producer and consumer scheduling on a Quadro P2200

## Reproduce the experiment

Follow [installation](INSTALL.md) on a dedicated host. From the source root run the finite demo under an external runtime limit.

```sh
python3 -B -m research.direct_gpu.alpha_demo
```

The runner creates one shader module and executes two separate cases in order. It prints JSON only after both checks and device teardown. Compare the digests, byte counts and submission counts with the [recorded result](p2200.json). Times will vary. Stop on any failure and check the driver before further use.

## Observed on 22 December 2026

Source commit `04901e4f6a6d2f01f82d4444472d016abf1444b1`, Linux, Quadro P2200, Vulkan, wgpu 0.33.0. Both cases passed against the CPU reference.

| Case | Upload | Readback | Digest | Elapsed (ms) | Host process CPU (ms) |
|---|---:|---:|---:|---:|---:|
| Two independent producers | 72 B | 264 B | 3409036879 | 913.346 | 916.048 |
| GPU-balanced producers | 36 B | 200 B | 3409036879 | 850.802 | 819.584 |

Each case used one explicit compute submission, three recorded dispatches and one final result read. Byte counts describe the experiment payload only. Host process CPU time sums threads and can exceed elapsed time. Both clocks include pipeline construction, reference computation and validation, and exclude initial device and module creation. Each case ran once in fixed order. These observations do not establish a speed advantage or GPU-only runtime.

## Actual code and expected workload

Source: research/direct_gpu/console_bench.py, check_serial_join; research/direct_gpu/console.py, record_serial_pair and record_balanced_join; research/direct_gpu/console.wgsl, balance_join_lead, balance_join_tail and balanced_join_store_vote.

Both cases use seeds 20 and 5 in capacity-eight wrapped scratch rings with initial head 7. Each producer executes two archive phases; the dependent consumer uses both producer results. The CPU reference independently calls _archive_leaf and _archive_stream with a four-turn budget, validates every seven-word stage record, confirms emptied source/intermediate rings and checks the final output ring contains the expected digest. 

| Property | serialjoin | serialjoin+ |
|---|---|---|
| Root input uploads | Two separate 36-byte rings | One wrapped 36-byte ring containing both seeds |
| GPU scheduling | Two recorded producer stages plus dependent consumer | GPU vote routes the second root and enables the consumer |
| Submitted command buffers | 1 | 1 |
| Recorded compute dispatches | 3 | 3: lead direct, tail and join indirect |
| Stage records copied | Three x 28 bytes | Two x 28 bytes; producer accounting combined in reference |
| Readback allocation | 264 bytes | 200 bytes |
| Seed upload bytes reported | 72 | 36 |

The result dictionary reports digest, compute_submits=1, dispatches=3, readbacks=1, upload_bytes and readback_bytes. These byte counts describe this fixture's seed rings and copied result packet, not shader compilation, all resource initialization, queue protocol overhead or total PCIe traffic.

## GPU versus host

GPU: stream computation, dependency work, ring consumption, result publication, and in the plus variant the route/enable votes. There is no host readback between producer retirement and consumer execution.

Host: adapter selection, dependency loading, shader/pipeline creation, allocations, seed upload, command recording, submission, copies, final blocking readback and independent CPU reference validation. Three dispatches are recorded by the host; this is not a self-booting GPU OS or a proof that all future scheduling is CPU-free.

The underlying check returns no timestamps. The demo wraps that check with host clocks. Do not claim a speedup or compare directly with GCPU's AI-agent/A100 figures from this correctness fixture. Timing the whole command would include bootstrap, compilation and CPU validation; any later performance protocol must identify those costs and cold/warm state explicitly.
