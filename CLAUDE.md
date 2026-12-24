# teamroom-signal

AI 팀방의 신호와 문지기 코드. GitHub Actions에서 모델 토큰 없이 돈다.

- `.github/workflows/cue-wake.yml`: 노션 대기 신호를 읽고 할 일이 있으면 이슈를 연다.
- `.github/workflows/routine-gate.yml`: 바뀐 게 있을 때만 예약 작업을 깨우는 문지기. 2026-12-24부터 자동 실행을 껐다(예약과 겹침). 돌 때마다 `gate-log/YYYY-MM.txt`에 한 줄을 남긴다.

## 일하는 방식
- 바꾸기 전에 `docs/PRODUCT.md`, `docs/DESIGN.md`, `docs/SECURITY.md`를 읽는다.
- 끝났다고 말하기 전에 `verify` 스킬을 돌리고 출력에 나온 사실만 보고한다.
- 문제를 찾으면 원인, 해결, 재발 방지를 함께 적고 고친다.
- 이 저장소는 공개다. 비밀값과 개인정보를 커밋하지 않는다.
- `gate-log/`는 자동 기록이다. 손으로 고치거나 지우지 않는다.
