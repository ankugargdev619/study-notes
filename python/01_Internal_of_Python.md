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

Another way to visualize the tokenized code
Source file
```python
x = 2
y = 3

if x > y:
    z = x - y
else:
    z = y - x

print(z)
```

```sh 
python3 -m tokenize file.py
```

```txt
0,0-0,0:            ENCODING       'utf-8'        
1,0-1,1:            NAME           'x'            
1,2-1,3:            OP             '='            
1,4-1,5:            NUMBER         '2'            
1,5-1,6:            NEWLINE        '\n'           
2,0-2,1:            NAME           'y'            
2,2-2,3:            OP             '='            
2,4-2,5:            NUMBER         '3'            
2,5-2,6:            NEWLINE        '\n'           
3,0-3,1:            NL             '\n'           
4,0-4,2:            NAME           'if'           
4,3-4,4:            NAME           'x'            
4,5-4,6:            OP             '>'            
4,7-4,8:            NAME           'y'            
4,8-4,9:            OP             ':'            
4,9-4,10:           NEWLINE        '\n'           
5,0-5,4:            INDENT         '    '         
5,4-5,5:            NAME           'z'            
5,6-5,7:            OP             '='            
5,8-5,9:            NAME           'x'            
5,10-5,11:          OP             '-'            
5,12-5,13:          NAME           'y'            
5,13-5,14:          NEWLINE        '\n'           
6,0-6,0:            DEDENT         ''             
6,0-6,4:            NAME           'else'         
6,4-6,5:            OP             ':'            
6,5-6,6:            NEWLINE        '\n'           
7,0-7,4:            INDENT         '    '         
7,4-7,5:            NAME           'z'            
7,6-7,7:            OP             '='            
7,8-7,9:            NAME           'y'            
7,10-7,11:          OP             '-'            
7,12-7,13:          NAME           'x'            
7,13-7,14:          NEWLINE        '\n'           
8,0-8,1:            NL             '\n'           
9,0-9,0:            DEDENT         ''             
9,0-9,5:            NAME           'print'        
9,5-9,6:            OP             '('            
9,6-9,7:            NAME           'z'            
9,7-9,8:            OP             ')'            
9,8-9,9:            NEWLINE        '\n'           
10,0-10,0:          ENDMARKER      ''
```

# parser
The role of the parser is to take the tokenizer output and check if that follows the proper grammar of python. It then outputs an AST (Abstract Syntax Tree). This is the part which rejects the output with a Syntax error. It main roles are:
- Validate syntax
- Encode precedence and associativity
- Builds the nesting structure
- Produces error messages

In continuation to above example, the AST of above code will look like below

```sh
python3 -m ast -i 2 file.py
```

```txt
Module(
   body=[
      Assign(
         targets=[
            Name(id='x', ctx=Store())],
         value=Constant(value=2)),
      Assign(
         targets=[
            Name(id='y', ctx=Store())],
         value=Constant(value=3)),
      If(
         test=Compare(
            left=Name(id='x', ctx=Load()),
            ops=[
               Gt()],
            comparators=[
               Name(id='y', ctx=Load())]),
         body=[
            Assign(
               targets=[
                  Name(id='z', ctx=Store())],
               value=BinOp(
                  left=Name(id='x', ctx=Load()),
                  op=Sub(),
                  right=Name(id='y', ctx=Load())))],
         orelse=[
            Assign(
               targets=[
                  Name(id='z', ctx=Store())],
               value=BinOp(
                  left=Name(id='y', ctx=Load()),
                  op=Sub(),
                  right=Name(id='x', ctx=Load())))]),
      Expr(
         value=Call(
            func=Name(id='print', ctx=Load()),
            args=[
               Name(id='z', ctx=Load())]))])
```

# compiler
The compiler takes the **AST** from the parser and turns it into bytecode, a low-level instruction set for the Python virtual machine. The result is packages as a code object, which the interpreter then executes.

