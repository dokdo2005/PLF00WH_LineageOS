# Phase 2.4.8.3 — Cloud Emulator Runtime Validation

이 문서는 workflow 보강과 실행 결과를 기록한다. 실제 PLF00WH는 연결하지 않으며, cloud x86_64 결과는 ARM64 또는 PLF00WH evidence로 승격하지 않는다.

## Workflow changes

`.github/workflows/android-emulator-validation.yml`은 `workflow_dispatch` 전용, `contents: read`, 25분 timeout을 유지한다. `/dev/kvm`과 `emulator -accel-check`를 먼저 확인하고, launch 전 transport를 비운 뒤 `emulator-5556`만 허용한다. `ANDROID_SERIAL`을 workflow environment에 고정하고 boot timeout, APK 설치, `connectedDebugAndroidTest`, test-only runtime JSON 회수, Python analyzer validate/analyze/matrix/report JSON/text round-trip을 실행한다.

KVM이 없는 runner는 우회하지 않고 `Blocked`로 종료한다. 생성한 emulator PID만 종료하며 원본 JSON/log는 저장하거나 artifact로 업로드하지 않는다.

## Runtime test design

Instrumentation은 실제 Android public API를 호출해 device, ABI, process bitness, memory/storage, graphics (context가 없으면 Unknown), display, framework feature records를 만든다. `EvidenceValidator`와 `PrivacyValidator`를 실제 runtime에서 실행하고, `EvidenceMapper`로 schema 1.0 JSON을 만든 뒤 test-only cache 파일로 남긴다. production APK에는 외부 접근 helper를 추가하지 않았다.

SAF `ACTION_CREATE_DOCUMENT`는 시스템 UI 및 사용자 승인 동작이 필요하므로 workflow 자동 round-trip과 구분한다. SAF를 실행하지 못하면 `Not run`이다.

## Result recording

workflow 실행 결과는 아래 상태를 개별적으로 기록한다.

- API 30 x86_64 boot / ADB online
- APK install / Activity launch
- Runtime collectors / instrumentation
- runtime-generated JSON / Python analyzer round-trip
- SAF export
- privacy and synthetic enforcement

실행하지 않은 항목은 `Unknown / Not run`으로 유지한다. Phase 2.4.2와 Phase 2.4.9는 계속 `HOLD`다.

첫 수동 실행 `50638509490`은 `sdkmanager: command not found`로 SDK setup 단계에서 실패했다. KVM, emulator boot, APK installation, instrumentation, runtime JSON 및 analyzer round-trip 단계에는 도달하지 않았으며, 이를 runtime 실패로 해석하지 않는다. workflow에는 SHA-pinned Android SDK setup action을 추가했다.

두 번째이자 마지막 수동 실행 `50638676606`은 SDK setup 이후 KVM 사전 검사에서 `/dev/kvm is unavailable or not writable on this runner`로 `Blocked`되었다. 정책에 따라 가상화 제한을 우회하지 않았고, emulator boot, APK installation, Activity launch, instrumentation, runtime-generated JSON, Python analyzer round-trip, SAF export는 실행되지 않았다. 따라서 Plan C의 실제 runtime 검증은 `Blocked / Not run`이다.
