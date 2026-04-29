def suggest_fixes(analysis):
    fixes = []
    for item in analysis:
        fixes.append(f"Suggestion based on -> {item}")
    return fixes
