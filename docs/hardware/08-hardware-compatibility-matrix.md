# PLF00WH AB767 hardware compatibility matrix

조사일: 2026-12-20. This matrix is an evidence ledger, not a compatibility claim or installation checklist.

| Area | Current status | Needed evidence | Blocking factor |
|---|---|---|---|
| CPU ABI | `Reported` RK3399; actual ABI `Unknown` | sanitized read-only ABI metadata or lawful source/build record | ADB Shell closed |
| Userspace ABI | `Unknown` | vendor/system ABI metadata, linker namespaces | no system/vendor readback |
| Kernel config | `Unknown` | matching sanitized `.config` or exact source | AB767 source unavailable |
| Treble | `Unknown` | `ro.treble.enabled`, VINTF metadata | no shell/readback |
| VNDK | `Unknown` | VNDK version and vendor namespace evidence | no vendor inspection |
| VINTF | `Unknown` | framework/vendor compatibility manifests and matrix | no partition access |
| A/B layout | `Unknown` | read-only partition metadata | no Loader/fastboot access |
| Dynamic partitions | `Unknown` | `super` metadata or VINTF/partition evidence | no storage access |
| AVB | `Unknown` | vbmeta metadata and boot-chain evidence | no image or bootloader evidence |
| Boot image format | `Unknown` | sanitized boot header/ramdisk metadata | no boot image |
| GPU HAL | `Unknown` | graphics HAL/vendor module and display test evidence | no vendor source/readback |
| Display | `Unknown` | panel/DTS/DSI timing and non-invasive functional evidence | board wiring unknown |
| Touchscreen | `Unknown` | input device/DTS/controller evidence | board controller unknown |
| Audio | `Unknown` | codec/DTS/Audio HAL evidence | no board audio map |
| Wi-Fi | `Unknown` | module, firmware, SDIO/PCIe and HAL evidence | module unknown |
| Bluetooth | `Unknown` | controller transport, firmware and HAL evidence | controller unknown |
| USB | `Confirmed` transport only | controller role, gadget/host and Loader mode evidence | Rockusb absent in normal boot |
| Thermal | `Unknown` | thermal zones, trip points and cooling policy | no readback |
| Power | `Unknown` | PMIC/rails/suspend policy | no board schematic or DTS |
| GSI | `Unknown` | Treble/VNDK/VINTF, ABI, AVB and recovery proof | all critical gates incomplete |

## Interpretation

`Unknown` is not treated as compatible. RK3399 generic capabilities may make a feature technically possible, but they do not prove the PLF00WH board routes, powers, configures or exposes that feature. A future evidence package must be model/profile-specific and must not include payment data, security areas, serials or original logs.
