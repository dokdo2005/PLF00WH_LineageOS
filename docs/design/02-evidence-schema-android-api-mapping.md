# Evidence Schema 1.0 — Android Public API Mapping

각 record는 `key`, `value`, `status`, `source`, 선택적 `limitations`, `applicable_model`, `applicable_profile`을 가진다. export 문서에는 `export_kind: android_public_api`를 사용한다.

| Android source | Canonical key | Value shape | Analyzer interpretation |
|---|---|---|---|
| `Build.MODEL` etc. | `android.build.*` | string | identity only |
| `Build.VERSION.*` | `android.version.*` | string/int | OS metadata |
| `SUPPORTED_ABIS` | `android.abi.supported` | string[] | userspace ABI candidates |
| `SUPPORTED_32/64_BIT_ABIS` | `android.abi.supported_32_bit/64_bit` | string[] | bitness-specific ABI sets |
| `Process.is64Bit()` | `android.process.is64_bit` | bool | current process only |
| `MemoryInfo` / `isLowRamDevice` | `android.memory.*` | int/bool | memory summary |
| `StatFs` | `android.storage.filesystem.*` | int | filesystem only |
| `GLES20.glGetString` | `android.graphics.gl.*` | string | exposed GL strings |
| `DisplayMetrics`/`Display` | `android.display.*` | int/float/object | display declaration/metrics |
| `hasSystemFeature` | `android.feature.*` | bool | declaration-only feature evidence |

The allowlist is implemented in `plf00wh_diag.compatibility`; unknown/private keys are rejected for this export kind. Synthetic fixtures are test inputs only.
