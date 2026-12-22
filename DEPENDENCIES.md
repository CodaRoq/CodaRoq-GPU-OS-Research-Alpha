# Dependency inventory

The source package contains a hash-pinned Python requirements file. It includes no installed packages, driver, firmware, operating system image, game data or GCPU code. The loader and NVIDIA driver come from the host. The Python installation step obtains external wheels separately.

| Package | Version | License description in locally inspected package metadata or license file |
|---|---|---|
| wgpu | 0.33.0 | BSD-2-Clause for the Python binding |
| rendercanvas | 3.0.1 | BSD-2-Clause |
| cffi | 2.1.1 | MIT-0 |
| pycparser | 3.12 | BSD-3-Clause |
| numpy | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 |

These entries describe the inspected development installation. Native libraries inside platform wheels, including wgpu-native, have their own terms. Check the actual wheel notices before redistributing binaries. External dependencies retain their own licenses.

## Original source code

The original CodaRoq source code in this Research Alpha 1 distribution, including its shaders, scripts and tests, is free software. You may redistribute and modify it under version 2 only of the GNU General Public License (SPDX identifier `GPL-2.0-only`). The program comes without warranty, including any implied warranty of merchantability or fitness for a particular purpose. See [COPYING](COPYING) for the full terms. This notice applies to the source code in this package and does not relicense external components or grant rights to third-party artwork or trademarks.
