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
Compiler has below parts
1. Symbol construction
The compiler first walks the AST to work out scopes. For every name it decides whether it is:
- local -> LOAD_FAST
- global -> LOAD_GLOBAL
- free/cell variable in a closure -> LOAD_DEREF
2. Bytecode generation
It walks the AST again and emits instructions into basic blocks, which are straight-line sequences with jumps between them.
3. Optimization
- Constant folding: x = 24 * 60 is computed at compile time and stored as 1440.
- Dead code removal: code after a return is dropped
- Jump simplification: jumps to jumps are collapsed
- It also computes the max stack depth the function will need 
4. Assembly
The blocks are flattened into a single byte string, jump offsets are resolved, and line-number and exception tables are built.

```sh
python3 -m dis file.py
```

```txt
  0           RESUME                   0

  1           LOAD_SMALL_INT           2
              STORE_NAME               0 (x)

  2           LOAD_SMALL_INT           3
              STORE_NAME               1 (y)

  4           LOAD_NAME                0 (x)
              LOAD_NAME                1 (y)
              COMPARE_OP             148 (bool(>))
              POP_JUMP_IF_FALSE       11 (to L1)
              NOT_TAKEN

  5           LOAD_NAME                0 (x)
              LOAD_NAME                1 (y)
              BINARY_OP               10 (-)
              STORE_NAME               2 (z)
              JUMP_FORWARD             9 (to L2)

  7   L1:     LOAD_NAME                1 (y)
              LOAD_NAME                0 (x)
              BINARY_OP               10 (-)
              STORE_NAME               2 (z)

  9   L2:     LOAD_NAME                3 (print)
              PUSH_NULL
              LOAD_NAME                2 (z)
              CALL                     1
              POP_TOP
              LOAD_CONST               1 (None)
              RETURN_VALUE
```

# execution
The byte code generated is then executed line by line by an interpreter inside a Virtual Machine. We need virtual machine because the machine code for different OS is different.
And the VM acts as an abstraction layer which helps in keeping the process before this step more or less same.
There are multiple implementations for this interpreter in different languages, CPython is one popular and original implementation.
The execution essentially happens inside an evaluation loop of the interpreter. It has access to execution stack, current frame and the python objects in the memory.
Python uses Python Data Object Model which means that anything that is stored in python is an Object.

- The evaluation loop takes a code object and convert into a series of frame objects
- The interpreter has at least one thread
- Each thread has a thread state
- Frame objects are executed in a stack, called the frame stack

## Constructing a thread state
Before a frame is executed, it needs to be linked to a thread. CPython can have many threads running at any one time within a single interpreter. The interpreter state includes a linked list of those threads. CPython has atleast 1 thread and each thread has its own state. 

## Constructing Frame Objects
Compiled code objects are inserted into frame objects. Frame objects are a python type, so they can be references from both C and Python.

## Frame execution
The local, global variables are determined at runtime based on how the function, module or block was called.
There are other uses of frames, like the coroutine decorator, which dynamically generates a frame with the target as a variable.

There is a frame evaluation function inside the interpreter, each line of the byte is processed through this frame evaluation function.

## Value stack
It is a list of pointers to PyObject instances. These could be values like variables, references to fucntions.
The value has 2 operations, push and pop and it is used to store the pointer to the object in the memory.


## Memory management inside the CPython
In C before we can start using any variable, memory is required to be allocated to it. In C there is below type of memory allocation:
1. Static memory allocation
The requirement of the memory is calculated during compilation only
2. Automatic memory allocation
Memory requirements for a scope are allocated within the call stack when a frame is entered are freed once the frame is terminated.
3. Dynamic memory allocation
Memory can be requested and allocated dynamically a runtime by calls to the memory allocation API. A special part of the memory is reserved for the this dynamic memory allocation and this part is called as heap.

Python itself is a dynamic language and you don't need to need to specify the size of the variables at the time of compilation.
This means the memory has to be allocated from the heap. Python uses something called garbage collector which frees up the space which is not required.

The python memory allocator has memory blocks. Whenever the requirement comes, the memory is allocated from the block of the memory.

### Object Memory Allocation Domain
Allocate memory related to the Object in Python. It is also used for compiler, AST, parser and evaluation loop. 
We can understand the memory assignment through tracemalloc module

### Raw memory allocation 
It is either called directly or when the other 2 domains are called with a request size over 512 kb.

