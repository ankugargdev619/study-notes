import sys
import dis

frame_depth = {}
instruction_cache = {}


def my_trace(frame, event, args):

    # Ignore the tracer's own execution
    if frame.f_code.co_name == "my_trace":
        return None

    if event == "call":
        frame.f_trace_opcodes = True
        frame.f_trace_lines = True

        parent_depth = frame_depth.get(id(frame.f_back), -1)
        frame_depth[id(frame)] = parent_depth + 1

        if frame.f_code not in instruction_cache:
            instruction_cache[frame.f_code] = {
                instr.offset: instr for instr in dis.get_instructions(frame.f_code)
            }

        depth = frame_depth[id(frame)]
        print("    " * depth + f"CALL: {frame.f_code.co_name}")

    elif event == "opcode":
        depth = frame_depth.get(id(frame), 0)
        pad = "    " * depth

        current = instruction_cache[frame.f_code].get(frame.f_lasti)

        if current:
            print(f"{pad}[{frame.f_lasti:03}] {current.opname:<25} {current.argrepr}")

    elif event == "line":
        depth = frame_depth.get(id(frame), 0)
        print("    " * depth + f"LINE: {frame.f_lineno}")

    elif event == "return":
        depth = frame_depth.get(id(frame), 0)
        print("    " * depth + f"RETURN: {args!r}")
        frame_depth.pop(id(frame), None)

    return my_trace


try:
    sys.settrace(my_trace)
    result = eval('"-".join([letter for letter in "hello"])')
finally:
    sys.settrace(None)

print("\nFinal result:", result)
