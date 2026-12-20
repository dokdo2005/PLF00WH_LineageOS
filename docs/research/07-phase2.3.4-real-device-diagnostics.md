# Phase 2.3.4 — PLF00WH real-device diagnostics

확인일: 2026-12-20. 대상은 PLF00WH만이며, 이 문서는 원본 로그·serial·인증 정보 없이 작성한 요약이다.

## Findings

- `Confirmed`: Apple Silicon `arm64` host에서 macOS ProductVersion은 `27.2.1`, BuildVersion은 `26B131`으로 별도 확인되었다.
- `Confirmed`: 내부 Micro USB 데이터 연결은 성공했으며, 무전원 상태에서는 USB 장치가 감지되지 않았다.
- `Confirmed`: USB 장치는 VID `0x2207`, PID `0x0006`, vendor `SUNMI`, product `TOSS_Front`, link speed `480 Mbps`로 확인되었다.
- `Confirmed`: `system_profiler SPUSBDataType -json`은 빈 배열이었고 `ioreg IOUSBHostDevice`에서는 장치가 확인되었다. 도구는 빈 `system_profiler` 결과에 ioreg fallback을 사용한다.
- `Confirmed`: ADB는 초기 `unauthorized`에서 이후 `device`로 바뀌었고 product/model/device는 `TOSS_Front`로 보고되었다.
- `Confirmed`: ADB 기능 조회는 성공했으나 Shell 서비스는 `error: closed`, Sync 서비스는 `connect failed: closed`였다. Legacy Shell, Shell v2, Raw Shell, PTY Shell과 `adb pull` 기반 조회도 실패했다.
- `Confirmed`: ADB 30.0.1 x86_64와 36.0.0 arm64에서 동일한 Shell/Sync 오류가 재현되었다.
- `Confirmed`: 정상 Android 부팅 상태에서는 Fastboot 장치가 감지되지 않았다.
- `Reported`: 위 항목은 사용자가 제공한 실기기 테스트 결과이다. 이 저장소에는 원본 로그를 보관하지 않는다.
- `Inferred`: USB transport/model identification과 ADB transport/authentication/service availability는 서로 독립 상태로 보고해야 한다.

## Explicitly unknown

다음은 이 단계에서 확정하지 않는다: RK3399 탑재 여부, ab326/ab673 firmware profile, 제조사의 의도적 ADB 차단 여부, RECOV 버튼의 정확한 진입 방식, MaskROM 진입 절차, 부트로더 잠금 상태, 파티션 구조, GSI 호환성.

## Safety and scope

이번 변경과 fixture 테스트는 실기기 명령어를 실행하지 않는다. firmware write, RAM Loader upload, partition deletion, forced reboot, recovery/mode transition, 결제 데이터·보안 영역 접근은 수행하지 않았다. 금지된 write 명령은 기존 read-only allowlist가 차단한다.

## Tooling changes

`ioreg` parser는 `IOUSBHostDevice` 블록을 읽고 decimal/hex VID/PID를 canonical lowercase hex로 정규화한다. 보고서는 macOS ProductVersion/BuildVersion을 분리하고, 실행된 고정 명령의 argv·return code·timeout을 기록한다(출력과 serial은 기록하지 않음). ADB 관찰 모델은 transport, authentication, feature list, Shell, Sync 접근성을 별도 필드로 둔다.

## Next steps

- Phase 2.4.1 — Rockchip Host Tool Preparation
- Phase 2.4.2 — 공식 Loader/Recovery 진입 방법 연구

두 단계 모두 공식 자료와 dry-run/읽기 전용 검증을 우선하며, 실기기 쓰기 승인은 별도로 필요하다.
