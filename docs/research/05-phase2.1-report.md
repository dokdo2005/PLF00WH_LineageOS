# Phase 2.1 report

## 완료

- 표준 라이브러리 기반 Python CLI와 `doctor`, `scan`, `identify`, `inspect`, `report` 인터페이스
- Linux sysfs와 synthetic USB fixture adapter
- ADB, Fastboot, rkdeveloptool, PowerShell adapter 경계와 read-only allowlist
- 모델 상태(`UNKNOWN`, `ROCKCHIP_DETECTED`, `PLF00WH_CANDIDATE`, `PLF00WH_VERIFIED`)와 연결 모드 분리
- JSON/TXT 동일 Diagnostic ID 보고서
- serial 마스킹, timeout, shell injection 차단, 금지 명령 차단 테스트
- 실기기 연결 없이 mock 테스트 구성

## 검증

`tests/test_diagnostics.py`는 장치 없음, 일반 USB, Loader/MaskROM 후보, ADB/Fastboot 추상 결과, 복수 장치, unknown 장치, 도구 미설치, timeout, 비정상 응답 경계를 다룬다. 실제 USB 장치나 실제 외부 도구는 실행하지 않는다.

## 제한

- `2207` 또는 RK3399만으로 PLF00WH를 확인하지 않는다.
- 실제 Loader와 MaskROM의 구분은 장치 응답을 읽은 뒤에만 가능하며, 이번 단계에서 실행하지 않았다.
- ab326/ab673 프로필은 외부 보고 기반 후보일 뿐, 실기기 검증 전에는 `PLF00WH_UNKNOWN`을 유지한다.
- Windows 실제 장치 열거와 드라이버 접근은 CI/mock으로만 검증해야 하며, 실기기 성공으로 주장하지 않는다.

## Phase 2.2 권장

사용자가 직접 `doctor`, `scan`, `identify`, `report`를 실행하고 JSON/TXT 경로와 마스킹된 USB 결과를 제출한다. 정확한 명령과 예상 출력은 문서와 CLI `--help`를 기준으로 안내한다. 쓰기·loader·모드 전환은 하지 않는다.

