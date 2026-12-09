# LineageOS/GSI feasibility

## Findings

- Confirmed: Android 공식 문서는 GSI를 Treble AIDL/HIDL vendor interface를 사용하는 Android 9+ 장치의 system image 교체·VTS/CTS-on-GSI 검증 대상으로 설명한다.
- Confirmed: 공식 문서는 GSI가 ext4를 사용하고, CPU architecture/bitness가 맞아야 하며, Android 9부터 VNDK가 필수라고 설명한다.
- Reported: PLF00WH에서 Android 15 GSI + 본인 kernel/vendor/odm을 사용했다는 외부 가이드 기록이 있으나, 이는 이 프로젝트의 실기기 검증이 아니다.
- Unknown: PLF00WH의 실제 Treble 수준, `ro.treble.enabled`, VNDK version, VINTF compatibility, dynamic partition 크기, AVB 정책과 GSI 부팅 가능성.

## Preferred path

우선은 순정 kernel/vendor/odm을 유지하고 system/super 변경 범위를 최소화하는 GSI 기반 실험이다. LineageOS 버전은 사전 확정하지 않고, 실제 vendor interface와 GSI 요구사항을 대조한 뒤 후보를 선정한다. 부팅 성공은 그래픽·터치·Wi-Fi·오디오·USB·재부팅·AVB/로그 검증을 모두 통과해야 주장한다.

## Required evidence

`getprop`, VINTF manifests/matrices, `lpdump`, `avbctl`/vbmeta 메타데이터, kernel config/module 목록, read-back 해시와 복구 시험 결과가 필요하다. 실기기 접근 전에는 이 목록을 사실처럼 채우지 않는다.

