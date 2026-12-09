# Phase 1 report

## 결론

PLF00WH의 우선 조사 경로는 순정 커널·vendor·odm을 보존하는 GSI 기반 포팅이다. 다만 현재 근거만으로 특정 LineageOS 버전, 설치 성공, 하드웨어 세부 사양 또는 복구 가능성을 확정할 수 없다. PLF02WH 빌더는 자체 README가 PLF00WH 비호환이라고 명시하므로 코드·이미지·절차를 직접 재사용하지 않는다.

## 완료 항목

- 저장소 초기 구조와 안전 정책 작성
- 참고 자료 접근성·revision·라이선스·구현 내용 기록
- PLF00WH/PLF02WH 범위 분리
- 커널 빌드·USB/부트 모드·백업/복구·GSI 위험 문서화
- Python 테스트 및 GitHub Actions CI 추가
- 펌웨어/덤프/개인정보/대용량 산출물 ignore 정책 추가

## Phase 2에서 필요한 실기기 정보

- 모델명, 보드/부트로더 식별자, USB VID/PID/serial
- Loader/MaskROM 각각의 읽기 전용 식별 결과
- GPT 전체와 파티션 이름·시작 LBA·크기
- boot/vendor/odm/super/vbmeta 메타데이터와 SHA-256
- `ro.treble.enabled`, VNDK/API level, VINTF 검사 결과
- kernel release/config/module/DTB 정보
- 원본 백업의 read-back 검증과 별도 보관 확인

## 다음 작업 권장

1. 실제 기기에서 쓰기 없이 위 정보를 수집한다.
2. `ab326`/`ab673`은 이미지가 확보된 경우에만 바이너리·DTB·vendor ABI를 비교한다.
3. 복구 백업을 독립적으로 검증한 뒤 GSI 후보를 호환성 매트릭스로 평가한다.
4. 모델 검증·SHA-256·dry-run·명시적 쓰기 승인·read-back을 구현하고 테스트한다.

