"""teamroom-signal 검사. 네트워크와 비밀값 없이 돈다."""
import datetime as dt, pathlib, re, subprocess, sys
import yaml
ROOT = pathlib.Path(__file__).resolve().parents[3]
KST = dt.timezone(dt.timedelta(hours=9))
bad = 0
def check(name, ok, detail):
    global bad
    bad += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")

for f in sorted((ROOT / ".github/workflows").glob("*.yml")):
    try:
        y = yaml.safe_load(f.read_text(encoding="utf-8")); n = 0
        for job in y["jobs"].values():
            for s in job["steps"]:
                run = s.get("run", "")
                if not run: continue
                n += 1
                r = subprocess.run(["bash", "-n"], input=run, text=True, capture_output=True)
                if r.returncode: raise ValueError(r.stderr.strip())
                for code in re.findall(r"<<'PY'\n(.*?)\nPY(?:\n|$)", run, re.S):
                    compile(code, f.name, "exec")
        check(f.name, True, f"문법 정상, 단계 {n}개")
        check(f"{f.name} 권한", "pull_request_target" not in f.read_text(encoding="utf-8"), "pull_request_target 없음 여부")
    except Exception as e:
        check(f.name, False, e)

logs = sorted((ROOT / "gate-log").glob("*.txt"))
lines = [l for f in logs for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
gate = yaml.safe_load((ROOT / ".github/workflows/routine-gate.yml").read_text(encoding="utf-8"))
gate_on = "schedule" in (gate.get("on") or gate.get(True) or {})  # YAML은 on을 True로 읽는다
if not gate_on:
    print("SKIP 문지기 기록·토큰: 자동 실행이 꺼져 있음")
elif lines:
    last = lines[-1]
    at = dt.datetime.strptime(last[:16], "%Y-%m-%d %H:%M").replace(tzinfo=KST)
    age = (dt.datetime.now(KST) - at).total_seconds() / 3600
    check("기록", age < 24, f"마지막 {last[:16]}, {age:.1f}시간 전")
    streak = 0
    for l in reversed(lines):
        if "token 없음" not in l and "토큰 없음" not in l: break
        streak += 1
    missing = [n for n, w in (("ROUTINE_TOKEN", "token 없음"), ("NOTION_TOKEN", "노션 토큰 없음")) if w in last]
    check("토큰", not streak, f"빠짐 {', '.join(missing) or '없음'}, 연속 {streak}번 / 전체 {len(lines)}번")
    check("깨우기", "깨움=실패" not in last, "마지막 실행의 깨우기 실패 여부")
else:
    check("기록", False, "gate-log가 비어 있음")

pat = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|ntn_\w{20,}|secret_[A-Za-z0-9]{30,}|sk-ant-[\w-]{20,}|01[016789]-?\d{3,4}-?\d{4}(?!\d))")
hits = []
for n in subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, text=True).splitlines():
    if pat.search((ROOT / n).read_text(encoding="utf-8", errors="ignore")): hits.append(n)
check("유출", not hits, ", ".join(hits) or "비밀값·전화번호 모양 없음")
sys.exit(bool(bad))
