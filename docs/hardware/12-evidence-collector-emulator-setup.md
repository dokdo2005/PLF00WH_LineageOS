# Emulator Setup and Safety Boundary

## Reproducible setup

Use an official Android SDK image only:

```text
system-images;android-30;google_apis;arm64-v8a
AVD: PLF00WH_API30_ARM64
RAM: 2048 MiB
```

The AVD name references the research project only; it does not emulate RK3399 or assert PLF00WH hardware. The tested image defaulted to 1080×1920, so 800×1280 was not treated as verified.

Before any ADB action, inspect the complete transport list. Continue only if the explicitly created emulator is the sole transport and has the expected `emulator-*` serial. Do not run commands against an unrecognized serial. Never use this procedure with a physical device.

Allowed emulator scope is limited to installing the debug prototype, launching it, running tests, and retrieving the test JSON it creates. Fastboot, rkdeveloptool, recovery, raw disk, partition, firmware, loader and GSI operations are out of scope.

In this validation attempt the emulator stayed `offline` and QEMU hung, so no installation or ADB test command was issued. The result is documented as `Not run`, not success.