### Custom Domain Allocators 
CPython allows overriding the allocation implementation for any of three domains. If your system environment requires bespoke memory checks or algorithms then you can plug a new set of allocation functions into the runtime.

### Reference counting
To create a variable in Python, you have to assign a value to a uniquely named variable. When a value is assigned to a variable in Python, the name of the variable is checked within the locals and globals scope to see if it already exists.

If the variable is not present in any locals() or globals() then a new list object is created and pointer for that is stored in the locals() dictionary.
Now there's one reference to new variable that we created.
**A list objects's memory should not be freed while there are valid references to it.**
Python maintains a reference counter for the number dependencies on the value. Whenever a new dependency is added, the count is incremented and when the dependency is no longer there, the counter is decremented.

If the reference count reaches 0 then it's assumed that the memory is no longer needed and it's automatically freed.
Each `PyObject` has an `ob_refcnt` which counts the number of references to that object.

The reference counter is incremented when a new variable is assigned to the object
The reference counter is decremented if the variable falls outside the scope in which it was declared.

Code snippet:
```python
import sys

y = "hello"


def greet(message=y):
    print(message.capitalize() + " " + y)


messages = [y]

greet(*messages)

print(sys.getrefcount(y))
```


Output:
```sh
python3 ref_counting.py 
Hello hello
6
```

### Garbage Collection
The reference counter for allocating and deallocating the memory is a very clean approach and simple as well. But it fails in case of cyclical references.
Take below code for example:
```python
x = []
x.append(x)
del x
```

In this case, the reference count of `x` reaches to 2 because x is being self referenced.
When when `del x` executes, it only decrements the ref counter by 1 and 1 ref counter still remains. This is where garbage collection comes into the picture.

Garbage Collector is a little complex piece of code which runs occasionally to free up the space. Since the ref counter is already in place the job of the Garbage collector is to only find the objects with cyclic references.


## Parallelism and concurrency
Parallelism : Parallelism means having multiple processes executing the code parallely at the same time. To achieve this CPU should have multiple cores which can be used t execute code in parallel. `multiprocessing` and `subunterpreters` both are the modules available to run the code in parallel.

Concurrency : This is not same as running processes in parallel but it is just scheduling the processes in such a way that other tasks can continue executing even when the response for the a task is pending. This can done wit `asyncio` and `threading`.

### Structure of a process:
Operating system provides an API for starting a new process. When a process is created, it's registered by the operating system so that it knows which processes are running. Processes are given a unique ID. Depending on the operating system, they can have several other properties.
Once a process is started, it is given below things:
- A stack of memory for calling subroutines
- A heap for dynamic memory allocation
- Access to files, locks and sockets on operating systems

CPU also maintains below
- A register holding the current instruction being executed or any other data needed by the process for that instruction
- An instruction pointer or program counter indicating which instruction in the program sequence is being executed

There are 2 approaches to allow parallel execution of the instructions
1. Fork another process
2. Spawn a thread

#### Multiprocessing:
It offers a scalable parallel execution API for Python. Data can be shared between processes and CPU-intensive work can be broken into parallel tasks to take advantage of multicore or multi-CPU computers.
Multiprocessing isn't a suitable solution when the task is I/O bound rather than CPU intensive. If we spawn four worker processes to read ans write to the same filles, then one would do all the work and the other three would wait for the lock to be released.

#### Multithreading:
We know that each thread has below features:
- A stack of subroutines
- A heap of memory
- Access to files, locks and sockets on the operating system

When when we need to run multiple instructions in parallel, a single program counter cannot keep track of the instructions to be executed.
To get around this, modern operating systems allow processes to signal the operating system to branch their execution into multiple threads.
Each thread will have its own program counter but use the same resources as the host process. Each thread also has its own call stack, so it can be executing a different function.

Multithreading comes with it's own problems like multiple threads can try to access the same objects in the memory. The solution to this is thread safety, which involves making sure that memory space is locked by a single thread before it's accessed.

**The GIL (Global Interpreter Lock)**:
The python evaluation loop is not thread-safe. There are many parts of the interpreter state, such as the garbage collector, that are shared and global. To get around this, a mega-lock called Global Interpreter Lock is implemented in Python. Before any Opcode is is executed in the frame-evaluation loop the GIL is acquired by the thread. Once opcode has been executed, the GIL is released.

Though this solves the thread-safety issue however it comes with another drawback that only one thread can execute the bytecode operation at any given time.
To stop a single frame execution from permanently holding the GIL, the evaluation loop state stores a flag, `gil_drop_request`. After every bytecode operation has completed in a frame, this flag is checked, and GIL is temporarily released before being reacquired.

