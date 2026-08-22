import argparse, json
from agentflow_studio import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="AgentFlow-Studio", description="Roda workflows a partir de JSON.")
    p.add_argument("file", help='arquivo workflow JSON com {"steps":[{"op":"upper"}]}')
    p.add_argument("input", nargs="?", default="")
    args = p.parse_args(argv)
    value, trace = core.run_file(args.file, args.input)
    for i, v in enumerate(trace):
        print("%d: %s" % (i, v))
    return 0
