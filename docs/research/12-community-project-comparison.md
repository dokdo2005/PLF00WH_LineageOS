# Phase 2.4.5 — community project comparison

조사일: 2026-12-20. Community material is evidence about what its authors reported or implemented, not authorization to apply it to PLF00WH AB767.

| Project/source | Target and revision | Reported capabilities | Reuse assessment |
|---|---|---|---|
| [TF-Flasher](https://github.com/HITEYY/TF-Flasher) | Toss Front generations; `master` `512f50bf91ae2df93c3dc90417bd9691ddbda1fe` | `Reported`: macOS/Linux GUI, RK3399 generation support, backup/patch/flash flows; README includes multiple generations and experimental paths | `Unknown` for AB767 safety and correctness; no binaries, loader, address, or flash flow reused |
| [toss-front-lineageos-builder](https://github.com/kyseong00/toss-front-lineageos-builder) | PLF02WH 1.5 generation; `main` `4009c7bf4084d028fb5488e1b66e7aaa602a7502` | `Reported`: LineageOS 18.1 + GApps builder using owner-supplied PLF02WH `super.img` | `Not applicable`: explicitly excludes PLF00WH and 2nd generation |
| [multi-device guide](https://gist.github.com/luftaquila/f15c2db7a4a81bde3f6d7ba9b983d71c) | Gist revision `c1340a0646bdda5f14b2aeaa3f4f94a7cdfd4b5f` | `Reported`: PLF00WH AB326/AB673 and PLF02WH AB799 paths, plus kernel/vendor/GPT claims | `Reference only`: unofficial, mixed models; no AB767 procedure accepted |
| [lineageos-on-rockchip RK3326 kernel](https://github.com/lineageos-on-rockchip/android_kernel_rockchip_rk3326/tree/lineage-18.1) | RK3326 LineageOS 18.1; `173d506dedf5fb978905fbd16d943462d14b78ea` | `Reported`: device-tree bindings and Android kernel tree for a different Rockchip SoC | `Not applicable` as an AB767 kernel; conceptual DTS comparison only |
| [Radxa Rock Pi Android 11](https://wiki.radxa.com/Rockpi4/rockpi-android11) | RK3399 Rock Pi 4; manifest `478de60b06431b30f541606abb18e1c7e7d9d982` | `Reported`: Android 11 build/source workflow for another RK3399 board | `Reference only`: different board DTS, PMIC, panel, storage and vendor integration |

## Comparison findings

- `Confirmed`: community projects distinguish models and often require owner-supplied backups or device-specific images.
- `Reported`: AB326/AB673/AB799 projects expose useful research questions about partitioning, DTB, vendor and GSI work.
- `Inferred`: source-level concepts (DTS nodes, defconfig options, binder setup) can guide offline review, but copying a device tree or partition map risks wrong GPIO, power, storage or display configuration.
- `Unknown`: whether any project has verified the PLF00WH AB767 kernel, vendor image, AVB chain, partition layout or peripheral set.

No loader, firmware, partition address, recovery sequence, binary, or community image is copied into this repository. The PLF02WH project is retained only as an explicit non-applicability boundary.