**Starting threads in python**
```python
from queue import Queue
from threading import Thread, current_thread, Lock
import socket
import time

timeout = 1.0
print_lock = Lock()
start_time = time.perf_counter()


def log(message):
    elapsed = time.perf_counter() - start_time
    with print_lock:
        print(f"[{elapsed:6.2f}s] {message}", flush=True)


def check_port(host: str, port: int, results: Queue):
    thread_name = current_thread().name

    log(f"{thread_name} STARTED checking port {port}")

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)

    log(f"{thread_name} WAITING for socket connection on port {port}")

    try:
        result = sock.connect_ex((host, port))

        if result == 0:
            results.put(port)
            log(f"{thread_name} Port {port} is OPEN")
        else:
            log(f"{thread_name} Port {port} is CLOSED")

    finally:
        sock.close()

    # Artificial I/O wait to make concurrency visible.
    # Remove this when experimenting with real network connections.
    log(f"{thread_name} SIMULATING I/O WAIT")
    time.sleep(2)

    log(f"{thread_name} FINISHED port {port}")


def main():
    global start_time

    start_time = time.perf_counter()

    host = "localhost"
    threads = []
    results = Queue()

    log("MAIN THREAD STARTED")

    for port in range(80, 100):
        t = Thread(target=check_port, args=(host, port, results), name=f"Worker-{port}")

        t.start()
        threads.append(t)

    log("MAIN THREAD: All workers started")

    for t in threads:
        log(f"MAIN THREAD: Waiting for {t.name}")
        t.join()

    log("MAIN THREAD: All workers completed")

    while not results.empty():
        print(f"Port {results.get()} is open")

    log("MAIN THREAD FINISHED")


if __name__ == "__main__":
    main()
```

Now the a natural question comes into the mind is that if Python has a GIL then how can multi threading be faster?
The answer to this is that the thread do a lot more work than just executing the bytecode, it might be waiting for the I/O operations to get completed.
When a thread is waiting for an operation to complete, the GIL is released and allows other thread to execute the bytecode further.


### Generator functions in Python:
Python generators are the functions that return a `yield` statement and can be called continually to generate further values.
Generators are usually used as a memory efficient way to loop through values in a large block of data, like a file, a database or over a network.

```python
def letters():
  i = 97
  end = 97 + 26
  while i < end:
    yield chr(i)
    i += 1
```

### Coroutines:
Coroutines are functions which can pause execution, save state and continue the execution later when required. To mark a function as a coroutine, you must mark the function with `async` and `await` keywords.
```python
import asyncio


async def sleepy_alarm(time):
    await asyncio.sleep(time)
    return "Wake up!"


alarm = sleepy_alarm(10)
print(alarm)
print(asyncio.run(alarm))
```

```sh
python3 coroutines.py
<coroutine object sleepy_alarm at 0x70f9ecbb1970>
Wake up!
```

The `asyncio.run` is used to create new event loop which keeps track of coroutines it is executing and allows resuming once the code has been executed.
`asyncio.run` performs below tasks:
1. Start a new event loop.
2. Wrap the coroutine object in a task.
3. Set a callback on the completion of the task.
4. Loop over the task until it completes.
5. Return the result.

**Event Loops**
Event loops are the glue that holds the async code together. Written in pure Python, event loops are object containing tasks.
Any of the tasks in the loop can have callbacks. The loop run the callback if a task completes or fails.
`loop = asyncio.new_event_loop()`

```python
import time
import asyncio


timeout = 10.0


async def check_port(host: str, port: int, results: list):
    try:
        r, w = await asyncio.wait_for(
            asyncio.open_connection(host=host, port=port), timeout=timeout
        )
        results.append(port)
        w.close()
        await w.wait_closed()
    except (OSError, asyncio.TimeoutError):
        pass


async def scan(start, end, host):
    tasks = []
    results = []
    for port in range(start, end):
        tasks.append(check_port(host, port, results))
    await asyncio.gather(*tasks)
    print(results)
    return results


if __name__ == "__main__":
    start = time.time()
    host = "localhost"
    results = asyncio.run(scan(0, 10000, host))
    for result in results:
        print(f"Port {result} is open")
    print(f"Completed scan in {time.time() - start} seconds")
```

```sh
python3 port_scanner.py     
[80, 631]
Port 80 is open
Port 631 is open
Completed scan in 5.236577749252319 seconds
```
