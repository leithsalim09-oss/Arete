"""Computer architecture: the 6 mark assembly program every paper has (2019 Q5, Oct 2020 Q3, Oct 2021 Q3(b), 2023 Q4
and the June 2026 register program), program traces, fetch-execute to a hex address (2019 Q1), registers (Oct 2021
Q3(a)), Amdahl's law (Oct 2020 Q8, Oct 2021 Q7), parallel fragments and an XOR register trace (SAM Q2, Q5), and the
hardware describe items. Every model program is run on asm.py with test inputs before it is written in."""
import random
from fractions import Fraction as F
from core import svg_tables, pts, named
from asm import SETS, run

TOPIC = 'Computer architecture'
ASM, CPU, PAR, HW = 'Assembly language', 'Processor and fetch-execute', 'Parallel processing', 'Hardware and storage'

def set_fig(kind):
    return svg_tables([('', ['Command', 'Description'], [[k, v] for k, v in SETS[kind].items()])])

def asm_q(B, kind, stem, task, model, rows, tests, mem=None, src='', algo=None, rating=1940, extra=None):
    for inp, want in tests:
        got = run(model, inp, kind, mem)
        assert got == want, (stem[:40], inp, want, got)
    q = stem + ('\nThe algorithm is:\n' + '\n'.join(algo) if algo else '') + '\nThe assembly language commands available are shown in Figure 1. You may not need to use every command.'
    rows = rows + [['', 'Any working solution is accepted. Model answer: ' + ' / '.join(model)]]
    parts = [('a', 'Using only the assembly language commands shown, write a program to ' + task + '.', rows)] if extra else None
    if extra: parts += extra
    B.add(TOPIC, ASM, q if extra else q + '\nUsing only the assembly language commands shown, write a program to ' + task + '.', scheme=None if extra else rows, parts=parts, source=src, style='exam', rating=rating,
          tpl='asm_' + kind, diagram=set_fig(kind),
          explanation='Turn each line of the algorithm into one or two instructions. Labels mark where a jump lands. Test your program by hand with one value that passes and one that fails.')
    return model

