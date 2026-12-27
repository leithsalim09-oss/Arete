"""A tiny interpreter for the assembly languages printed on real Component 2 papers, so every model program in the
bank is run on test inputs and compared with what the question asks for. Each instruction set is a dict of
command -> description (shown to the learner in a table) and the semantics below."""

SETS = {
    # Oct 2021 / 2023 style: accumulator, memory addresses named by DAT labels
    'lmc': {'INP': 'Input a value into the accumulator', 'OUT': 'Output the value in the accumulator', 'STA x': 'Store the accumulator in memory location x',
            'LDA x': 'Load the value in memory location x into the accumulator', 'ADD x': 'Add the value in memory location x to the accumulator',
            'SUB x': 'Subtract the value in memory location x from the accumulator', 'BRP label': 'Branch to label if the accumulator is zero or positive',
            'BRZ label': 'Branch to label if the accumulator is zero', 'BRA label': 'Branch always to label', 'HLT': 'Stop the program', 'DAT n': 'Reserve a memory location holding the value n'},
    # Oct 2020 style: accumulator with immediate values
    'imm': {'IN': 'Input a value into the accumulator', 'OUT x': 'Output the value x', 'OUTA': 'Output the value in the accumulator', 'ADD y': 'Add the value y to the accumulator',
            'SUB y': 'Subtract the value y from the accumulator', 'JPOS label': 'Jump to label if the accumulator is more than zero', 'JNEG label': 'Jump to label if the accumulator is less than zero',
            'JZERO label': 'Jump to label if the accumulator is zero', 'JMP label': 'Jump to label'},
    # 2019 style: accumulator, numeric hex addresses
    'addr': {'IN': 'Input a value into the accumulator', 'OUT n': 'Output the value n', 'ADD a': 'Add the value at memory address a to the accumulator',
             'SUB a': 'Subtract the value at memory address a from the accumulator', 'JGZ label': 'Jump to label if the accumulator is greater than zero', 'JZE label': 'Jump to label if the accumulator is zero',
             'JLZ label': 'Jump to label if the accumulator is less than zero', 'JMP label': 'Jump to label'},
    # 2026 style: general purpose registers
    'reg': {'IN Rx': 'Input a value into register Rx', 'OUT Rx': 'Output the value in register Rx', 'MOV Rx, n': 'Put the value n into register Rx',
            'ADD Rx, Ry': 'Add the value in register Ry to register Rx', 'INC Rx': 'Add 1 to register Rx', 'DEC Rx': 'Subtract 1 from register Rx',
            'CMP Rx, n': 'Compare register Rx with the value n', 'JLT label': 'Jump to label if the last comparison was less than', 'JGE label': 'Jump to label if the last comparison was greater than or equal',
            'JEQ label': 'Jump to label if the last comparison was equal', 'JMP label': 'Jump to label', 'HLT': 'Stop the program'},
}

def parse(lines):
    prog, labels = [], {}
    for ln in lines:
        ln = ln.split(';')[0].rstrip()
        if not ln.strip(): continue
        lab = None
        if ':' in ln.split()[0]:
            lab, ln = ln.split(':', 1)
            lab = lab.strip()
        parts = ln.split(None, 1)
        if len(parts) and parts[0] not in ('INP', 'OUT', 'STA', 'LDA', 'ADD', 'SUB', 'BRP', 'BRZ', 'BRA', 'HLT', 'DAT', 'IN', 'OUTA', 'JPOS', 'JNEG', 'JZERO', 'JMP', 'JGZ', 'JZE', 'JLZ', 'MOV', 'INC', 'DEC', 'CMP', 'JLT', 'JGE', 'JEQ'):
            lab, parts = parts[0], parts[1].split(None, 1)  # LMC style "label OP x"
        op = parts[0]
        arg = parts[1].strip() if len(parts) > 1 else ''
        if lab: labels[lab] = len(prog)
        prog.append((op, arg))
    return prog, labels

def run(lines, inputs, kind, memory=None, steps=5000, trace=None):
    prog, labels = parse(lines)
    mem = dict(memory or {})
    for i, (op, arg) in enumerate(prog):
        if op == 'DAT':
            name = [k for k, v in labels.items() if v == i][0]
            mem[name] = int(arg) if arg else 0
    acc, pc, out, inp, R, flag = 0, 0, [], list(inputs), {}, 0
    val = lambda a: mem[a] if a in mem else int(a, 16) if kind == 'addr' else int(a)
    last = None
    for _ in range(steps):
        if trace is not None and last and last[0] in ('INP', 'IN', 'LDA', 'ADD', 'SUB', 'MOV', 'INC', 'DEC'):  # note what the last instruction changed
            r = last[1].split(',')[0].strip()
            trace.append('%s = %d' % (r, R[r]) if kind == 'reg' else str(acc))
        if pc >= len(prog): return out
        op, arg = last = prog[pc]; pc += 1
        if op in ('INP', 'IN') and kind != 'reg':
            if not inp: return out
            acc = inp.pop(0)
        elif op == 'IN':
            if not inp: return out
            R[arg] = inp.pop(0)
        elif op == 'OUT' and kind == 'lmc': out.append(acc)
        elif op == 'OUTA': out.append(acc)
        elif op == 'OUT' and kind == 'reg': out.append(R[arg])
        elif op == 'OUT': out.append(int(arg))
        elif op == 'STA': mem[arg] = acc
        elif op == 'LDA': acc = mem[arg]
        elif op == 'ADD' and kind == 'reg':
            a, b = [x.strip() for x in arg.split(',')]; R[a] = R.get(a, 0) + R.get(b, 0)
        elif op == 'ADD': acc += val(arg) if kind != 'imm' else int(arg)
        elif op == 'SUB': acc -= val(arg) if kind != 'imm' else int(arg)
        elif op == 'MOV':
            a, b = [x.strip() for x in arg.split(',')]; R[a] = int(b)
        elif op == 'INC': R[arg] = R.get(arg, 0) + 1
        elif op == 'DEC': R[arg] = R.get(arg, 0) - 1
        elif op == 'CMP':
            a, b = [x.strip() for x in arg.split(',')]; flag = R.get(a, 0) - int(b)
        elif op in ('BRP', 'JZG'):
            if acc >= 0: pc = labels[arg]
        elif op in ('BRZ', 'JZE', 'JZERO'):
            if acc == 0: pc = labels[arg]
        elif op in ('BRA', 'JMP'): pc = labels[arg]
        elif op in ('JPOS', 'JGZ'):
            if acc > 0: pc = labels[arg]
        elif op in ('JNEG', 'JLZ'):
            if acc < 0: pc = labels[arg]
        elif op == 'JLT':
            if flag < 0: pc = labels[arg]
        elif op == 'JGE':
            if flag >= 0: pc = labels[arg]
        elif op == 'JEQ':
            if flag == 0: pc = labels[arg]
        elif op == 'HLT': return out
        elif op == 'DAT': return out
        else: raise ValueError(op)
    return out  # ran out of steps (a loop that runs for ever): the caller checks the outputs so far
