# Alternative Emulator Setup

## Plan A — Android 11 ARM64 macOS

Use the existing official `google_apis/arm64-v8a` image and isolated AVD `PLF00WH_API30_ARM64`. Do not delete or overwrite the AVD. Before ADB, require an empty transport list or the single expected emulator serial. The tested host remained `offline` and QEMU hung before installation, so this path is currently `Blocked`.

## Plan B — Android 15 ARM64 macOS

This path requires the official `system-images;android-35;google_apis;arm64-v8a` package, which was not installed during this phase. No download or license approval was performed. It must remain separate from API 30 and its results must not be used as Android 11 evidence.

## Plan C — Android 11 x86_64 Linux CI

Use the manual workflow [android-emulator-validation.yml](../../.github/workflows/android-emulator-validation.yml). It creates `PLF00WH_API30_X86_64` on a GitHub-hosted Ubuntu runner, uses a headless official image, and limits ADB to the created emulator. A workflow not dispatched is `Not run`; a build-only CI success is not emulator success.
