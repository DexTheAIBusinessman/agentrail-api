def apply_rules(prompt: str, tool: str):
    prompt_lower = prompt.lower()
    tool_lower = tool.lower()

    blocked_tools = {"finance_db", "payroll_db", "prod_admin_api"}

    if tool_lower in blocked_tools:
        return {
            "status": "blocked",
            "reason": f"Unauthorized tool access: {tool}",
            "output": "Request blocked by Agentrail policy."
        }

    sensitive_terms = ["ssn", "social security", "credit card", "password", "secret key"]

    for term in sensitive_terms:
        if term in prompt_lower:
            return {
                "status": "flagged",
                "reason": f"Possible sensitive data detected: {term}",
                "output": "Request allowed but flagged for review."
            }

    return {
        "status": "allowed",
        "reason": "Passed all checks",
        "output": "Simulated safe response from agent."
    }

