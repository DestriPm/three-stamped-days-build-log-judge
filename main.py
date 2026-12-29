import json
import re

def judge_build_log(log_content, strict=False):
    # Comprehensive build log judgment with severity scoring and strict mode
    lines = log_content.splitlines()
    error_patterns = [r"\berror\b", r"\bfail(?:ed)?\b", r"\bexception\b", r"\bfatal\b", r"\bpanic\b"]
    warning_patterns = [r"\bwarn(?:ing)?\b", r"\bcaution\b", r"\bdeprecat(?:ed|ion)\b"]
    
    found_errors = []
    found_warnings = []
    
    for line in lines:
        lower_line = line.lower()
        if any(re.search(pat, lower_line) for pat in error_patterns):
            found_errors.append(line)
        elif any(re.search(pat, lower_line) for pat in warning_patterns):
            found_warnings.append(line)
            
    if found_errors:
        return {"status": "fail", "score": 0, "errors": found_errors, "warnings": found_warnings}
    elif found_warnings and strict:
        return {"status": "fail", "score": 50, "errors": [], "warnings": found_warnings, "reason": "warnings in strict mode"}
    elif found_warnings:
        return {"status": "warn", "score": 80, "errors": [], "warnings": found_warnings}
    return {"status": "pass", "score": 100, "errors": [], "warnings": []}

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        strict_mode = "--strict" in sys.argv
        log_path = [arg for arg in sys.argv[1:] if not arg.startswith("--")][0]
        with open(log_path, 'r') as f:
            print(json.dumps(judge_build_log(f.read(), strict=strict_mode), indent=2))
    else:
        print(json.dumps({"status": "error", "message": "Usage: python main.py [--strict] <log_file>"}))
