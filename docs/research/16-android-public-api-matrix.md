# Android 11 Public API Matrix

조사일: 2026-12-20. 대상 API level: 30. 아래는 API 계약 연구이며 PLF00WH AB767 실측 결과가 아니다.

| Evidence key | API / 최소 API | 의미 | 제한 / 분류 |
|---|---|---|---|
| `android.build.model/device/product/hardware/board` | `Build`, API 1 | build identity 문자열 | `Reported`; spoofing/제품 구현을 배제하지 않음 |
| `android.version.release/sdk_int/security_patch` | `Build.VERSION`, 1/4/23 | OS/API/patch | OS 정보일 뿐 vendor compatibility 아님 |
| `android.abi.supported` | `Build.SUPPORTED_ABIS`, 21 | 지원 ABI 목록 | userspace 선언; SoC 확정 아님 |
| `android.abi.supported_32_bit/64_bit` | `Build.SUPPORTED_32_BIT_ABIS`/`64_BIT_ABIS`, 21 | ABI 집합 분리 | 빈 배열도 유효한 결과 |
| `android.process.is64_bit` | `Process.is64Bit()`, 23 | 현재 앱 프로세스 bitness | OS/SoC bitness와 별도 |
| `android.memory.*` | `ActivityManager.MemoryInfo`, `isLowRamDevice()`, 19 | 메모리 요약/low-RAM config | 물리 RAM part/model 아님 |
| `android.storage.filesystem.*` | `StatFs`, 1 | 선택 경로의 filesystem blocks | eMMC/GPT/partition layout 아님 |
| `android.graphics.gl.*` | `GLES20.glGetString`, 4 | exposed GL vendor/renderer/version | 실제 모든 graphics HAL 호환성 아님 |
| `android.display.*` | `DisplayMetrics`, `Display` modes | pixels/density/refresh | panel/controller/touch 구현 아님 |
| `android.feature.*` | `PackageManager.hasSystemFeature`, 5 | framework feature declaration | 실제 peripheral/HAL 동작 증명 아님 |

API 30보다 높은 `android.api.minimum_level` fixture는 `unsupported_api_fields`로 표시하고 호환 가능으로 처리하지 않는다. Android public API로는 Treble/VNDK/VINTF, kernel config, GPT, A/B, dynamic partitions, AVB, boot image, bootloader lock, Loader/MaskROM, stock recovery를 읽는 계약이 없다.

관련 공식 문서 URL은 연구 문서와 source mapping 문서에 고정한다. 조사 결과는 `Confirmed`(API 계약), `Reported`(사용자 Settings), `Inferred`(해석), `Unknown`(AB767 미수집)으로 구분한다.
