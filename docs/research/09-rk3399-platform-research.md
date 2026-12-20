# Phase 2.4.5 — RK3399 platform research

조사일: 2026-12-20. 대상은 `PLF00WH_AB767`이며, SoC 일반 사양과 PLF00WH 실측·제공 정보를 분리한다. 이 문서는 오프라인 연구이며 실기기 명령·설치·부팅 실험을 포함하지 않는다.

## Evidence rule

- `Confirmed`: Rockchip 문서 또는 이 프로젝트에서 이미 기록된 PLF00WH 관찰.
- `Reported`: 공개 커뮤니티/타 보드 자료가 주장하는 내용.
- `Inferred`: 일반 플랫폼 사실에서 도출한 제한적 판단.
- `Unknown`: PLF00WH AB767에서 확인하지 못한 항목.

## RK3399 capability versus PLF00WH evidence

| Subsystem | RK3399 platform capability | PLF00WH AB767 status | Boundary |
|---|---|---|---|
| CPU / ABI | `Confirmed`: dual Cortex-A72 + quad Cortex-A53, 64-bit ARMv8-class CPU | `Reported`: RK3399; actual `ro.product.cpu.abi` is `Unknown` because ADB Shell is closed | SoC 64-bit capability does not prove userspace ABI or vendor ABI |
| GPU | `Confirmed`: Mali-T860MP4-class GPU and OpenGL ES/OpenCL/AFBC features in Rockchip documentation | `Unknown`: exact GPU driver, gralloc, EGL/GLES implementation and HAL | SoC GPU name does not prove Android graphics compatibility |
| Memory | `Confirmed`: RK3399 supports DDR3/DDR3L/LPDDR3/LPDDR4 families and dual-channel controller | `Reported`: 2 GB; DRAM type/timings/training are `Unknown` | Board wiring and DDR training are board-specific |
| Storage | `Confirmed`: eMMC 5.1 and SD/MMC interfaces are supported | `Reported`: 16 GB storage; actual eMMC model, boot area, partitions and controller mode are `Unknown` | Capacity does not reveal GPT or boot layout |
| Display | `Confirmed`: dual VOP, MIPI-DSI, eDP, HDMI and DP interfaces exist on the SoC | `Unknown`: panel, bridge, lane mapping, timing, backlight and display HAL | A SoC interface is not proof that a board routes it |
| USB | `Confirmed`: RK3399 provides USB OTG/host capability; prior test confirmed a USB data connection at `2207:0006` | `Confirmed`: USB transport observed; Rockusb not observed during normal Android boot | USB enumeration does not identify controller mode or Loader support |
| Audio | `Confirmed`: SoC exposes I2S/PCM and SPDIF paths | `Unknown`: codec, amplifier, routing, mixer paths and Audio HAL | Board codec and wiring are absent from current evidence |
| Wi-Fi / Bluetooth | `Confirmed`: SDIO and common external-module integration are platform possibilities | `Unknown`: module, firmware, bus, antenna and vendor HAL | RK3399 does not include a universal Wi-Fi/BT module |
| Power | `Confirmed`: PMU/clock/reset blocks exist; RK3399 boards commonly use an external PMIC | `Unknown`: PLF00WH PMIC, rails, charger, suspend/resume policy | PMIC and board power tree are not identified |
| Thermal | `Confirmed`: SoC has thermal/voltage/frequency control facilities in platform BSPs | `Unknown`: sensors, trip points, cooling devices and policy on PLF00WH | No thermal readback was performed |
| Android BSP | `Reported`: Rockchip publishes/has published RK3399 Android 11 SDK material and 4.19 BSP references | `Unknown`: exact SUNMI downstream tree, vendor blobs, DTB, defconfig and patches | Public RK3399 BSP is not AB767 source |

The Rockchip design guide/datasheet describes the CPU, GPU, memory, multimedia, display and storage blocks; it is evidence for SoC capability only. [Rockchip RK3399 Design Guide](https://opensource.rock-chips.com/images/d/d1/RK3399_Design_Guide_V1.0_20170420.pdf), [Rockchip RK3399 Datasheet](https://opensource.rock-chips.com/images/d/d7/Rockchip_RK3399_Datasheet_V2.1-20200323.pdf)

## Android kernel implications

`Confirmed`: Android Common Kernel documentation describes ACK as upstream Linux plus Android-specific patches. `common-android-4.19` is a documented branch family, but the AB767 kernel string alone does not identify its source or commit. [AOSP Android Common Kernels](https://source.android.com/docs/core/architecture/kernel/android-common)

`Confirmed`: AOSP documents binder domains and the `CONFIG_ANDROID_BINDER_DEVICES` requirement for `binder,hwbinder,vndbinder`. `Unknown`: AB767's actual `.config`, binder devices, Stable AIDL/HIDL mix, sepolicy and VINTF declarations. [AOSP Binder IPC](https://source.android.com/docs/core/architecture/hidl/binder-ipc)

`Inferred`: the most evidence-preserving research order is to obtain a lawful, sanitized AB767 kernel config/DTB/source offer or read-only metadata before selecting a device tree or porting drivers. No source or binary is imported by this phase.

## Conclusion

RK3399 provides a plausible ARM64 Android platform baseline, but there is no board-level evidence here for PLF00WH display, audio, radio, thermal, power, GPU HAL, partition, or userspace compatibility. The result is a research candidate platform, not an installation target.
