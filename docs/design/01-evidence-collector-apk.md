# PLF00WH Evidence Collector APK — Design Only

이 문서는 APK 구현 명세가 아니라 Phase 2.4.8 offline prototype을 위한 설계다. 실제 APK를 빌드·서명·설치·실행하지 않는다.

## 원칙

- 대상 고정: model `PLF00WH`, profile `PLF00WH_AB767`.
- normal Android public API만 사용한다. root, ADB, hidden API/reflection, exploit, shell, raw disk, partition, recovery, network는 금지한다.
- 권한 없는 user-triggered Activity로 수집하고 background service/autostart를 만들지 않는다.
- export는 schema 1.0 allowlist JSON만 지원한다. `synthetic`, source, status, collection date를 기록하되 synthetic 값을 프로파일 관찰값으로 병합하지 않는다.
- serial, MAC, IMEI/MEID, SSID/BSSID, account, token, certificate/private key, payment/security area, raw log는 거부한다.

## 화면과 데이터 흐름

1. 사용자가 Collector를 열고 대상/수집 목록을 확인한다.
2. Settings-like identity, ABI/process, memory/storage, graphics/display, framework declarations를 API별 상태와 함께 표시한다.
3. 사용자가 명시적으로 export를 선택하면 JSON allowlist 검사를 수행한다.
4. 저장/공유 전 개인정보 거부 및 `PLF00WH_AB767` 범위 검사를 수행한다.
5. 호환성 판단은 앱이 하지 않으며 offline analyzer가 `Unknown`과 제한을 유지한다.

에뮬레이터에서만 API contract와 export schema를 검증하며, AB767 설치는 별도 승인 없이는 수행하지 않는다.
