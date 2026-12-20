# Non-invasive Evidence Acquisition Boundaries

`Confirmed` (2026-12-20): this project can analyze sanitized files and synthetic Android public API exports without invoking a device command. It cannot infer a missing device fact from an API declaration.

| Evidence | Public Settings/API | Offline analyzer | Boundary |
|---|---|---|---|
| OS/build/patch | often visible | records it | user-provided or collector output must be sourced |
| ABI/process | API export | separates them | does not prove SoC or vendor ABI |
| RAM/storage | summary/statfs | records it | does not prove physical memory/eMMC/GPT |
| graphics/display/features | declarations/strings | records them | does not prove HAL/peripheral operation |
| Treble/VNDK/VINTF | not normal public API | only supplied metadata | missing remains Unknown |
| AVB/boot/recovery/Loader | unavailable to normal app | no access | remains Unknown/HOLD |

No hidden API, reflection, root, exploit, ADB, shell, raw disk, partition, loader, firmware, GSI, button, or recovery operation is part of this phase.
