# Phase 2.4.8 — Evidence Collector Prototype Implementation

조사일: 2026-12-20. `android/evidence-collector/`에 있는 prototype은 실제 PLF00WH에 설치하거나 실행하지 않았다.

## 구성

- Application ID: `io.github.dokdo2005.plf00wh.evidencecollector` (`.debug` suffix on debug APK)
- Version: `0.1.0` / code `1`
- Kotlin, Android Native Views
- Minimum SDK: 30
- Compile/Target SDK: 35. Collector가 사용하는 API는 API 30 호환 범위다.
- AGP `9.1.1`, Gradle `9.3.1`, JDK `17`, AGP built-in Kotlin compiler
- Runtime dependency는 추가하지 않으며 JUnit `4.13.2`, JVM JSON unit-test dependency `org.json:json:20240303`를 사용한다.

## 구현된 역할

`DeviceInfoCollector`, `AbiCollector`, `MemoryStorageCollector`, `GraphicsCollector`, `DisplayCollector`, `FrameworkFeatureCollector`가 API 수집을 분리한다. `EvidenceMapper`, `EvidenceValidator`, `PrivacyValidator`, `JsonExporter`는 schema 1.0 mapping, allowlist, privacy rejection, UTF-8 JSON을 담당한다.

수집은 `Collect Evidence` 버튼으로만 실행된다. UI는 Prototype/Synthetic 표시, preview, validation, `ACTION_CREATE_DOCUMENT` 기반 사용자 승인 export를 제공한다. background service, receiver, telemetry, network, automatic upload, compatibility verdict는 없다.

Graphics는 current GL context가 없으면 `Unknown`을 반환한다. context 경로도 benchmark/stress 없이 공개 GL 문자열만 읽는다. display metrics는 현재 window 크기와 supported modes를 별도 key로 기록한다.

## Schema/privacy

모든 export는 `synthetic: true`, `export_kind: android_public_api`로 강제한다. runtime model 문자열은 연구 대상 `PLF00WH`로 덮어쓰지 않으며 profile도 `unknown`으로 유지한다. serial, Android ID, MAC/IP, account, token, certificate, payment/security 영역, raw logs와 비allowlist key는 거부한다.

## 검증

로컬 검증 결과:

- `testDebugUnitTest`: 3 tests passed
- `lintDebug`: passed
- `assembleDebug`: passed
- APK size: 2,481,738 bytes
- SHA-256: `b59da5311dec27615aaafdbd71774aaeddc910c7c8a08a5c67c04d9697dd72f6`
- Manifest permissions: none

이 SHA는 로컬 debug build 산출물의 기록이며 APK는 Git에 포함하지 않는다. byte-identical reproducibility는 검증하지 않았다.

Emulator는 이번 실행에서 확보·연결하지 않았으므로 instrumentation test, emulator UI 실행, emulator export 검증은 `Unknown / Not run`이다. 실제 PLF00WH 설치·실행은 별도 승인 전까지 `Unknown / HOLD`다.
