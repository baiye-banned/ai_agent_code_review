def scan_code(code: str):
    issues = []
    if "print(" in code:
        issues.append("Debug print statement detected.")
    if len(code) > 500:
        issues.append("File too long; consider modularization.")
    return issues
