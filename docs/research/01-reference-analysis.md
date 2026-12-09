# Reference analysis

확인일: 2026-12-09 (웹 접근 기준). 이 문서는 링크가 열리는지와 공개 내용만 확인한 기록이며, 실기기 검증이 아니다.

| 자료 | 접근·revision | 라이선스/구현 확인 | 판단 |
|---|---|---|---|
| 설치 가이드 gist | 접근 가능, gist revision은 웹 UI에서 확인하지 못함; URL과 확인일로 고정 | PLF00WH `ab326`/`ab673`, RK3399, 백업·파티션 절차를 서술하는 가이드. 코드·바이너리의 포괄 라이선스는 별도 확인 필요 | Reported; PLF00WH 조사에 유용하지만 그대로 실행하지 않음 |
| `kyseong00/toss-front-lineageos-builder` | 접근 가능, `main` (SHA는 API 제한으로 미수집) | 저장소 README의 자체 문서/스크립트는 MIT, 입력 펌웨어·LineageOS·OpenGApps·도구는 별도 조건. PLF02WH 전용 PowerShell builder | Reported; PLF00WH 바이너리/절차 재사용 금지 |
| `HITEYY/TF-Flasher` | 접근 가능, `master` (SHA 미수집) | 1/1.5/2세대 GUI·CLI 구현과 rkdeveloptool 호출을 공개. 저장소 라이선스는 파일별 확인 필요 | 구조·안전 아이디어만 참고; 자동 플래싱은 채택하지 않음 |
| `rockchip-linux/rkdeveloptool` | 접근 가능, `master` (SHA 미수집) | GPL-2.0; `db`, `ld`, `rfi`, `ppt`, `wl`, `rd` 등 RockUSB 도구 구현 | 도구 의존 후보. 실행 전 모델·로더 검증 필요 |
| `rockchip-linux/rkbin` | 접근 가능, `master` (SHA 미수집) | 초기 부트 바이너리 저장소. 바이너리별 Rockchip 조건/재배포 조건을 확인해야 함 | 공용 loader를 무조건 배포·실행하지 않음 |
| Android GSI 공식 문서 | 접근 가능, Google 문서 현재 revision; 확인일 기록 | Treble AIDL/HIDL, ext4, ABI/bitness, VNDK 조건과 GSI 검증 목적 설명 | 후보 검증 기준으로 사용 |

## 라이선스 정책

직접 작성한 문서·테스트는 저장소 라이선스 결정 전까지 저작권을 보유하며, 외부 코드는 복사하지 않고 링크와 원 라이선스를 보존한다. GPL 도구는 소스·고지 의무를 검토하고, rkbin/순정 펌웨어/loader는 출처와 재배포 허가가 확인된 경우에만 별도 취급한다. 원본 펌웨어와 개인 백업은 저장소 밖에 둔다.

