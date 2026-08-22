import json

BUILTINS = {
    "upper": str.upper,
    "lower": str.lower,
    "strip": str.strip,
    "reverse": lambda s: s[::-1],
    "count": lambda s: str(len(s)),
}

def run_workflow(spec, initial):
    steps = spec.get("steps", []) if isinstance(spec, dict) else spec
    value = initial
    trace = [value]
    for step in steps:
        op = step.get("op") if isinstance(step, dict) else step
        fn = BUILTINS.get(op)
        if fn is None:
            raise ValueError("op desconhecido: %s" % op)
        value = fn(value)
        trace.append(value)
    return value, trace

def run_file(path, initial):
    with open(path) as f:
        spec = json.load(f)
    return run_workflow(spec, initial)