def register(B):
    rng = random.Random(6502)
    # ---------- Oct 2020 Q3 shape: a sensor threshold loop with two outputs (immediate values) ----------
    for thing, limit, unit, hi in [('the humidity in a greenhouse', 85, '%', 'a fan is switched on'), ('the temperature of a vaccine fridge', 8, '°C', 'an alarm sounds'),
                                   ('the water level in a river', 320, 'cm', 'a flood warning light comes on'), ('the noise level in a workshop', 90, 'dB', 'a warning sign lights up'),
                                   ('the carbon dioxide level in a classroom', 1500, 'ppm', 'a ventilation fan starts')]:
        model = ['start: IN', 'SUB %d' % limit, 'JPOS high', 'OUT 0', 'JMP start', 'high: OUT 1', 'JMP start']
        tests = [([limit - 3, limit + 4, limit, limit + 1], [0, 1, 0, 1])]
        rows = [['1', 'IN to read the sensor value'], ['1', 'a label at the start and JMP back to it, so the program loops'], ['1', 'SUB %d' % limit], ['1', 'OUT 0 when the value is %d or below' % limit], ['1', 'OUT 1 (after JPOS) when the value is above %d' % limit], ['1', 'the loop repeats in every case']]
        asm_q(B, 'imm', 'A control system monitors %s. It must not go above %d %s. A sensor value is input continuously; when it is above %d, the system outputs 1 and %s, otherwise it outputs 0.' % (thing, limit, unit, limit, hi),
              'carry out this monitoring', model, rows, tests, src='2020 C2 Q3', algo=['LOOP continuously', '    input the sensor value', '    subtract %d' % limit, '    IF the result is more than zero THEN output 1', '    ELSE output 0', 'END LOOP'], rating=1900)
    # ---------- 2019 Q5 shape: a stored code checked against input until correct ----------
    for thing, addr, code, ok in [('a gym locker', '01B4', 4821, 'the locker opens when 1 is output'), ('a bike shed door', '03C0', 7306, 'the door unlocks when 1 is output'), ('an office alarm panel', '02F8', 1959, 'the alarm is disarmed when -1 is output'),
                                  ('a hotel safe', '0A12', 6044, 'the safe opens when 1 is output')]:
        sig = '-1' if '-1' in ok else '1'
        model = ['loop: IN', 'SUB %s' % addr, 'JZE correct', 'OUT 0', 'JMP loop', 'correct: OUT %s' % sig]
        tests = [([code - 1, code + 7, code], [0, 0, int(sig)]), ([code], [int(sig)])]
        rows = [['1', 'IN with no operand to read the code typed'], ['1', 'SUB %s straight after the input' % addr], ['1', 'a label and JMP forming a loop'], ['1', 'OUT 0 and repeat when the code is wrong'], ['1', 'JZE leaves the loop when the code is correct'], ['1', 'OUT %s when the code is correct' % sig]]
        asm_q(B, 'addr', 'A keypad controls %s. The correct code is stored at main memory address %s. A code is input; if it is wrong, 0 is output and another code is input; %s.' % (thing, addr, ok),
              'check the codes typed in', model, rows, tests, mem={addr: code}, src='2019 C2 Q5', algo=['REPEAT', '    input a code', '    subtract the stored code', '    IF the result is not zero THEN output 0', 'UNTIL the result is zero', 'output %s' % sig], rating=1920)
    # ---------- Oct 2021 Q3(b) shape: range check with DAT, then a change of condition ----------
    for lim, new, what in [(100, 60, 'wind speeds in km/h'), (250, 120, 'weights in grams'), (60, 30, 'minutes'), (500, 200, 'prices in pence')]:
        model = ['loop INP', 'STA num', 'SUB limit', 'BRP bad', 'BRA loop', 'bad LDA num', 'OUT', 'BRA loop', 'limit DAT %d' % lim, 'num DAT']
        tests = [([lim - 1, lim, lim + 5, 3], [lim, lim + 5])]
        rows = [['1', 'INP and STA to keep the original value'], ['1', 'SUB the limit, held in a DAT location (limit DAT %d)' % lim], ['1', 'a label with BRP to the invalid branch (the result is zero or more)'], ['1', 'LDA the original value and OUT it when it is invalid, then loop back']]
        asm_q(B, 'lmc', 'A program requires the input of %s, which must be less than %d. Values of %d or more are invalid.' % (what, lim, lim), 'validate the input data and output the original value if it is invalid', model, rows, tests, src='2021 C2 Q3',
              rating=1860, extra=[('b', 'Describe the changes needed so that the program instead outputs values that are less than %d.' % new, [['1', 'change limit DAT %d to limit DAT %d' % (lim, new)], ['1', 'BRP loop in place of BRP bad, and remove BRA loop, so that a negative result (a value below the limit) falls through to the output']])])
        alt = ['loop INP', 'STA num', 'SUB limit', 'BRP loop', 'LDA num', 'OUT', 'BRA loop', 'limit DAT %d' % new, 'num DAT']
        assert run(alt, [new - 1, new, 2], 'lmc') == [new - 1, 2]
    # ---------- June 2026 shape: registers, total and count until a negative rogue value ----------
    for thing in ['the number of visitors entering a museum each hour', 'the scores of each player in a quiz', 'the litres of fuel sold in each sale', 'the minutes of each phone call']:
        model = ['MOV T, 0', 'MOV C, 0', 'loop: IN R', 'CMP R, 0', 'JLT done', 'ADD T, R', 'INC C', 'JMP loop', 'done: OUT T', 'OUT C', 'HLT']
        tests = [([5, 7, 2, -1], [14, 3]), ([-4], [0, 0])]
        rows = [['1', 'set the total T and the count C to 0 (MOV)'], ['1', 'IN R inside a labelled loop'], ['1', 'CMP R, 0 and JLT to leave the loop on a negative (rogue) value'], ['1', 'ADD T, R to add the value to the total'], ['1', 'INC C to count the value, and JMP back to the loop'], ['1', 'OUT T and OUT C after the loop, then HLT']]
        asm_q(B, 'reg', 'A program reads %s. A negative value is a rogue value that ends the input; it is not part of the data. The program uses registers R (the value input), T (the total) and C (the count).' % thing,
              'output the total and the number of values input', model, rows, tests, src='2026 C2 Q4', rating=1940)
    for lim in [50, 18, 75]:
        model = ['MOV C, 0', 'loop: IN R', 'CMP R, 0', 'JEQ done', 'CMP R, %d' % lim, 'JLT loop', 'INC C', 'JMP loop', 'done: OUT C', 'HLT']
        assert run(model, [lim, lim - 1, lim + 3, 0], 'reg') == [2]
        rows = [['1', 'MOV C, 0 to start the count'], ['1', 'IN R inside a labelled loop'], ['1', 'CMP R, 0 and JEQ to leave the loop when 0 is input'], ['1', 'CMP R, %d and JLT back to the loop for smaller values' % lim], ['1', 'INC C for values of %d or more, then JMP back' % lim], ['1', 'OUT C after the loop']]
        asm_q(B, 'reg', 'A program counts how many of the values input are %d or more. Input ends when 0 is entered. Register R holds the value input and register C holds the count.' % lim, 'output the count', model, rows, [([lim, 1, lim + 1, 0], [2])], src='2026 C2 Q4', rating=1960)
    # ---------- LMC programs: countdown, larger of two, multiply by repeated addition (2023 instruction set) ----------
    model = ['INP', 'loop OUT', 'SUB one', 'BRZ end', 'BRA loop', 'end HLT', 'one DAT 1']
    asm_q(B, 'lmc', 'A launch display counts down from a number that is input.', 'input a whole number n, greater than 0, and output n, n - 1, n - 2 and so on down to 1', model,
          [['1', 'INP the starting number'], ['1', 'a loop label before the OUT'], ['1', 'SUB one, using a DAT location holding 1'], ['1', 'BRZ to leave the loop after 1 has been output'], ['1', 'BRA back to the loop'], ['1', 'HLT at the end, with one DAT 1']], [([4], [4, 3, 2, 1]), ([1], [1])], src='2023 C2 Q4', rating=1900)
    model = ['INP', 'STA a', 'INP', 'STA b', 'SUB a', 'BRP bbig', 'LDA a', 'OUT', 'HLT', 'bbig LDA b', 'OUT', 'HLT', 'a DAT', 'b DAT']
    asm_q(B, 'lmc', 'Two different whole numbers are input to a program.', 'output the larger of the two numbers', model,
          [['1', 'INP and STA the first number'], ['1', 'INP and STA the second number'], ['1', 'SUB one from the other'], ['1', 'BRP to choose which is larger'], ['1', 'LDA and OUT the correct number on each branch'], ['1', 'HLT and DAT locations for both numbers']], [([3, 9], [9]), ([12, 5], [12])], src='2023 C2 Q4', rating=1900)
    model = ['INP', 'STA a', 'INP', 'STA b', 'loop LDA b', 'BRZ end', 'SUB one', 'STA b', 'LDA total', 'ADD a', 'STA total', 'BRA loop', 'end LDA total', 'OUT', 'HLT', 'a DAT', 'b DAT', 'total DAT 0', 'one DAT 1']
    asm_q(B, 'lmc', 'The processor in a simple device has no multiply instruction, so multiplication is done by repeated addition.', 'input two whole numbers, a and b, and output a x b', model,
          [['1', 'INP and STA both numbers'], ['1', 'a loop that runs b times, using a counter'], ['1', 'BRZ to leave the loop when the counter reaches 0'], ['1', 'SUB one from the counter and STA it each time'], ['1', 'ADD a to a running total held in a DAT location starting at 0'], ['1', 'LDA and OUT the total after the loop, then HLT']], [([3, 4], [12]), ([7, 0], [0]), ([1, 5], [5])], src='2023 C2 Q4', rating=2000)
    # ---------- traces: state the output (skill) ----------
    progs = [('imm', ['start: IN', 'SUB 40', 'JPOS high', 'OUT 0', 'JMP start', 'high: OUT 1', 'JMP start'], [[35, 41, 40]]),
             ('lmc', ['INP', 'loop OUT', 'SUB two', 'BRP loop', 'HLT', 'two DAT 2'], [[7], [6]]),
             ('reg', ['MOV T, 0', 'loop: IN R', 'CMP R, 0', 'JLT done', 'ADD T, R', 'JMP loop', 'done: OUT T', 'HLT'], [[4, 9, 3, -2], [10, -1]]),
             ('lmc', ['INP', 'STA a', 'INP', 'SUB a', 'BRP yes', 'LDA a', 'OUT', 'HLT', 'yes ADD a', 'OUT', 'HLT', 'a DAT'], [[8, 3], [2, 11]]),
             ('reg', ['MOV C, 0', 'loop: IN R', 'CMP R, 0', 'JEQ done', 'CMP R, 10', 'JGE loop', 'INC C', 'JMP loop', 'done: OUT C', 'HLT'], [[4, 12, 9, 10, 0]])]
    for kind, prog, inputs in progs:
        for inp in inputs:
            steps = []
            out = run(prog, inp, kind, trace=steps)
            many = len(inp) > 1
            B.add(TOPIC, ASM, 'The program below is written using the commands in Figure 1.\nTrace the program and state its output when the input%s %s.' % ('s, in order, are' if many else ' is', ', '.join(map(str, inp))), code=prog,
                  scheme=[['1', 'trace, showing %s each time it changes: %s' % ('each register' if kind == 'reg' else 'the accumulator', ', '.join(steps))], ['1', 'output: %s' % ', '.join(map(str, out))]], style='skill', rating=1720, tpl='asm_trace_' + kind, diagram=set_fig(kind))
    # ---------- 2019 Q1 shape: fetch, then execute a move between a register and a hex address ----------
    for i in range(6):
        reg, addr = rng.choice('RST'), '%04X' % rng.randint(0x0100, 0x0FFF)
        store = i % 2 == 0
        act = 'the numerical value in register %s is stored at main memory address %s' % (reg, addr) if store else 'the value at main memory address %s is loaded into register %s' % (addr, reg)
        ex = [['1', 'the instruction in the CIR is decoded by the control unit'], ['1', 'the address %s is copied to the MAR and sent on the address bus' % addr]]
        ex.append(['1', 'the value in %s is copied to the MDR and sent along the data bus to %s' % (reg, addr)] if store else ['1', 'the value at %s comes back along the data bus into the MDR, then is copied to %s' % (addr, reg)])
        B.add(TOPIC, CPU, 'A processor contains the registers PC, CIR, MAR, MDR and general purpose registers R, S and T. It is connected to main memory by the address bus and the data bus. Explain how the control unit will:', parts=[
            ('a', 'Fetch the next program instruction.', pts(['the address in the PC is copied to the MAR and sent on the address bus', 'the instruction comes back on the data bus into the MDR and is copied to the CIR', 'the PC is incremented to point to the next instruction'], 2)),
            ('b', 'Execute the instruction, which requires that %s.' % act, ex)], source='2019 C2 Q1', style='exam', rating=1760, tpl='arch_fde')
    # ---------- SAM Q2(b) shape: an XOR register trace ----------
    for i in range(4):
        d1, d2 = rng.getrandbits(16), rng.getrandbits(16)
        f = lambda v: ' '.join(format(v, '016b')[j:j + 4] for j in range(0, 16, 4))
        B.add(TOPIC, CPU, 'A processor runs the following instructions. LOAD r,d copies the value at address d into register r; XORR a,b sets register a to register a XOR register b; STOR r,d copies register r to address d.\nd1 holds %s and d2 holds %s.' % (f(d1), f(d2)),
              code=['LOAD 1,d1', 'LOAD 2,d2', 'XORR 1,2', 'STOR 1,d3', 'XORR 1,2'], scheme=[['1', 'register 1 = %s (d1) and register 2 = %s (d2) after the loads' % (f(d1), f(d2))], ['1', 'after the first XORR, register 1 = %s' % f(d1 ^ d2)], ['1', 'this value is stored in d3'], ['1', 'after the second XORR, register 1 = %s, the original value of d1' % f(d1)]],
              source='SAM C2 Q2', style='exam', rating=1760, tpl='arch_xor', explanation='XOR with the same value twice gives back the original, which is why XOR is used in simple encryption.')
    # ---------- Amdahl (Oct 2020 Q8) and a speed-up table (Oct 2021 Q7) ----------
    for i in range(6):
        T, s, p = rng.choice([(20, F(1, 10), 6), (30, F(1, 5), 4), (40, F(1, 4), 5), (24, F(1, 4), 6), (50, F(1, 10), 9), (36, F(1, 4), 9)])
        ser, par = T * s, T * (1 - s) / p
        B.add(TOPIC, PAR, 'A film studio renders each frame of an animation on a computer. One frame takes %d minutes on a single processor. %d%% of the work must be done in serial; the rest can be shared equally between processors.\nCalculate how long one frame takes on %d processors. Show your working.' % (T, int(s * 100), p),
              scheme=[['1', 'serial part %s minutes and parallel part %s / %d = %s minutes' % ('%g' % float(ser), '%g' % float(T - ser), p, ('%g' % float(par)))], ['1', 'total %s minutes' % ('%g' % float(ser + par))]], source='2020 C2 Q8', style='exam', rating=1720, tpl='arch_amdahl',
              explanation='Amdahl: time = T x (serial fraction + parallel fraction / processors). The serial part never gets faster, which limits the speed-up.')
    for Ps, Ns in [((0.6, 0.95), (4, 16, 256)), ((0.75, 0.9), (8, 64, 1024)), ((0.5, 0.8), (2, 32, 512))]:
        sp = lambda P, N: 1 / ((1 - P) + P / N)
        cells = [[str(N)] + ['%.2f' % sp(P, N) for P in Ps] for N in Ns]
        gaps = [(1, 1), (2, 2)]
        shown = [row[:] for row in cells]
        for r_, c_ in gaps: shown[r_][c_] = '?'
        B.add(TOPIC, PAR, 'The speed-up of a program on N processors, where P is the fraction of the program that can run in parallel, is given by:\nspeed-up = 1 / ((1 - P) + P / N)\nFigure 1 shows the speed-up for some values of N and P.', diagram=svg_tables([('', ['N', 'P = %g' % Ps[0], 'P = %g' % Ps[1]], shown)]), parts=[
            ('a', 'Calculate the two missing values, to 2 decimal places.', [['1', 'N = %d, P = %g: %s' % (Ns[1], Ps[0], cells[1][1])], ['1', 'N = %d, P = %g: %s' % (Ns[2], Ps[1], cells[2][2])]]),
            ('b', 'Discuss what the table shows about adding more processors.', pts(['when P = %g the speed-up hardly grows beyond a few processors, because the serial part limits it' % Ps[0], 'the speed-up can never be more than 1 / (1 - P): %g for P = %g and %g for P = %g' % (round(1 / (1 - Ps[0]), 2), Ps[0], round(1 / (1 - Ps[1]), 2), Ps[1]), 'a higher P gives a much bigger speed-up', 'so how much of the software can run in parallel matters more than the number of processors'], 4))],
            source='2021 C2 Q7', style='exam', rating=1820, tpl='arch_speedup')
    D = []
    def d(sub, q, rows=None, parts=None, src='', r=1640, style='exam'): D.append((sub, q, rows, parts, src, r, style))
    d(CPU, 'Describe the role of three registers used during the fetch-decode-execute cycle.', named(['PC (program counter): holds the address of the next instruction to be fetched', 'MAR (memory address register): holds the address of the memory location to be read or written', 'MDR (memory data register): holds the data or instruction just read from memory, or about to be written', 'CIR (current instruction register): holds the instruction currently being decoded and executed', 'accumulator: holds the result of calculations in the ALU', 'status register: holds flags such as carry, zero or overflow'], 6, note='One mark for each register named and one for its role, up to a maximum of 6 marks.'), src='2021 C2 Q3', r=1640)
    d(CPU, 'Describe the Von Neumann architecture and explain what is meant by the Von Neumann bottleneck.', pts(['a single processor with a control unit, ALU and registers', 'one main memory holds both program instructions and data', 'instructions are fetched and executed one at a time in sequence', 'instructions and data share the same bus, so they cannot be fetched at the same time', 'so the processor often waits for memory: the bottleneck'], 4), src='2019 C2 Q1', r=1660)
    d(CPU, 'Compare the Von Neumann and Harvard architectures.', pts(['Von Neumann: instructions and data share one memory and one bus', 'Harvard: separate memories and buses for instructions and data', 'so Harvard can fetch an instruction and data at the same time, which is faster', 'Harvard is used in embedded systems and digital signal processors; Von Neumann in general purpose computers'], 4), src='2019 C2 Q1', r=1700)
    d(CPU, 'Explain the purpose of cache memory and why there are several levels of cache.', pts(['a small amount of very fast memory between the processor and main memory', 'it holds frequently used instructions and data, so they do not have to be fetched from slower RAM', 'level 1 is the smallest and fastest, on the core itself', 'level 2 and level 3 are larger but slower, and level 3 may be shared between cores', 'when the data is not in any cache (a miss) it is fetched from RAM'], 4), src='2021 C2 Q3', r=1640)
    d(CPU, 'Explain how each of the following affects the performance of a processor: clock speed, number of cores, and cache size.', parts=[
        ('a', 'clock speed', [['1', 'the number of cycles per second; a faster clock runs more instructions per second']]),
        ('b', 'number of cores', [['1', 'each core can run its own instructions at the same time'], ['1', 'but only if the software is written to use several cores (it must be parallel)']]),
        ('c', 'cache size', [['1', 'a larger cache holds more instructions and data, so the processor waits for RAM less often']])], src='2021 C2 Q3', r=1600)
    d(CPU, 'Explain the effect of increasing the word size of a processor from 32 bits to 64 bits.', pts(['more bits are processed in one operation, so some calculations take fewer instructions', 'larger integers and more precise numbers can be handled directly', 'a wider address can reach far more memory (over 4 GB)', 'but programs and data may take more memory'], 3), src='2021 C2 Q3', r=1660)
    d(CPU, 'Describe the role of the address bus, the data bus and the control bus.', parts=[
        ('a', 'address bus', [['1', 'carries the address of the memory location or device to be read or written, one way from the processor']]),
        ('b', 'data bus', [['1', 'carries data and instructions in both directions between the processor, memory and devices']]),
        ('c', 'control bus', [['1', 'carries control signals such as read, write, clock and interrupt requests']])], src='2019 C2 Q1', r=1560, style='skill')
    d(CPU, 'Explain why increasing the width of the address bus allows more memory to be used.', [['1', 'each extra line doubles the number of addresses that can be sent'], ['1', 'n lines can address 2^n locations, so a 32 line bus can address about 4 billion']], src='2019 C2 Q1', r=1600, style='skill')
    d(PAR, 'The following statements are part of a program:\na = b * c\nd = a * e\nf = a + d\nExplain why these statements cannot be run in parallel, and rewrite them as three statements that could be.', [['1', 'each statement needs the result of the one before (a, then d), so they must run in order'], ['1', 'two statements that do not depend on each other, for example a = b * c and d = b * e'], ['1', 'a third that uses neither result, for example f = b + g']], src='SAM C2 Q5', r=1720)
    d(PAR, 'Explain what is meant by parallel processing and describe two types of task suited to it.', pts(['several processors (or cores) work on parts of a task at the same time', 'the task must be split into parts that do not depend on each other', 'suited: rendering the frames or pixels of graphics', 'suited: weather forecasting, where each part of the grid is calculated separately', 'suited: searching or sorting very large data sets', 'not suited: tasks where each step needs the result of the last'], 4), src='2020 C2 Q8', r=1640)
    d(PAR, 'A company is choosing between a processor with 4 fast cores and one with 16 slower cores. Explain the factors it should consider.', pts(['how much of its software can run in parallel', 'software that is mostly serial will run faster on fewer, faster cores', 'heavily parallel work, such as video rendering, benefits from more cores', 'more cores need more power and produce more heat, and cost more', 'Amdahl\'s law: the serial part limits the speed-up'], 4), src='2021 C2 Q7', r=1720)
    d(HW, 'A QR code can be used to input a web address. Describe two other uses of QR codes, and give three advantages of QR codes over barcodes.', parts=[
        ('a', 'Describe two other uses of QR codes.', named(['paying for goods: the code opens a payment page with the seller and the amount filled in', 'sharing contact details: the code adds a name, number and email address to a phone without typing', 'joining a Wi-Fi network: the code holds the network name and password', 'tickets and boarding passes: the code holds the booking and is scanned at the gate'], 4, note='One mark for each use and one for its description, up to a maximum of 4 marks.')),
        ('b', 'Give three advantages of QR codes over barcodes.', pts(['hold much more data in less space', 'can be read from any angle', 'built in error correction, so a damaged code can still be read', 'can be read by any smartphone camera'], 3))], src='2023 C2 Q1', r=1580)
    d(HW, 'A hospital is introducing a voice recognition system for doctors to dictate notes.\nDescribe the advantages and disadvantages of voice input in this situation.', pts(['doctors can keep their hands free, for example while examining a patient', 'faster than typing for most people', 'no keyboard to clean, reducing infection risk', 'medical words or accents may be misrecognised, so notes must be checked', 'background noise on a ward reduces accuracy', 'patients nearby may overhear confidential information'], 4), src='2023 C2 Q1', r=1600)
    d(HW, 'Compare magnetic hard disk drives and solid state drives for storing a laptop\'s operating system and files.', pts(['an SSD has no moving parts, so it is more robust if the laptop is dropped', 'an SSD has much faster access, so the laptop starts and loads programs faster', 'an SSD uses less power, so the battery lasts longer', 'a hard disk is cheaper per gigabyte, so more capacity for the same price', 'SSD cells wear out after many writes, though this rarely matters in practice'], 4), src='2023 C2 Q1', r=1600)
    d(HW, 'A television company keeps old programmes on magnetic tape. Explain why magnetic tape is suitable for this archive but not for the files its editors are working on.', [['1', 'suitable: tape holds very large amounts of data at a very low cost per terabyte, and the archive is rarely read'], ['1', 'not suitable: tape has serial access, so it must be wound to the right place, which is far too slow for files in use']], src='2023 C2 Q1', r=1640, style='skill')
    d(HW, 'Explain the difference between RAM and ROM, and give one use of each.', pts(['RAM can be read and written; ROM can only be read', 'RAM is volatile: its contents are lost when the power is off; ROM is non-volatile', 'RAM use: holding programs and data in use', 'ROM use: holding the start up (boot) instructions'], 4), src='2021 C2 Q1', r=1520)
    d(HW, 'Name two types of volatile memory and state where each is used.', pts(['RAM (main memory): holds the programs and data currently in use', 'cache: holds frequently used instructions and data next to the processor', 'registers: hold the values the processor is working on'], 2), src='2021 C2 Q1', r=1520, style='skill')
    d(HW, 'Explain how fragmentation occurs on a magnetic hard disk and why it slows the computer down.', [['1', 'as files are deleted, gaps are left; new files are split into parts to fill the gaps'], ['1', 'so the read head must move to several places to read one file, which takes longer']], src='2021 C2 Q5', r=1580, style='skill')
    d(HW, 'A warehouse can track its parcels with printed barcodes or with radio frequency identification (RFID) tags. Compare the two methods.', pts(['a barcode must be in the line of sight of the scanner, but an RFID tag can be read through packaging', 'barcodes are scanned one at a time, but many RFID tags can be read at once', 'a printed barcode costs almost nothing, but each RFID tag has a chip and an aerial and costs more', 'a barcode only holds a short code, but an RFID tag can hold more data and some can be rewritten', 'a barcode cannot be read if it is torn or dirty, but tags can be affected by metal and other radio signals'], 4), src='2023 C2 Q1', r=1560)
    d(HW, 'Describe how an optical disc stores data and give one use of optical storage today.', [['1', 'data is stored as pits and lands on a spiral track, read by a laser'], ['1', 'the reflection changes at the edge of a pit, read as a 1'], ['1', 'use: distributing films or games, or long term archives']], src='2023 C2 Q1', r=1560, style='skill')
    for i, (sub, q, rows, parts, src, r, style) in enumerate(D):
        B.add(TOPIC, sub, q, scheme=rows, parts=parts, source=src if style == 'exam' else '', style=style, rating=r, tpl='arch_d%d' % i)
