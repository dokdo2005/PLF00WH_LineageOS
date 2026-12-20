# Phase 2.4.7 — Non-invasive Evidence Acquisition Research

조사일: 2026-12-20. 범위: PLF00WH 1세대, `PLF00WH_AB767`. 실제 기기·ADB·APK·에뮬레이터는 이번 단계에서 실행하지 않았다.

## 결론

`Confirmed` — Android Settings와 공개 Android API는 OS 버전, 보안 패치, build 식별자, 공개 ABI 목록, 앱 프로세스 bitness, 메모리 요약, 파일시스템 용량, GL 문자열, display metrics, framework feature 선언을 비파괴적으로 수집할 수 있는 경로다. API의 공식 계약은 [Build.VERSION](https://developer.android.com/reference/android/os/Build.VERSION), [Process](https://developer.android.com/reference/android/os/Process), [ActivityManager](https://developer.android.com/reference/android/app/ActivityManager), [StatFs](https://developer.android.com/reference/android/os/StatFs), [PackageManager](https://developer.android.com/reference/android/content/pm/PackageManager), [GLES20](https://developer.android.com/reference/android/opengl/GLES20), [Display](https://developer.android.com/reference/android/view/Display) 문서에 근거한다.

`Confirmed` — 오프라인 analyzer는 `android_public_api` synthetic export를 allowlist로 검증하고 `android_api_analysis`로 읽는다. 모델/profile 범위, 개인정보 거부, API 30 초과 필드 표시, Unknown 보존을 회귀 테스트한다.

`Unknown` — AB767 실제 기기에서 위 API가 반환할 값, userspace ABI, 실제 GPU/HAL, Treble/VNDK/VINTF, 파티션/AVB/bootloader 상태는 확인되지 않았다. synthetic 값은 프로파일 관찰값으로 승격하지 않는다.

## 경로별 증거

| 경로 | 얻을 수 있는 것 | 얻을 수 없는 것 | 상태 |
|---|---|---|---|
| Settings | Android release, patch, kernel/build 문자열, 표시된 RAM/storage, update 화면의 표시 정보 | Settings가 표시하지 않는 ABI/HAL/GPT/AVB/loader | Reported (사용자 제공 화면), AB767 재수집 Unknown |
| Public API | Build fields, SDK/patch, supported ABIs, process bitness, RAM/filesystem 요약, GL/display, feature declarations | 물리 SoC/메모리/eMMC, 동작하는 HAL, kernel config, partitions, recovery, boot chain | Confirmed API contract; device result Unknown |
| Offline metadata | 이미 정제된 properties/kernel/VINTF/partition/AVB 자료의 비교 | 자료 자체를 생성하거나 device state를 읽음 | Confirmed analyzer boundary |

`android.process.is64_bit`는 앱 프로세스 bitness다. `SUPPORTED_ABIS`는 앱이 사용할 수 있는 ABI 목록이며 SoC architecture와 동일시하지 않는다. `hasSystemFeature()` 결과는 framework 선언이며 주변 장치나 HAL 동작의 증거가 아니다.

## Collector 설계 판정

가상의 `PLF00WH Evidence Collector`는 normal public API만 사용하는 사용자 실행형 Activity로 설계한다. 인터넷, ADB, root, hidden API/reflection, exploit, background service/autostart, 민감 권한은 사용하지 않는다. 화면에는 수집 항목과 상태를 표시하고, 내보내기는 allowlist JSON만 허용한다. serial/MAC/IMEI/SSID/BSSID/account/token/certificate/payment/security 영역/raw log는 수집·내보내기에서 거부한다.

APK 구현·빌드·서명·설치·실행은 이번 단계에서 하지 않았다. 따라서 APK 설치 가능성이나 AB767에서의 실행 성공은 `Unknown`이다.

## Phase 판정

`GO` — Phase 2.4.8을 offline prototype과 emulator-only test 범위로 진행할 수 있다. 근거는 공개 API의 유용성, 민감 권한 없이 구현 가능한 allowlist, analyzer 입력 통합, synthetic regression fixture다. `GO`는 AB767 설치나 실기기 검증 승인이 아니다.

Phase 2.4.2는 `HOLD`를 유지한다. 공개 API로는 공식 recovery path, 비파괴 Loader 진입, rollback, partition/boot-chain 상태를 증명할 수 없다.
