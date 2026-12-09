# USB and boot modes

## Reported flow

공개 가이드는 PLF00WH 계열에서 Rockchip Loader/MaskROM과 `rkdeveloptool`을 사용하며, 특정 물리 패드·전원·Micro USB 조합으로 MaskROM 진입 후 RAM loader를 다운로드하는 절차를 보고한다. 이는 실기기에서 재현하지 않았으므로 설치 지침이 아니다.

`rkdeveloptool` 자체는 RockUSB 장치에 읽기/쓰기 명령을 제공하는 GPL-2.0 프로젝트다. `db`는 RAM loader 다운로드, `ld`는 장치 상태 확인, `wl`은 섹터 단위 쓰기, `rd`는 재부팅 예시로 문서화되어 있다. Phase 1에서는 어떤 쓰기 명령도 실행하지 않는다.

## Safety boundary

- USB VID/PID, serial, 모드, 장치 노드는 Phase 2에서 읽기 전용으로 확인한다.
- Loader와 MaskROM은 장치 재열거가 가능하므로 bus 번호만으로 대상을 선택하지 않는다.
- 공용 `rkbin` loader는 RK3399·펌웨어 프로필·SHA-256 일치가 확인되기 전에는 실행하지 않는다.
- 하단 서비스 포트의 핀맵, 전원 역할, 버튼/패드 위치는 실기기 또는 신뢰 가능한 보드 사진 없이는 Unknown이다.

