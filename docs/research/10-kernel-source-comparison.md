# Phase 2.4.5 — kernel source comparison

조사일: 2026-12-20. SHA는 공개 API에서 확인한 branch tip 또는 tag commit이다. 저장소를 clone하거나 소스를 실행·빌드하지 않았다.

| Source | Branch/tag | Commit SHA | License / kernel | Board or scope | AB767 match |
|---|---|---|---|---|---|
| [Linux](https://github.com/torvalds/linux/tree/v4.19) | `v4.19` | `84df9525b0c27f3ebc2ebb1864fa62a97fdedb7d` | GPL-2.0; upstream 4.19 | upstream Linux | `Unknown`; no SUNMI DT/vendor patches |
| [rockchip-linux/kernel](https://github.com/rockchip-linux/kernel/tree/develop-4.19-rt87) | `develop-4.19-rt87` | `9b4ca23f63bc3be618410fa5b3b6193d1265d522` | GPL-family repository; Rockchip platform tree | Rockchip Linux 4.19 branch | `Unknown`; not identified as AB767 Android tree |
| [FriendlyARM kernel-rockchip](https://github.com/friendlyarm/kernel-rockchip/tree/nanopi4-v4.19.y) | `nanopi4-v4.19.y` | `758118c9a424038bfb5fef63bcac0d2dd9c67a84` | GPL-2.0; 4.19 | NanoPi 4 / RK3399 board family | `Unknown`; board DTS and vendor integration differ |
| [AOSP kernel/common](https://android.googlesource.com/kernel/common/) | `common-android-4.19` | branch documented; exact tip SHA not captured in this offline record | GPL-2.0; ACK 4.19 family | Android common patches | `Unknown`; ACK is not SUNMI downstream source |
| [Radxa manifests](https://github.com/radxa/manifests/tree/Android11_Radxa_rk11) | `Android11_Radxa_rk11` | `478de60b06431b30f541606abb18e1c7e7d9d982` | Apache-2.0-style project metadata; Android 11 manifest | Radxa Rock Pi 4 / RK3399 Android 11 | `Unknown`; manifest is not PLF00WH |
| [lineageos-on-rockchip kernel](https://github.com/lineageos-on-rockchip/android_kernel_rockchip_rk3326/tree/lineage-18.1) | `lineage-18.1` | `173d506dedf5fb978905fbd16d943462d14b78ea` | GPL-2.0; Android kernel tree | RK3326, not RK3399 | `Not applicable`; different SoC |

## Comparison findings

`Confirmed`: the public candidates demonstrate that RK3399 Android/Linux 4.19, ARM64 DTS, defconfig, display, USB and Android binder work are available in related ecosystems. `Unknown`: whether any candidate contains the exact `4.19.193-ab767` base, SUNMI board DTS, panel/touch definitions, PMIC setup, radio module, vendor ABI, or signed boot integration.

`Unknown`: no public source tree was found that can be identified as the PLF00WH AB767 kernel source. The kernel release string is evidence of a downstream build label, not a Git commit or source provenance.

## Reuse policy

Public source may be used as a conceptual reference after license review. No DTS, defconfig, loader, firmware, partition address, binary, or recovery procedure from another board/model is treated as AB767 input. GPL availability also does not establish that a specific vendor-modified source package was published.
