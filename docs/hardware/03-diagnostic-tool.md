# Phase 2.1 diagnostic tool

상태: `Confirmed` — mock/synthetic fixture와 소스 검토를 기준으로 구현됨. 실기기 동작은 `Unknown`.

macOS에서는 `system_profiler SPUSBDataType -json`을 우선 사용한다. JSON 파서는 USB tree depth와 `USB Vendor ID`, `USB Product ID`, 제조사/제품명, `location_id`, serial을 읽고 serial은 보고서에서 마스킹한다. `ioreg -p IOUSB -l -w 0`은 허용된 보조 조회 경로다.

## Commands

```text
python -m plf00wh_diag.cli doctor
python -m plf00wh_diag.cli scan --fixture fixtures/usb/loader.txt
python -m plf00wh_diag.cli identify --fixture fixtures/usb/multi.txt
python -m plf00wh_diag.cli inspect --fixture fixtures/usb/none.txt
python -m plf00wh_diag.cli report --fixture fixtures/usb/loader.txt --out diagnostics
python -m plf00wh_diag.cli scan --save-baseline diagnostics/before.json
python -m plf00wh_diag.cli scan --baseline diagnostics/before.json
```

`--fixture`가 없으면 Linux에서 `/sys/bus/usb/devices`를 읽는다. Windows는 PowerShell 장치 열거 adapter의 연결 지점만 정의했으며, 현재 기본 경로는 안전하게 빈 결과를 유지한다. ADB/Fastboot/rkdeveloptool은 설치 여부와 고정된 읽기 전용 조회 명령을 adapter로 연동할 수 있지만, 이번 CLI 기본 동작은 외부 명령을 자동 실행하지 않는다.

## Allowlist

허용된 실행 파일과 명령은 `plf00wh_diag/runner.py`의 `ALLOWLIST`에 고정한다. `rkdeveloptool db`, `wl`, `rd`, RAM loader 업로드 및 임의의 `adb shell`은 차단한다. `shell=False`, 인자 배열, timeout, 종료 코드 기록을 사용한다.

VID/PID `2207`은 Rockchip 감지 근거일 뿐 PLF00WH 증명이 아니다. 모델 상태와 부팅 모드는 별도 필드이며, 복수 장치를 자동 선택하지 않는다.

