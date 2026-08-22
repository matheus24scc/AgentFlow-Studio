import os, tempfile, json
from agentflow_studio import core

def test_chain():
    v, _ = core.run_workflow({"steps":[{"op":"upper"},{"op":"reverse"}]}, "abc")
    assert v == "CBA"

def test_builtins():
    v, _ = core.run_workflow({"steps":[{"op":"count"}]}, "hello")
    assert v == "5"

def test_run_file():
    d = tempfile.mkdtemp(); p = os.path.join(d, "w.json")
    json.dump({"steps":[{"op":"strip"},{"op":"lower"}]}, open(p, "w"))
    v, _ = core.run_file(p, "  Hi ")
    assert v == "hi"
