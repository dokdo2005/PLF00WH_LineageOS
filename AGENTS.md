# Agent and contributor guidance

- PLF00WH만 대상으로 한다. PLF02WH/PLF20WH/PLT01WH의 절차·바이너리를 혼용하지 않는다.
- 실기기 쓰기, 플래싱, eMMC 초기화, 부트로더 변경은 명시적 승인과 사전 검증 없이 수행하지 않는다.
- 사실은 `Confirmed`, `Reported`, `Inferred`, `Unknown`으로 표시하고 출처·확인 날짜를 남긴다.
- 펌웨어, 전체 덤프, 개인 데이터, 인증 정보, 일련번호와 생성 이미지는 커밋하지 않는다.
- 도구는 모델/펌웨어 프로필/SHA-256/dry-run/명시적 쓰기 승인 설계를 우선한다.
- 문서 변경 후 `python -m pytest`와 YAML/Markdown 기본 검사를 수행한다.

