# PLF00WH LineageOS

PLF00WH(토스프론트 1세대)에서 순정 커널·하드웨어 구성을 최대한 유지하면서 LineageOS GSI 가능성을 조사하는 프로젝트입니다.

## 범위

- 대상은 `PLF00WH` 1세대로 한정합니다. `PLF02WH` 자료와 이미지는 그대로 적용하지 않습니다.
- 특정 LineageOS 버전이나 설치 성공을 사전에 약속하지 않습니다.
- 순정 펌웨어 복구 가능성을 우선하며, Phase 0/1에서는 실기기 쓰기 작업을 하지 않습니다.
- 현재 저장소에는 펌웨어, eMMC 덤프, 인증 정보, 일련번호, 대용량 생성 이미지가 없습니다.

## 문서 상태 표기

`Confirmed`는 출처 또는 실기기 확인, `Reported`는 외부 사례, `Inferred`는 분석적 추론, `Unknown`은 추가 검증 필요를 뜻합니다.

## 현재 단계

Phase 2.4.5까지의 PLF00WH 실기기 관찰, AB767 복구 준비 및 독립 플랫폼 연구 결과를 반영했습니다. `4.19.193-ab767` 커널과 Firmware number `767` 조합을 `PLF00WH_AB767` 프로파일로 식별하지만, USB VID/PID만으로 확정하지 않으며 설치 호환성 검증으로 간주하지 않습니다. 공식 AB767 firmware/recovery 경로가 확인되지 않아 Phase 2.4.2는 `HOLD`입니다. 제조사 문의는 필수 조건이 아니며, 실기기 쓰기, RAM Loader 업로드, 파티션 삭제, 강제 재부팅, GSI 설치/부팅 실험, Release 생성은 수행하지 않습니다.

자세한 내용은 [ROADMAP.md](ROADMAP.md)와 [docs/research/04-phase1-report.md](docs/research/04-phase1-report.md)를 참조하십시오.

Phase 2.1의 읽기 전용 진단 도구는 `python -m plf00wh_diag.cli doctor` 또는 `scan`으로 실행할 수 있습니다. 실기기 없이 `--fixture`를 사용한 synthetic USB 입력을 지원하며, 보고서는 `report --out diagnostics`로 생성합니다. `diagnostics/`는 Git 추적에서 제외됩니다.

macOS 지원과 최초 연결 절차는 `docs/hardware/05-macos-setup.md`와 `docs/hardware/04-first-device-connection.md`를 참조하십시오. 실제 기기 연결·플래싱·RAM Loader 업로드는 아직 수행하지 않았습니다.

실기기 결과 요약은 [Phase 2.3.4 보고서](docs/research/07-phase2.3.4-real-device-diagnostics.md)에 있습니다. 사실은 `Confirmed`, `Reported`, `Inferred`, `Unknown`으로 구분하며, RK3399·ab326/ab673·ADB 차단 의도·RECOV/MaskROM 방식·부트로더·파티션·GSI 호환성은 확정하지 않습니다.

AB767 프로파일과 공개 자료 조사는 [Phase 2.4.3 보고서](docs/research/07-plf00wh-ab767.md)와 [profiles/PLF00WH_AB767.yaml](profiles/PLF00WH_AB767.yaml)에 있습니다. AB326·AB673·AB799의 다른 기기 절차나 바이너리는 PLF00WH AB767에 혼용하지 않습니다.

AB767 순정 firmware·복구 조사와 readiness 평가는 [Phase 2.4.4 보고서](docs/research/08-ab767-recovery-research.md) 및 [recovery readiness](docs/hardware/07-recovery-readiness.md)에 있습니다. 공식 package, RECOV 기능, Loader 통신, partition 구조, 복구 가능성은 확인되지 않은 항목을 `Unknown`으로 유지합니다.

