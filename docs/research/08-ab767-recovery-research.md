# Phase 2.4.4 — AB767 stock firmware and recovery research

조사일: 2026-12-20. 기준 커밋은 `origin/main`의 `ed37ed8`이며, 대상은 PLF00WH 1세대 AB767만이다. 실기기 명령, 버튼 조작, 핀 쇼트, Loader 업로드, 쓰기·삭제는 수행하지 않았다.

## Baseline and CI

- `Confirmed`: Phase 2.3.4 commit `2fb49f6715df5b339b08d1afe058c1fbb2a39fa1`과 Phase 2.4.3 commit `ed37ed8ed26417240481de7498f83707aa67ecc3`가 `origin/main`의 조상이며, 현재 `HEAD`는 Phase 2.4.3 commit이다.
- `Confirmed`: 두 커밋의 GitHub Actions matrix가 모두 성공했다. 각 run은 `ubuntu-latest`, `windows-latest`, `macos-latest` job을 포함한다.
- `Reported`: 연구 대상 실기기 정보는 사용자가 제공했다. Model/Product `PLF00WH`/`TOSS_Front`, RK3399, 2 GB/16 GB, Android 11, `4.19.193-ab767`, build 767, USB `2207:0006`, ADB authorized, Shell/Sync closed이다.
- `Confirmed`: 이전 진단에서 정상 Android 부팅 중 Rockusb 장치가 감지되지 않았다. `rkdeveloptool 1.32 ARM64` 빌드 성공은 host binary build 사실일 뿐 장치 통신 성공을 뜻하지 않는다.

## Source register

조사 날짜는 모두 2026-12-20이다. `적용 기종`이 PLF00WH AB767로 명시되지 않은 자료는 이 프로파일의 절차·바이너리 근거로 사용하지 않는다.

