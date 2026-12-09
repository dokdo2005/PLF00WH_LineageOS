# macOS setup

확인일: 2026-12-09. `Confirmed`는 Homebrew formula/cask 또는 upstream 소스에 명시된 내용, `Reported`는 외부 build guide, `Unknown`은 이 프로젝트에서 직접 실행하지 않은 내용이다.

## Host and architecture

```bash
sw_vers -productName -productVersion -buildVersion
uname -m
brew --version
brew --prefix
```

`uname -m`이 `arm64`면 Apple Silicon, `x86_64`면 Intel로 기록한다.

## Homebrew packages

`Confirmed`: Homebrew에는 `libusb`, `autoconf`, `automake`, `pkg-config`가 있고 `android-platform-tools` cask가 `adb`와 `fastboot`를 제공한다. `rkdeveloptool`은 공식 Homebrew formula로 확인하지 않았으므로 source build를 사용한다.

```bash
brew install libusb autoconf automake pkg-config
brew install --cask android-platform-tools
command -v adb fastboot
adb version
fastboot --version
```

설치 명령은 자동 실행하지 않으며 `sudo`도 사용하지 않는다. Apple Silicon `/opt/homebrew`와 Intel `/usr/local` 차이는 `brew --prefix`로 확인한다.

## rkdeveloptool source build

`Reported`: upstream `rkdeveloptool`은 `autoreconf -i`, `./configure`, `make` 흐름과 `libusb-1.0` 요구사항을 문서화한다. macOS에서 실제 빌드 성공은 이 단계에서 검증하지 않았다.

```bash
git clone https://github.com/rockchip-linux/rkdeveloptool.git /tmp/rkdeveloptool-src
cd /tmp/rkdeveloptool-src
brew install libusb autoconf automake pkg-config
autoreconf -i
./configure
make
./rkdeveloptool --version
```

실행 파일을 PATH에 복사하거나 장치에 연결하지 않는다. `db`, `wl`, `rd`는 실행하지 않는다.

## Evidence boundary

- `Confirmed`: macOS USB 조회는 시스템 명령 출력 기반으로 구현됐다.
- `Inferred`: Apple Silicon/Intel에서 Python adapter 자체는 동일하게 동작할 가능성이 높다.
- `Unknown`: 실제 PLF00WH 연결 결과, macOS runner architecture, Loader/MaskROM 인식.

참고: [Homebrew libusb](https://formulae.brew.sh/formula/libusb), [Android Platform-Tools cask](https://formulae.brew.sh/cask/android-platform-tools), [rkdeveloptool](https://github.com/rockchip-linux/rkdeveloptool).