독립 RK3399 플랫폼·kernel·LineageOS 연구는 [platform research](docs/research/09-rk3399-platform-research.md), [kernel source comparison](docs/research/10-kernel-source-comparison.md), [LineageOS matrix](docs/research/11-lineageos-version-matrix.md), [community comparison](docs/research/12-community-project-comparison.md), [hardware matrix](docs/hardware/08-hardware-compatibility-matrix.md), [porting strategy](docs/research/13-porting-strategy.md)에 정리했습니다. RK3399 일반 기능과 PLF00WH 실제 구현을 구분하며, 최종 설치 버전이나 porting 전략은 확정하지 않습니다.

Phase 2.4.6 오프라인 compatibility analyzer는 [연구 문서](docs/research/14-offline-compatibility-analysis.md)와 [안전/사용 문서](docs/hardware/09-compatibility-analyzer.md)를 참조하십시오. 정제된 JSON/properties/XML/metadata만 분석하며, recovery `HOLD` 때문에 설치 readiness는 `Blocked`로 유지됩니다.

Phase 2.4.7 비침습 증거 수집 연구는 [연구 결과](docs/research/15-non-invasive-evidence-acquisition.md), [Android API matrix](docs/research/16-android-public-api-matrix.md), [Collector 설계](docs/design/01-evidence-collector-apk.md), [schema mapping](docs/design/02-evidence-schema-android-api-mapping.md), [수집 경계](docs/hardware/10-evidence-acquisition-boundaries.md)를 참조하십시오. `android_public_api` synthetic export만 analyzer에 입력하며, APK는 빌드·설치·실행하지 않았습니다. Phase 2.4.8은 offline prototype/emulator-only 범위에서만 GO이고, Phase 2.4.2 recovery `HOLD`는 유지됩니다.

Phase 2.4.8 prototype source는 [android/evidence-collector](android/evidence-collector/)와 [구현 문서](docs/design/02-evidence-collector-implementation.md), [prototype 보고서](docs/research/17-evidence-collector-prototype.md)를 참조하십시오. debug APK는 로컬에서만 생성되며 커밋하지 않습니다. 권한 없는 공개 API와 사용자 승인 SAF export만 사용하고, emulator가 확보되지 않은 실행은 성공으로 기록하지 않습니다.

Phase 2.4.8.1 emulator 검증은 [검증 보고서](docs/research/18-evidence-collector-emulator-validation.md)와 [emulator 안전 경계](docs/hardware/12-evidence-collector-emulator-setup.md)에 기록했습니다. API 30 ARM64 AVD 생성은 가능했지만 emulator가 `offline` 상태에서 QEMU hang으로 종료되어 APK 설치, runtime 수집, SAF export, 실제 JSON round-trip은 `Not run / Unknown`입니다.

Phase 2.4.8.2 대체 runtime 연구는 [emulator recovery 보고서](docs/research/19-emulator-recovery-and-alternative-validation.md)와 [대체 emulator setup](docs/hardware/13-alternative-emulator-setup.md)에 기록했습니다. API 30 ARM64 macOS는 `Blocked`, API 35 ARM64는 image 미설치로 `Not run`, API 30 x86_64 Linux는 manual-dispatch workflow만 준비했습니다. 성공하지 않은 runtime/SAF/JSON round-trip은 성공으로 표시하지 않습니다.

Phase 2.4.8.3 cloud runtime workflow 보강과 실행 결과는 [cloud emulator validation](docs/research/20-cloud-emulator-runtime-validation.md)에 기록합니다. KVM/acceleration, emulator serial, boot timeout, runtime-generated JSON 회수와 Python analyzer round-trip을 검사하며, SAF 검증은 별도 결과로 표시합니다.

Cloud workflow 실행은 run `50638509490`에서 SDK setup 누락으로 중단되었고, 수정 후 run `50638676606`에서 `/dev/kvm` 미사용으로 `Blocked`되었습니다. 실제 emulator runtime/JSON/SAF 성공으로 해석하지 않습니다.

