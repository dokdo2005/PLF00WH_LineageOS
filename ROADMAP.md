# Roadmap

## Phase 0 — 저장소 초기화 (완료)

기본 문서 구조, 안전 정책, Python 테스트 환경, GitHub Actions, 이슈 템플릿과 외부 의존성 정책을 마련한다.

## Phase 1 — 기존 자료 분석 (완료)

PLF00WH/PLF02WH 구분, 커널 빌드 보고, USB·부트 모드, 백업/복구, 파티션·Treble·AVB·GSI 조건과 위험을 문서화한다.

## Phase 2.1 — mock 기반 읽기 전용 진단 도구 (완료)

ADB/Fastboot/rkdeveloptool/OS USB adapter의 allowlist 구조, synthetic fixture, JSON/TXT 보고서와 안전성 테스트를 추가했다. 실기기에는 접근하지 않았다.

## Phase 2.2.1 — macOS mock 지원 (완료)

macOS `system_profiler` JSON adapter, baseline/diff, Homebrew/source-build 문서, macOS fixture와 CI matrix를 추가했다. 실기기에는 접근하지 않았다.

## Phase 2.3.4 — 실기기 진단 결과 반영 (완료)

PLF00WH의 macOS 실기기 관찰 결과를 반영했다. `system_profiler` 빈 결과에 대한 ioreg fallback, VID/PID 정규화, ADB transport/authentication/Shell/Sync 상태 분리, ProductVersion/BuildVersion 분리, serial masking과 명령 이력 기록을 추가했다. 원본 로그·펌웨어·개인정보는 저장하지 않는다.

## Phase 2.4.1 — Rockchip Host Tool Preparation (계획)

PLF00WH 전용 host tool과 공식 배포물의 provenance/SHA-256/dry-run 검증을 연구한다. RAM Loader 업로드와 쓰기 동작은 승인 전 구현·실행하지 않는다.

## Phase 2.4.2 — 공식 Loader/Recovery 진입 방법 연구 (HOLD)

제조사·공식 문서 기반의 안전한 진입 방법만 조사한다. AB767 공식 recovery path, 비파괴 진입 근거, 실패 시 복귀 경로가 확인되지 않아 보류한다. RECOV/MaskROM 방식, 부트로더 상태와 파티션 구조는 근거가 없으면 Unknown으로 유지한다.

## Phase 2.4.3 — PLF00WH AB767 Firmware Identification (완료)

실기기 제공 정보로 `PLF00WH_AB767` 프로파일과 synthetic regression test를 추가했다. `4.19.193-ab767`와 Firmware number `767` 조합만 프로파일 근거로 사용하며, USB VID/PID는 transport evidence로만 취급한다. GSI 호환성, userspace ABI, Treble/VNDK/VINTF, 파티션, AVB, 부트로더, Loader/MaskROM과 복구 절차는 Unknown이다. 공개 조사 결과와 출처는 Phase 2.4.3 보고서에 기록했다.

## Phase 2.4.4 — AB767 Stock Firmware and Recovery Research (완료, 2.4.2 HOLD 유지)

공식 AB767 firmware, service manual, RECOV 기능, recovery image, AB767 kernel source를 공개 자료에서 확인하지 못했다. PLF02WH AB799 자료는 PLF00WH 비적용으로 제외했다. 정상 Android에서 Rockusb 미감지와 host `rkdeveloptool` build 성공을 분리해 기록하고, 복구 readiness 전 항목을 Unknown/HOLD 중심으로 평가했다. 실기기 복구 검증은 수행하지 않았다.

## Phase 2.4.5 — Independent Platform Research (완료, 2.4.2 HOLD 유지)

RK3399 일반 플랫폼 기능, 공개 Linux/Rockchip/Android/LineageOS kernel 후보, 커뮤니티 프로젝트, LineageOS 18.1~22.x 비교, PLF00WH AB767 하드웨어 compatibility matrix와 A/B/C porting strategy를 문서화했다. 제조사 문의를 필수 조건으로 추가하지 않았다. RK3399 일반 사양이나 타 보드 소스를 AB767 구현·kernel source·호환성 증거로 승격하지 않았으며, 설치 버전과 porting 전략은 확정하지 않았다.

## Phase 2.4.6 — Offline Compatibility Analyzer Development (진행/구현 완료, 2.4.2 HOLD 유지)

정제된 evidence JSON, Android properties, VINTF XML, partition/AVB/boot metadata와 kernel config를 외부 명령 없이 분석하는 compatibility CLI와 schema를 추가했다. 입력 제한·XML 안전성·privacy masking·PLF00WH/AB767 범위 검증·ABI/Treble/VNDK/VINTF/partition/AVB 분석·GSI 후보 matrix·recovery HOLD enforcement를 synthetic fixture로 검증한다. 실제 AB767 evidence는 변경하지 않으며, Unknown을 Compatible로 승격하지 않는다.

