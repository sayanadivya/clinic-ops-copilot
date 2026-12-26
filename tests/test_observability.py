import sys; sys.path.insert(0,"src")
from pacopilot.observability import health, alert_if, log_event
def test_health(): assert health({"db":True})["status"]=="ok"
def test_alert(): assert alert_if("errors",5,5)["firing"]
def test_log(): assert log_event("run",count=1)["event"]=="run"
