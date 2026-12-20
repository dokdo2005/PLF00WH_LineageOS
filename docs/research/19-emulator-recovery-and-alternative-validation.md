# Phase 2.4.8.2 — Emulator Recovery and Alternative Runtime Validation

조사일: 2026-12-20. 실제 PLF00WH는 연결하지 않았다. 모든 emulator 경로는 PLF00WH 하드웨어 증거가 아니라 runtime test 환경이다.

## Privacy correction

이전 Phase 2.4.8.1 보고서에 있던 사용자별 SDK 절대 경로를 `$HOME/Library/Android/sdk`로 정정했다. 기존 Git history는 rewrite하지 않았고 force push도 하지 않았다. 사용자 경로, ADB serial, 원본 emulator log와 export JSON은 새 커밋에 포함하지 않는다.

## Plan matrix

| Plan | Environment | Result | Runtime/export status |
|---|---|---|---|
| A | macOS arm64, Android 11/API 30, `google_apis/arm64-v8a`, `PLF00WH_API30_ARM64` | Blocked | Two prior launches stayed `emulator-5554 offline` and ended in QEMU thread hang; APK was never installed |
| B | macOS arm64, Android 15/API 35, `arm64-v8a` | Not run / Blocked | API 35 ARM64 system image is not installed locally; no SDK download or license change was made |
| C | GitHub-hosted Ubuntu, Android 11/API 30, `google_apis/x86_64` | Prepared, not run in this phase | Manual workflow only; no workflow_dispatch execution yet |

Plan A failure is not classified as an APK defect because it occurred before installation. Its exact cause remains `Unknown`; official emulator release/host compatibility information does not establish a device-specific cause. The two earlier attempts used different software graphics modes and both hit the same offline/QEMU-hang boundary. No further local retry was made.

## Plan C workflow

`.github/workflows/android-emulator-validation.yml` is `workflow_dispatch` only, has `contents: read`, a 25-minute timeout, uses an official API 30 x86_64 image, creates an isolated AVD, builds unit/lint/debug APK, waits for the sole emulator transport, runs `connectedDebugAndroidTest`, and stops only the created emulator. It has not been claimed as successful because it has not been dispatched.

The instrumentation test only verifies launcher Activity startup in the target package. It does not query another app, export system data, or grant permissions. SAF export remains a manual/UI validation item until a runtime environment is available.

## Readiness

`Confirmed`: build/unit/lint/manifest CI, API 30 ARM64 image availability, AVD creation, privacy documentation correction, and Plan C workflow source.

`Unknown / Not run`: API 30 ARM64 runtime, API 35 ARM64 runtime, API 30 x86_64 CI runtime, collector runtime values, GL context result, SAF export, and APK-generated JSON analyzer round-trip.

Phase 2.4.2 and Phase 2.4.9 remain `HOLD`. Alternative runtime success would not prove Android 11 ARM64 success and would not authorize PLF00WH installation.
