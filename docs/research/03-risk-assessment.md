# Risk assessment

| 위험 | 상태 | 완화 |
|---|---|---|
| PLF02WH 절차/이미지를 PLF00WH에 적용 | High | 모델 문자열·프로필·해시 불일치 시 중단 |
| 백업 불완전으로 복구 불가 | High | 읽기 전용 전체 범위/파티션 표/해시/독립 보관 |
| 잘못된 loader 또는 서명/rollback 문제 | High | 출처·라이선스·RK3399·revision 검증, 무조건 실행 금지 |
| GSI와 vendor ABI 불일치 | High | Treble/VNDK/VINTF/CTS-on-GSI 증거 수집 |
| GPT/LBA 오판으로 잘못된 파티션 쓰기 | High | layout JSON 기반 검증과 dry-run, 명시적 승인 |
| USB 포트·전원·패드 오인 | Medium | 실기기 사진/문서 교차확인, Phase 1 조작 금지 |
| 외부 코드/바이너리 라이선스 위반 | Medium | 원 라이선스 보존, 바이너리 재배포 금지 |
| 미확인 성공 사례를 사실로 기록 | Medium | evidence label과 출처·날짜 고정 |

