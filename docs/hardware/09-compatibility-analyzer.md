# Offline compatibility analyzer safety and usage

## Scope

The analyzer consumes sanitized files only. It does not connect to PLF00WH, enumerate USB, invoke ADB/Fastboot/rkdeveloptool, read a disk, parse a raw firmware image, unlock a bootloader, or install/boot a GSI.

## Safe input types

- Evidence JSON with schema version `1.0`
- Android property text
- VINTF manifest or matrix XML without DTD/entity declarations
- Sanitized partition metadata JSON
- Sanitized AVB/boot metadata JSON
- Kernel configuration text

Input files are limited to 1 MiB. The parser rejects unsupported schema versions, wrong models/profiles, malformed records, unsafe XML declarations and unsupported input kinds. Privacy-shaped keys such as serial, MAC address, token, signature and user path are masked before analysis.

## Interpretation

The report separates source evidence status from compatibility outcome. `Unknown` is not compatible. `Inferred` is not confirmed. `Compatible` is reserved for a future complete, device-specific evidence path and is not produced by the initial implementation. Existing recovery readiness is `HOLD`, so installation readiness remains `Blocked`.

## Example

```sh
plf00wh-diag compatibility report \
  --input fixtures/compatibility/ab767_evidence.json --format text
```

The expected result is a synthetic report with missing userspace/vendor/partition evidence and `Installation readiness: Blocked`.
