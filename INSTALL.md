# Research Alpha installation

Use the extracted Research Alpha 1 source package. The [bytecode runner](PROGRAMS.md) was tested at `30f9930e79bb1df4342a9253ac54b51217ed9552`. The serial join runner was tested at `04901e4f6a6d2f01f82d4444472d016abf1444b1`. The demo is a compute experiment. Setup writes dependencies to the extracted directory. It does not install a boot loader or replace drivers.

## Exact platform boundary

Use a fresh source directory on Linux x86-64 with one NVIDIA Quadro P2200. Verify the package against an independently obtained digest, then run `sha256sum -c SHA256SUMS` in the extracted directory. Use CPython 3.12 or newer with matching wheels for all [locked dependencies](DEPENDENCIES.md). An already working NVIDIA Vulkan driver/loader and user device access are prerequisites. Driver/OS installation is outside this recipe. CUDA/nvcc, GCPU, model weights, a display, and downloaded Doom assets are not required for these compute-only checks.

The five GPU demonstrations and the optional paired timing runner require exactly one physical NVIDIA P2200 Vulkan adapter through runtime/vulkan.py. No runner accepts a command-line adapter override. A100, another NVIDIA model, CPU/software adapters, and ambiguous P2200 matches are not substitutes. All six GPU commands enforce the device selection even if CODAROQ_EXPECT_GPU is unset.

The [capacity experiment](CAPACITY.md) additionally requires GPU timestamp queries. It has no host clock fallback.

## Checkout-local dependencies

From the root of the verified snapshot, using the selected Python interpreter with pip available:

~~~sh
python3 scripts/bootstrap.py
~~~

The existing script installs wheels into .deps using requirements.lock and --require-hashes --only-binary=:all:. It refuses existing .deps and root STOP. Do not merge, delete or repair an existing dependency directory as part of this recipe; use an independently approved fresh snapshot. Installation can access the package index; an offline environment needs an independently supplied complete wheel source and a separately reviewed install route. No ambient-package fallback is supported.

bindings() requires checkout-local locked distribution versions, sets Vulkan, rejects WGPU_LIB_PATH and WGPU_DEBUG=1 overrides, and imports the local wgpu. The lock currently pins wgpu 0.33.0, rendercanvas 3.0.1, numpy 2.5.5, cffi 2.1.1 and pycparser 3.12. The [clean installation record](bootstrap.json) covers CPython 3.12.3 on Linux x86-64. It identifies the earlier package used to verify the same bootstrap script, lock file and runtime. This edition adds the scheduler and host comparison runners, documentation and desktop evidence. It uses the same dependencies. Other Python versions remain unverified.

## Source fingerprints for this package

| File | SHA-256 |
|---|---|
| requirements.lock | 4e956c1f617182ee7b566a531443782156509dd44890371cdeebea26f6719dcf |
| scripts/bootstrap.py | 2195c099e40838fc333ba5c3490fa3c4b37696ebc4654b8170b1479c5f574c03 |
| runtime/vulkan.py | b5752bbd419f3b7fa84fc7dbca217cad211584be53d0a1be1d565b67d3fbe644 |
| research/direct_gpu/console.py | 8a0b43f21fdd195791f74db87d4d0efc30ca6fa8e52e668eba8045508d970515 |
| research/direct_gpu/console.wgsl | b0dee93e1ce6197db9297f6c06d895a909166e764e429572943299ea82b3ffe3 |
| research/direct_gpu/console_bench.py | e8dfba826936a429a72b0abdc874ff85df94332f6a64b3f400ccd6d4bd77c78f |

The table covers core inputs. In the review ZIP, thirteen functions are disabled because they use internal fixtures or require storage and editor modules outside this package. Calling these functions raises NotImplementedError. The builder verifies that the rest of the two modules retains the same Python syntax tree. The archive manifest identifies the distributed bytes. The walkthrough includes five GPU experiments and an optional repeated comparison. The optional [compiled CPU reference](CAPACITY.md) needs a writable extraction and GCC with C++17 support. It runs separately and never replaces a GPU result. Verify the complete snapshot before running the [finite benchmark](BENCHMARKS.md).
