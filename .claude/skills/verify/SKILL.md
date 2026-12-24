---
name: verify
description: 이 저장소의 workflow나 문서를 바꾼 뒤, 또는 문지기가 정말 돌고 있는지 확인할 때 쓴다.
---

1. 최신 기록을 받는다: `git pull --rebase`
2. `python3 .claude/skills/verify/verify.py`를 돌린다.
3. FAIL은 고치고 다시 돌린다. `토큰` FAIL은 비밀값이 없다는 뜻이라 사람만 넣을 수 있다. 빠진 이름만 정확히 알린다.
4. 출력 줄을 근거로 보고한다. 돌리지 못한 검사는 돌리지 못했다고 쓴다.

초록색 Actions 표시만 보고 정상이라고 하지 않는다. 토큰이 없어도 작업 자체는 성공으로 끝날 수 있다.
