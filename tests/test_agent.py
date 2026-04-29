from agent.pipeline import run_review

def test_agent():
    code = "print('hello')"
    result = run_review(code)
    assert len(result) > 0
