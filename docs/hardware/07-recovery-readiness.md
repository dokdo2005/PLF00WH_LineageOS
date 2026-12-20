# PLF00WH AB767 recovery readiness

상태 기준일: 2026-12-20. 이 문서는 준비 상태 평가이며 복구 절차가 아니다. 대상은 PLF00WH AB767만이다.

## Decision

`HOLD` — 공식 AB767 순정 firmware, 공식 recovery 절차, 비파괴 Loader 진입, 실패 시 복귀 경로가 모두 확인되지 않았다. Phase 2.4.2는 보류 상태를 유지한다.

## Current evidence

- `Confirmed`: 정상 Android 부팅 중 USB VID/PID `2207:0006`와 ADB transport가 관찰되었지만 Shell/Sync는 closed였다.
- `Confirmed`: 정상 Android 부팅 상태에서 Rockusb 장치는 감지되지 않았다.
- `Confirmed`: `rkdeveloptool 1.32 ARM64` host build가 성공했다.
- `Inferred`: host tool build만으로 Loader mode, 장치 통신, 저장장치 readback을 판단할 수 없다.
- `Unknown`: RECOV/RST 버튼 기능, 복구 모드와 factory reset의 실제 동작, MaskROM/Loader 진입, GPT와 partition layout, stock image와 restore 가능성.

## Readiness gates

| Gate | Required evidence | Current |
|---|---|---|
| Official input | PLF00WH AB767 image or manufacturer-confirmed recovery package with provenance/SHA-256 | `HOLD` |
| Non-destructive entry | Device-specific manual proving entry does not write/erase | `HOLD` |
| Communication | Read-only Loader enumeration and documented protocol | `HOLD` |
| Backup | Approved read scope, no payment/security data, verified readback/hash | `HOLD` |
| Restore | Matching image, partition map, recovery route, and rollback plan | `HOLD` |
| Failure recovery | Normal-boot return path without bypassing security | `HOLD` |

No gate authorizes a device action. Any future experiment would require explicit approval, a device-specific safety review, and a dry-run/read-only plan first.

## Out of scope

PLF02WH AB799 instructions, binaries, partition addresses, button/pad descriptions, or screenshots are not evidence for PLF00WH AB767. No GSI or LineageOS installation compatibility conclusion follows from this document.

See [Phase 2.4.4 research](../research/08-ab767-recovery-research.md) for the source register and evidence labels.