| 출처 | 적용 기종/펌웨어 | 신뢰도 | 검증 상태와 사용 범위 |
|---|---|---|---|
| [SUNMI Care](https://www.sunmi.com/en/sunmi-care/) | SUNMI 일반 서비스 | 공식, 높음 | `Confirmed`: 지원·수리·기술지원 채널을 제공한다. PLF00WH AB767 복구 절차는 `Unknown`. |
| [SUNMI Warranty Policy](https://m.sunmi.com/en/term-condition) | SUNMI 표준 제품 일반 정책 | 공식, 높음 | `Confirmed`: 무단 firmware flashing/system tampering은 보증 제외 사유로 기재된다. AB767 recovery image나 버튼 절차는 제공하지 않는다. |
| [SUNMI Help Desk flash-package 안내](https://sunmi-1.atlassian.net/wiki/spaces/DS/pages/857145615/Common%2BProblem%2BV2%2BFlash%2Bpackage) | SUNMI V2 공통 문제 페이지 | SUNMI 도메인, 중간 | `Reported`: 정책상 system flash package를 제공하지 않고 repair center를 안내한다. PLF00WH AB767에 직접 적용되는 공식 package라는 뜻은 아니다. |
| [Rockchip Android 11 SDK guide mirror](https://api.eestar.com/article/share/2022/09/87386202209272143143331.pdf) | RK3399 Android 11 SDK | 제조사 문서의 공개 mirror, 중간 | `Reported`: RK3399/Android 11 SDK 지원을 언급한다. 특정 SUNMI 보드, AB767 kernel, recovery image의 증거가 아니다. |
| [Public PLF00WH/PLF02WH guide](https://gist.github.com/luftaquila/f15c2db7a4a81bde3f6d7ba9b983d71c) | PLF00WH AB326/AB673, PLF02WH AB799 등 | 비공식, 중간 이하 | `Reported`: 펌웨어별 조합을 구분한다. 공식 제조사 매뉴얼이 아니며 AB767 절차를 제공하지 않는다. |
| [PLF02WH builder](https://github.com/kyseong00/toss-front-lineageos-builder) | PLF02WH 1.5세대 | 공개 저장소, 중간 | `Confirmed`: README/BACKUP이 PLF00WH와 2세대에 사용하지 말라고 명시한다. PLF00WH AB767에 절차·바이너리를 이식하지 않는다. |
| [Radxa RK3399 Android 11 guide](https://wiki.radxa.com/Rockpi4/rockpi-android11) | Radxa ROCK Pi 4 | 보드 제조사, 중간 | `Confirmed`: 다른 RK3399 보드의 Android 11 source/build 경로다. TOSS_Front의 loader, GPT, recovery와 동일하다는 근거가 없다. |

검색 결과에서 PLF00WH AB767 공식 순정 firmware, AB767 kernel source/GPL offer, PLF00WH service manual, RECOV 기능 설명, 공식 recovery image는 확인하지 못했다. 이 부재는 “존재하지 않음”의 증명이 아니라 현재 공개적으로 확인하지 못했다는 `Unknown`이다.

## Firmware comparison

| 프로파일 | 기종 | 확인된 차이/근거 | AB767에 적용 가능 여부 |
|---|---|---|---|
| AB326 | PLF00WH | `Reported`: 공개 비공식 가이드가 PLF00WH AB326을 Android 15 조합으로 기재 | `Unknown`; AB767 image/loader/GPT와 혼용 금지 |
| AB673 | PLF00WH | `Reported`: 같은 가이드가 PLF00WH AB673을 별도 조합으로 기재 | `Unknown`; AB767 복구 근거가 아님 |
| AB767 | PLF00WH | `Confirmed` owner-provided observation + `Inferred` kernel/firmware-number rule | 이 프로파일에만 적용 |
| AB799 | PLF02WH | `Reported`: 공개 builder는 PLF02WH 전용이며 PLF00WH 비적용을 명시 | PLF00WH AB767에 적용 금지 |

커널 source 확보 가능성은 `Unknown`이다. 공개 RK3399 Android 11 source는 존재하지만, `4.19.193-ab767`의 SUNMI downstream tree, defconfig, DTS, vendor patches와 일치한다고 확인되지 않았다. GPL 의무가 특정 배포물의 실제 공개 여부를 자동으로 보장한다고 추정하지 않는다.

## Recovery readiness

| 항목 | 상태 | 근거 |
|---|---|---|
| 공식 순정 firmware 확보 | `Unknown` | 공개 AB767 package와 SHA-256을 확인하지 못함 |
| 공식 recovery 절차 확보 | `Unknown` | PLF00WH AB767 service manual/공식 절차 미확인 |
| 비파괴적 Loader 진입 가능성 | `Unknown` | 정상 Android에서 Rockusb 미감지; 진입 시도는 하지 않음 |
| Loader 통신 가능성 | `Unknown` | `rkdeveloptool` host build 성공만 확인; 장치 통신 미확인 |
| 저장장치 읽기 가능성 | `Unknown` | Loader/권한/서비스가 확인되지 않음 |
| 파티션 구조 확인 가능성 | `Unknown` | GPT/partition readback 미수행 |
| 허용된 시스템 영역 백업 가능성 | `Unknown` | 공식 범위와 접근 경로 미확인 |
| 백업 무결성 검증 가능성 | `Inferred` | 도구 설계상 SHA-256 검증은 가능하지만 실제 백업 artifact가 없음 |
| 순정 시스템 복구 가능성 | `Unknown` | 검증된 AB767 image와 복구 경로가 없음 |
| 초기화·벽돌 위험 | `Inferred` | 복구 경로가 검증되지 않은 상태에서 write/erase는 되돌릴 수 없는 위험이 있음 |

RECOV 버튼의 문서화된 기능은 `Unknown`이다. 복구 모드 진입과 공장초기화가 다르다는 일반적 개념을 이 기기의 버튼 동작에 적용할 근거도 없다. 따라서 버튼 조작이나 핀 쇼트로 진입을 시험하지 않는다.

## Phase 2.4.2 decision: HOLD

`HOLD`를 유지한다. 다음 네 조건 중 어느 것도 AB767에 대해 충족되지 않았다.

1. AB767에 적용 가능한 공식 recovery procedure가 확인되지 않았다.
2. recovery-mode 진입이 데이터를 삭제하지 않는다는 기기별 근거가 없다.
3. 실패 후 정상 부팅으로 돌아오는 검증된 경로가 없다.
4. 보안 제한을 우회하지 않고 진행할 수 있다는 공식 근거가 없다.

이 연구 완료는 실기기 복구 검증 완료가 아니다. 다음 단계에서 조사할 수 있는 것은 제조사에 모델/firmware 번호를 제시한 공식 지원 문의와 공개 문서 확인뿐이며, 실기기 조작·쓰기·삭제 승인을 의미하지 않는다.

## Safety boundary

RECOV/RST 조작, 핀 쇼트, RAM Loader, firmware write/delete, 강제 재부팅, bootloader unlock, security bypass, 결제 데이터·보안 영역 접근을 하지 않았다. 원본 firmware, binary, 사진, serial, MAC, 인증정보, 원본 로그와 release artifact를 저장소에 추가하지 않았다.
