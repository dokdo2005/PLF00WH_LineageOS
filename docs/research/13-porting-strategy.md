# Phase 2.4.5 — porting strategy comparison

조사일: 2026-12-20. No installation strategy is selected. The comparison is limited to offline planning under the Phase 2.4.2 `HOLD`.

| Strategy | Advantages | Disadvantages / prerequisites | Current assessment |
|---|---|---|---|
| A. Stock vendor + GSI | Preserves more vendor/HAL behavior; least kernel rewrite; aligns with AOSP GSI model | Requires unlocked/usable boot path, full Treble, VINTF, ABI, AVB and recovery; vendor bugs remain | Highest research priority conceptually, but `HOLD` until gates are evidenced |
| B. PLF00WH device tree + kernel port | Can model panel, touch, PMIC, storage and peripherals specifically; can avoid copying another board's hardware assumptions | Requires exact AB767 source/config/DTB or lawful equivalent, vendor blobs, boot image format, signing/AVB and extensive hardware tests | Not actionable; AB767 source and safe recovery are `Unknown` |
| C. Public RK3399 BSP Android port | Public RK3399 Android 11/4.19 materials and board examples exist; can provide a build framework | Board DTS, PMIC, display, radio, audio, storage, vendor HAL and security chain differ; high bring-up and maintenance burden | Research reference only; not a PLF00WH port plan |

## Suggested offline priority

1. Preserve the Phase 2.4.2 `HOLD`; do not install or enter a mode.
2. Normalize the source inventory: exact branch/tag/SHA/license, board target and kernel version.
3. Compare public RK3399 DTS/defconfig/binder/display/USB structures without copying them.
4. Define a sanitized evidence schema for ABI, VINTF, VNDK, partition, boot and HAL metadata.
5. Keep LineageOS 18.1 / Android 11 as the baseline comparison only; evaluate newer releases only after vendor-interface evidence exists.
6. Reassess strategy only when model-specific, non-destructive evidence and a rollback path are available.

The absence of a manufacturer requirement does not turn a community image or loader into a verified input. No final version, port strategy, or installation path is approved by this document.
