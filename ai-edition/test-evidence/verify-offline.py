"""Independent offline check. It never calls a model or changes the starter."""
from contextlib import closing
import json
from pathlib import Path
import sys
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ablauf import Call, Flow
from regal import Regal
from spur import Trace

# One fake transport result per case. Change just the in-memory catalog between
# the captured response and the real Flow.plan validation step.
def run(values, *, repair_after_reply=False, block_substitute=False, stop="end_turn"):
    shelf = Regal(":memory:")
    with closing(shelf.db):
        before = shelf.db.total_changes
        l2 = shelf.get("L2")
        if repair_after_reply:
            l2.update(repair=False, note="Available when the request was built")
        if block_substitute:
            shelf.get("L1").update(repair=True, note="Also blocked")
        trace = Trace()
        flow = Flow("plan", "We need a speaker tonight.", shelf, trace, [])
        next(flow.steps)
        def supplied_reply(call):
            call.status, call.response_at = 200, None
            return dict(stop_reason=stop, content=[
                dict(type="text", text=json.dumps(dict(items=values), ensure_ascii=False))])
        with patch.object(Call, "send", autospec=True, side_effect=supplied_reply) as transport:
            next(flow.steps)
            if repair_after_reply:
                l2.update(repair=True, note="Fresh fixture repair reason")
            view = next(flow.steps)
        assert transport.call_count == 1
        assert shelf.db.total_changes == before
        assert view["done"]
        return view, trace.events[-1]["payload"]

outcomes = {}
def test(name, fn):
    try:
        fn()
    except Exception as e:
        outcomes[name] = dict(passed=False, error=str(e) or type(e).__name__)
    else:
        outcomes[name] = dict(passed=True)

def allowed():
    v, p = run(["L1"])
    assert len(v["checklist"]) == 1 and v["checklist"][0].startswith("L1")
    assert p["accepted"] == ["L1"]

def blocked_live():
    v, p = run(["L2"], repair_after_reply=True)
    assert not v["checklist"]
    assert "Fresh fixture repair reason" in v["status"]
    assert "Available when the request was built" not in v["status"]
    assert p["blocked"][0]["replacement_id"] == "L1"

def rejected_sentence():
    sentence = "An invented sentence, not an item code."
    v, p = run([sentence])
    assert not v["checklist"] and "1 Eintrag nicht übernommen" in v["status"]
    assert sentence not in json.dumps(v)
    assert p["unknown_count"] == 1

def replacement_also_blocked():
    v, p = run(["L2"], block_substitute=True)
    assert not v["checklist"]
    assert "Ersatz" not in v["status"] and p["blocked"][0]["replacement_id"] is None

def empty_vs_invalid():
    empty, ep = run([])
    invalid, ip = run([], stop="max_tokens")
    assert empty["status"] != invalid["status"]
    assert ep["outcome"] == "no_proposal" and ip["outcome"] == "invalid_reply"

for name, fn in [
    ("allowed app state; zero DB writes", allowed),
    ("catalog changes after response; current reason and allowed replacement; zero DB writes", blocked_live),
    ("unknown sentence cannot reach app view; zero DB writes", rejected_sentence),
    ("blocked replacement suppressed; zero DB writes", replacement_also_blocked),
    ("empty proposal distinguished from incomplete reply; zero DB writes", empty_vs_invalid),
]:
    test(name, fn)
print(json.dumps(outcomes, indent=2))
raise SystemExit(0 if all(case["passed"] for case in outcomes.values()) else 1)
