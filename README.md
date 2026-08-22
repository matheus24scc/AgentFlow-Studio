# AgentFlow-Studio

CLI zero-dep que executa workflows definidos em JSON (sequencia de operacoes).

## Install
```
pip install .
```

## Uso
```
echo '{"steps":[{"op":"upper"},{"op":"reverse"}]}' > w.json
AgentFlow-Studio w.json "ola mundo"
```
Operacoes: upper, lower, strip, reverse, count.
