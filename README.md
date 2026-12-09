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

Phase 0/1의 조사·문서화만 수행합니다. 다음 단계에서는 기기 식별, 읽기 전용 백업, 파티션/GSI 호환성 검증을 별도 승인 하에 진행합니다.

자세한 내용은 [ROADMAP.md](ROADMAP.md)와 [docs/research/04-phase1-report.md](docs/research/04-phase1-report.md)를 참조하십시오.

Phase 2.1의 읽기 전용 진단 도구는 `python -m plf00wh_diag.cli doctor` 또는 `scan`으로 실행할 수 있습니다. 실기기 없이 `--fixture`를 사용한 synthetic USB 입력을 지원하며, 보고서는 `report --out diagnostics`로 생성합니다. `diagnostics/`는 Git 추적에서 제외됩니다.

macOS 지원과 최초 연결 절차는 `docs/hardware/05-macos-setup.md`와 `docs/hardware/04-first-device-connection.md`를 참조하십시오. 실제 기기 연결·플래싱·RAM Loader 업로드는 아직 수행하지 않았습니다.

