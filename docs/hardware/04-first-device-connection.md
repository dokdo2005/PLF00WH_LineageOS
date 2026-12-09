# First device connection (Phase 2.2 plan)

상태: `Unknown` — 실기기 연결은 아직 수행하지 않았다.

최초 연결은 하단 서비스 포트와 데이터 전송이 가능한 USB 케이블을 확인한 뒤, OS 드라이버/권한을 준비하고 진단 도구의 읽기 전용 USB 탐색만 실행한다. 충전 전용 케이블, 허브, 불명확한 드라이버는 피하고 장치 목록을 먼저 저장한다.

실행 전 확인:

- PLF00WH 모델 식별 근거와 대상 장치 serial을 사용자가 확인한다.
- `doctor`와 `scan`은 mock 결과로 먼저 실행한다.
- Loader/MaskROM 진입을 위해 핀셋 쇼트, 초기화 버튼, 강제 전원 조작을 하지 않는다.
- RAM Loader 업로드, 쓰기, 재부팅, 공장초기화 명령을 실행하지 않는다.

실제 연결 후에는 VID/PID·인터페이스·문자열을 마스킹하여 보고하고, Rockchip 감지 결과를 모델 검증으로 과장하지 않는다. 핀맵과 포트 역할은 사진 또는 신뢰할 수 있는 출처로 확인되기 전까지 `Unknown`으로 둔다.

macOS 최초 탐색 명령:

```bash
sw_vers -productName -productVersion -buildVersion
uname -m
system_profiler SPUSBDataType -json > /tmp/plf00wh-usb-before.json
# 케이블 연결 또는 분리 후 다시 실행
system_profiler SPUSBDataType -json > /tmp/plf00wh-usb-after.json
python -m plf00wh_diag.cli scan --save-baseline diagnostics/before.json
python -m plf00wh_diag.cli scan --baseline diagnostics/before.json
```

`ioreg -p IOUSB -l -w 0`은 필요할 때만 보조 증거로 수집한다. `sudo`, 핀셋 쇼트, 초기화 버튼, MaskROM 강제 진입은 최초 절차에 포함하지 않는다.

