# Phase 2.4.6 — Offline compatibility analysis

확인일: 2026-12-20. 대상은 `PLF00WH_AB767`이며, 이 단계는 정제된 metadata를 읽는 offline analyzer 개발이다. 실기기, ADB, Fastboot, rkdeveloptool, raw disk, partition, firmware image, GSI artifact를 열거나 실행하지 않는다.

## Evidence schema

입력 문서의 최소 형식은 다음과 같다.

```json
{
  "schema_version": "1.0",
  "synthetic": true,
  "device": {"model": "PLF00WH", "firmware_profile": "PLF00WH_AB767"},
  "evidence": [
    {
      "key": "ro.product.cpu.abi",
      "value": "arm64-v8a",
      "status": "Reported",
      "source": "sanitized property text",
      "observed_at": "2026-12-20",
      "applicable_model": "PLF00WH",
      "applicable_profile": "PLF00WH_AB767",
      "limitations": ["not a boot test"]
    }
  ]
}
```

`status`는 `Confirmed`, `Reported`, `Inferred`, `Unknown`만 허용한다. Evidence status와 analyzer outcome은 별도다. Analyzer outcome은 `Compatible`, `Incompatible`, `Unknown`, `Blocked`이며, recovery readiness가 `HOLD`이면 모든 GSI 후보와 installation readiness가 `Blocked`이다.

모든 parser 입력은 1 MiB로 제한한다. JSON schema/version, model/profile, evidence key/value/status를 검증하고, serial/MAC/auth token/signature/user path 키를 마스킹한다. XML은 `DOCTYPE`, `ENTITY`, `SYSTEM`, `PUBLIC` 선언을 거부하고 표준 library의 제한된 element parsing만 사용한다.

## CLI

```text
plf00wh-diag compatibility validate --input evidence.json
plf00wh-diag compatibility analyze --input evidence.json
plf00wh-diag compatibility matrix --input evidence.json
plf00wh-diag compatibility report --input evidence.json --format json
plf00wh-diag compatibility report --input evidence.json --format text
```

Supported offline inputs are evidence JSON, Android property text, VINTF manifest/matrix XML, partition/AVB/boot metadata JSON, and kernel configuration text. `compatibility` does not instantiate `CommandRunner` and cannot call an external device tool.

## Analyzer boundaries

- `Confirmed`: schema validation, size limit, privacy masking, model/profile rejection, ABI conflict detection, basic VINTF structure extraction, partition/AVB metadata extraction and deterministic GSI matrix generation are implemented and synthetic-tested.
- `Reported`: a property such as `ro.treble.enabled=true` is reported as input evidence; it is not independently verified by this tool.
- `Inferred`: ABI flags such as 32-bit/64-bit userspace support are derived from supplied ABI properties.
- `Unknown`: missing ABI, VNDK, VINTF, partition, AVB, HAL or recovery evidence remains unknown. XML parsing is not `libvintf` compatibility validation.
- `Blocked`: installation readiness is blocked by the existing AB767 recovery `HOLD`, regardless of generic RK3399 capability.

`Compatible` is intentionally not emitted by the initial analyzer. No synthetic result is written back into the real AB767 profile or treated as a device observation.

## Fixtures and safety

Fixtures under `fixtures/compatibility/` are explicitly synthetic. They cover known AB767 metadata, ABI variants, valid/unsafe VINTF XML, partition/AVB metadata, invalid schema, PLF02WH rejection and privacy masking. No raw firmware, partition image, serial, MAC, credential, or original diagnostic log is included.
