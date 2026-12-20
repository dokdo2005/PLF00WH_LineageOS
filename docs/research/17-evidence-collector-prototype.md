# Phase 2.4.8 — Evidence Collector Prototype Report

조사일: 2026-12-20. 대상: PLF00WH 연구용 offline prototype. 실제 기기 접근은 하지 않았다.

## 결과

`Confirmed` — Android Native Views prototype, 공개 API collector 분리, schema 1.0 allowlist mapping, privacy rejection, synthetic export enforcement, SAF user-approved JSON export를 구현했다.

`Confirmed` — runtime `Build.*` 값은 수집 시점의 Android 환경 관찰값으로만 기록하며 PLF00WH/AB767 값으로 하드코딩하지 않는다. SoC/kernel architecture, GSI 호환성, HAL 동작을 판정하지 않는다.

`Confirmed` — manifest에 권한이 없고 launcher Activity만 exported다. INTERNET, location, phone, camera, audio, broad storage, package query, install, boot receiver, service, provider를 추가하지 않았다.

`Unknown / Not run` — Android 11 emulator 연결, ARM64 emulator UI 실행, instrumentation test, export 파일의 Python analyzer round-trip. CI는 build/unit/lint/manifest 검사까지이며 emulator를 시작하지 않는다.

## Phase 2.4.9 readiness

| 항목 | 상태 | 근거 |
|---|---|---|
| Prototype build readiness | Confirmed | local debug build 성공 |
| Emulator validation readiness | Inferred | APK와 unit test 준비; emulator 실행은 미수행 |
| Evidence schema compatibility | Confirmed | 기존 allowlist key와 schema 1.0 사용 |
| Privacy validation | Confirmed | Kotlin unit test와 manifest 검사 |
| Manifest permission validation | Confirmed | manifest에 권한 없음 |
| Actual PLF00WH installation permission | Unknown / HOLD | 실제 기기 설치 미승인 |
| Actual PLF00WH execution permission | Unknown / HOLD | 실행 미승인 |
| Actual device export availability | Unknown | device 접근 미수행 |

Phase 2.4.9 실기기 검증은 `HOLD`다. 일반 APK 설치가 제한될 경우 우회하지 않는다. Phase 2.4.2 recovery `HOLD`도 유지한다.
