# Phase 2.2.1 macOS report

확인일: 2026-12-09.

## Findings

- `Confirmed`: `system_profiler SPUSBDataType -json` 우선 parser가 USB tree, VID/PID, 문자열, location, serial을 보고서 모델로 변환한다.
- `Confirmed`: `ioreg`, `sw_vers`, `uname`은 고정 인자 allowlist에 포함되며 임의 인자는 거부된다.
- `Confirmed`: baseline/diff는 VID/PID·제품·제조사·location을 비교하고 serial은 비교 키에서 제외한다.
- `Reported`: Homebrew `libusb`, build dependencies, Android Platform-Tools cask와 upstream rkdeveloptool macOS build recipe가 공개되어 있다.
- `Inferred`: Homebrew prefix 차이를 숨기므로 Apple Silicon과 Intel 모두 `brew`가 제공하는 PATH를 사용해야 한다.
- `Unknown`: 실제 PLF00WH 연결 결과, macOS runner의 Apple Silicon/Intel 여부, Loader와 MaskROM의 실기기 구분.

## Safety

읽기 전용 고정 조합만 허용한다. RAM Loader 업로드, eMMC/GPT 쓰기, 재부팅, 모드 전환, 초기화와 플래싱은 구현·실행하지 않았다.

## CI architecture

`macos-latest` runner에서 `uname -m`을 기록한다. 로그에서 확인하지 못한 architecture는 지원 완료로 표시하지 않는다.

