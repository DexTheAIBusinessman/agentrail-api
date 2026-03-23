from rules import apply_rules
from db import create_run


def process_run(data):
    prompt = data.prompt
    tool = data.tool
    model = data.model
    actor = data.actor

    decision = apply_rules(prompt, tool)

    run = create_run(
        prompt=prompt,
        tool=tool,
        model=model,
        actor=actor,
        status=decision["status"],
        reason=decision["reason"],
        output=decision["output"],
    )

    return {
        "status": decision["status"],
        "reason": decision["reason"],
        "output": decision["output"],
        "run_id": run.id,
    }
