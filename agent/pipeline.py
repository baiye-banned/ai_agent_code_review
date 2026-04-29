from agent.scanner import scan_code
from agent.analyzer import analyze_issues
from agent.rewriter import suggest_fixes

def run_review(code: str):
    findings = scan_code(code)
    analysis = analyze_issues(findings)
    suggestions = suggest_fixes(analysis)
    return suggestions
