When a python script or source code is executed, it has below stages
source -> tokenizer -> parser -> AST (Abstract Syntax Tree) -> compiler -> bytecode -> interpreter (eval loop) -> result

# tokenizer:
The tokenizer converts the written code into smallest meaningful units of the language called as tokens. The parser then works on those instead of an individual characters.
Example

```python
x = 1 + foo(2)
```

Converts roughly to
`
NAME 'x' | OP '=' | NUMBER '1' | OP '+' | NAME 'foo' | OP '(' | NUMBER '2' | OP ')' | NEWLINE
`
Visualizing yourself
```python
import tokenize, io
src = "if x:\n  y=1\n"

for tok in tokenize.generate_tokens(io.StringIO(src).readline):
  print(tok.type, tokenize.tok_name[tok.type], repr(tokk.string))
```
