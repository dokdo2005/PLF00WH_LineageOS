# Backup and recovery strategy

## Evidence status

- `Confirmed`: Phase 2.1은 실기기 쓰기·플래싱·RAM Loader 업로드를 수행하지 않는다.
- `Reported`: 외부 가이드는 설치 전 본인 기기의 전체 백업과 파티션 정보를 보관하도록 안내한다.
- `Inferred`: 복구 가능성을 높이려면 원본 덤프, GPT, 파티션별 크기, SHA-256, 도구 revision을 서로 독립적으로 보관해야 한다.
- `Unknown`: PLF00WH의 실제 eMMC 전체 범위, RPMB/OTP/eFuse 접근성, 백업만으로 복구 가능한 영역.

Phase 2.2에서도 모델 확인과 읽기 전용 식별만 수행한다. 쓰기 기능은 모델·펌웨어 프로필·SHA-256·dry-run·명시적 승인·read-back 설계가 구현되고 별도 승인될 때까지 사용하지 않는다.

