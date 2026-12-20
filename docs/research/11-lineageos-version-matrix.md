# Phase 2.4.5 — LineageOS version research matrix

조사일: 2026-12-20. This is an offline comparison, not a version selection or installation plan. LineageOS release labels are mapped to Android platform versions; PLF00WH support remains `Unknown` for every row.

| LineageOS baseline | Android / API | Kernel and vendor implication | GSI / source status | PLF00WH AB767 result |
|---|---:|---|---|---|
| 18.1 | Android 11 / API 30 | Closest framework baseline to stock; still needs matching vendor HAL, kernel config, sepolicy and VINTF | Android 11 GSI exists in AOSP compliance targets; LineageOS device builds are device-specific | `Unknown`; research baseline only |
| 19.1 | Android 12L / API 32 | A 4.19 stock kernel may not provide all newer platform features; vendor compatibility must be checked | AOSP GSI target exists; no PLF00WH evidence | `Unknown` |
| 20 | Android 13 / API 33 | Requires working vendor interface and newer framework assumptions; no generic kernel substitution | AOSP GSI target exists; no PLF00WH evidence | `Unknown` |
| 21 | Android 14 / API 34 | Requires compatible vendor image, VINTF, graphics and security policy; 4.19 path is high-risk | AOSP GSI target exists; no PLF00WH evidence | `Unknown` |
| 22.x | Android 15 / API 35 | VNDK is being deprecated in Android 15, but vendor/framework compatibility remains required; no AB767 source | AOSP GSI target exists; official LineageOS branches/device builds are not a PLF00WH build | `Unknown` |
| Later releases | Android 16+ | Must be evaluated against the actual vendor interface and kernel/device strategy | Version availability changes; no target is selected here | `Unknown` |

`Confirmed`: AOSP says Android 11 devices use Android 11 GSI targets for compliance testing and that GSI requires Treble/vendor interface compatibility. [AOSP GSI](https://source.android.com/docs/core/tests/vts/gsi)

`Confirmed`: AOSP states Android 12 features cannot simply be backported to a 4.19 kernel and describes GKI as a 5.10+ architecture. This does not prove that an Android 12+ framework cannot run with a vendor 4.19 kernel; it shows why the vendor/framework evidence is necessary. [AOSP kernel overview](https://source.android.com/docs/core/architecture/kernel)

`Confirmed`: current LineageOS Wiki pages expose device-specific branches and versions, including 18.1 through 22.2 on some maintained devices. This is not evidence of a generic PLF00WH build or support commitment. [LineageOS build guide example](https://blob.lineageos.org/preview/wiki/519000/devices/ocean/build/)

## Comparison criteria

| Criterion | Current evidence |
|---|---|
| CPU ABI | `Reported` RK3399; actual `ro.product.cpu.abi` `Unknown` |
| Userspace ABI | `Unknown` |
| Treble / VNDK / VINTF | `Unknown`; required before GSI consideration |
| A/B / Dynamic partitions | `Unknown` |
| AVB / boot image | `Unknown` |
| SELinux | `Unknown` |
| Graphics HAL | `Unknown` |
| RAM/storage headroom | `Reported` 2 GB/16 GB; version-specific operational fit `Unknown` |
| Maintenance/security | branch/device-specific; no PLF00WH maintainer or build evidence |

LineageOS 18.1 remains the comparison baseline because it matches Android 11, not because it is selected for installation. No final target version is chosen.
