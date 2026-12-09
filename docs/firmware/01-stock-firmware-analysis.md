# Stock firmware analysis

## Evidence status

- `Reported`: 공개 설치 가이드는 PLF00WH Android 경로를 `ab326`, Debian 경로를 `ab673`으로 구분한다.
- `Inferred`: 두 빌드의 정확한 kernel config, DTB, vendor module, SELinux policy, VNDK, AVB 차이는 두 실물 이미지 비교 없이는 도출할 수 없다.
- `Unknown`: 실제 GPT, vbmeta flags, rollback index, 서명 키와 커널 소스 commit.

`ab326`/`ab673`은 모델 식별이나 호환성 보증이 아니라 조사 대상인 순정 펌웨어 프로필 후보로만 취급한다. 이 저장소에는 펌웨어 이미지가 없고, Phase 2.1에서는 읽기·쓰기 모두 수행하지 않았다.

## Boot-chain boundary

`Inferred`: Rockchip ROM, USB Loader/MaskROM, 저장장치의 U-Boot/Trust/vbmeta/boot 계층이 순차적으로 관여할 가능성이 있다. PLF00WH의 서명 검증 순서와 키는 증거가 없으므로 확정하지 않는다.