## Phase 2.4.8 — Evidence Collector APK Prototype (구현 완료, emulator/실기기 검증 HOLD)

Kotlin/Native Views prototype을 `android/evidence-collector/`에 추가했다. 공개 API collector, schema 1.0 mapper/validator, privacy allowlist, preview와 SAF user-approved JSON export를 포함하며 모든 export는 synthetic으로 강제한다. API 30 호환 범위에서 compile/target SDK 35, min SDK 30을 사용한다. 로컬 debug build, unit test, lint는 통과했지만 emulator instrumentation과 UI/export round-trip은 실행하지 않았다. 실제 PLF00WH 설치·실행은 승인하지 않으며 Phase 2.4.9 실기기 검증은 `HOLD`다.

## Phase 2.4.8.1 — Evidence Collector Emulator Validation (부분 완료, runtime HOLD)

macOS arm64 host에서 공식 Android 11/API 30 `google_apis/arm64-v8a` image와 `PLF00WH_API30_ARM64` AVD를 생성했다. Hypervisor.framework와 SDK image는 확인했지만, emulator가 `emulator-5554 offline`에서 online으로 전환되지 않고 QEMU thread hang으로 종료됐다. 따라서 APK 설치, Activity/runtime collector, SAF export와 APK-generated JSON의 Python round-trip은 `Not run / Unknown`으로 유지한다. 실제 PLF00WH 접근은 하지 않았고 Phase 2.4.2 및 2.4.9 `HOLD`를 유지한다.

## Phase 2.4.8.2 — Emulator Recovery & Alternative Runtime Validation (부분 완료, runtime HOLD)

Phase 2.4.8.1의 사용자 경로 문서를 `$HOME` 형태로 정정했다. Plan A API 30 ARM64 macOS는 기존 두 번의 QEMU hang으로 `Blocked`다. Plan B API 35 ARM64 image는 로컬에 없어 다운로드하지 않았으므로 `Not run`이다. Plan C API 30 x86_64 Linux는 수동 실행 전용 emulator workflow와 launcher instrumentation test를 준비했지만 아직 dispatch하지 않았다. API 35 또는 x86_64 성공은 API 30 ARM64 또는 PLF00WH 검증으로 승격하지 않는다. Phase 2.4.2와 2.4.9는 `HOLD`다.

## Phase 2.4.8.3 — Cloud Emulator Runtime Validation (workflow 보강 및 수동 실행)

API 30 x86_64 Linux workflow에 KVM/acceleration 사전 검사, launch 전 transport 검사, 고정 emulator serial, boot timeout, 명시적 APK 설치, 실제 runtime-generated JSON 회수와 Python analyzer round-trip을 추가했다. `workflow_dispatch`와 최소 권한을 유지하며 KVM 불가 시 우회하지 않고 Blocked로 기록한다. cloud x86_64 성공은 API 30 ARM64 또는 PLF00WH 검증으로 승격하지 않으며, SAF는 별도 결과로 기록한다.

수동 실행은 run `50638509490`의 SDK setup 누락 후 수정되었고, 최종 run `50638676606`은 `/dev/kvm` unavailable/not writable로 `Blocked`되었다. cloud emulator boot와 runtime-generated JSON은 실행되지 않았다.

## Phase 2.4.7 — Non-invasive Evidence Acquisition Research (완료, 2.4.2 HOLD 유지)

Android Settings, Android 11 public API contract와 offline metadata의 증거 범위를 비교하고, `PLF00WH Evidence Collector`를 구현하지 않는 설계로 문서화했다. `android_public_api` allowlist schema와 ABI/process bitness, memory/storage, GL/display, feature declaration synthetic fixtures를 offline analyzer에 통합했다. 개인정보·비allowlist key는 거부하며, synthetic 결과는 AB767 profile evidence로 승격하지 않는다. Phase 2.4.8은 offline prototype 및 emulator-only test에 한해 GO로 평가하고, AB767 설치/실행은 승인하지 않는다.

## Phase 2.2 — 읽기 전용 실기기 진단 (superseded)

사용자 승인 후에만 모델 문자열, USB VID/PID/serial, Loader/MaskROM 식별, GPT·파티션 표, 부트 이미지 메타데이터를 읽고 해시를 기록한다. 첫 단계에서는 쓰기 명령을 차단한다.

## Phase 3 — GSI 호환성 실험 설계 (예정)

실제 백업의 복구 가능성을 검증한 뒤, 호환성 매트릭스와 dry-run 결과를 바탕으로 후보 GSI를 비교한다. 버전은 실측 조건에 따라 결정한다.

## Phase 4 — 도구·설치 절차 (예정)

모델/프로필/SHA 검증, 명시적 승인, read-back, 로그와 복구 경로를 포함한 도구를 구현한다. 릴리스 이미지는 별도 검토 없이는 만들지 않는다.

