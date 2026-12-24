"""Computer architecture, second set: assembly programs, register traces, performance sums, parallel processing and
banded essays for the February 2027 Component 2 mock. Shapes come from 2019, Oct 2020, Oct 2021, 2023, June 2026
(examiner report) and the specimen. Every model program and every changed or corrected version is run on asm.py with
test inputs, and the trace tables and timings are worked out by the code below."""
from fractions import Fraction as F
import math
from core import svg_tables
from more import S, Set, essay, SYN
from asm import run
from t_arch import set_fig

ASM, CPU, PAR, HW = 'Assembly language', 'Processor and fetch-execute', 'Parallel processing', 'Hardware and storage'
ONLY = '\nThe assembly language commands available are shown in Figure 1. You may not need to use every command.'
g_ = lambda x: '%g' % float(x)

def register(B):
    A = Set(B, 'Computer architecture', 'arch2').add
    def check(kind, model, tests):
        for inp, want in tests:
            got = run(model, inp, kind)
            assert got == want, (model[:4], inp, want, got)
    def program(kind, r, src, why, stem, task, model, tests, rows, *more_parts, algo=None, expl=''):
        check(kind, model, tests)
        q = stem + ('\nThe algorithm is:\n' + '\n'.join(algo) if algo else '') + ONLY
        rows = rows + [['', 'Any working solution is accepted. Model answer: ' + ' / '.join(model)]]
        task = 'Using only the assembly language commands shown, write a program to ' + task
        if more_parts: A(ASM, r, src, why, q, ('a', task, rows), *more_parts, diagram=set_fig(kind), expl=expl)
        else: A(ASM, r, src, why, q + '\n' + task, scheme=rows, diagram=set_fig(kind), expl=expl)

    # ---------------- assembly: programs to write ----------------
    program('imm', 1940, '2020 C2 Q3', 'the 2020 threshold loop with a second limit, so the accumulator has to be corrected before the second test',
        'A greenhouse must be kept between 18 °C and 24 °C. A sensor gives the temperature as a whole number.',
        'control the greenhouse. For each temperature input, the program should output 2 (cool) if it is above 24, 1 (heat) if it is below 18 and 0 if it is from 18 to 24. The program should repeat continuously.',
        ['start: IN', 'SUB 24', 'JPOS hot', 'ADD 6', 'JNEG cold', 'OUT 0', 'JMP start', 'hot: OUT 2', 'JMP start', 'cold: OUT 1', 'JMP start'],
        [([25, 24, 18, 17, 30, 20], [2, 0, 0, 1, 2, 0])],
        S(6, 'IN inside a labelled loop', 'subtracts 24 and uses JPOS to detect a temperature above 24', 'restores or adjusts the accumulator before the second test, for example ADD 6', 'uses JNEG to detect a temperature below 18', 'the correct value (0, 1 or 2) is output in each of the three cases', 'jumps back to the start after every output'),
        expl='After SUB 24 the accumulator holds the temperature minus 24. Adding 6 makes it the temperature minus 18, ready for the second test.')
    program('lmc', 1960, '2023 C2 Q4', 'a running total and a stored price, with a loop that ends on a condition; the 2023 program has only one stored value',
        'A ticket machine is told the price of a ticket, in pence, and then each coin as it is inserted. When enough money has been inserted, the machine outputs the change.',
        'input the price, then input coins until their total is at least the price, and then output the change.',
        ['INP', 'STA price', 'loop INP', 'ADD total', 'STA total', 'SUB price', 'BRP paid', 'BRA loop', 'paid OUT', 'HLT', 'price DAT', 'total DAT 0'],
        [([240, 100, 100, 50], [10]), ([100, 100], [0]), ([30, 20, 5, 50], [45])],
        S(6, 'inputs the price and stores it before the loop', 'inputs a coin inside a labelled loop', 'adds the coin to a running total and stores the new total', 'subtracts the price from the total', 'uses BRP to leave the loop when the total is at least the price, otherwise branches back', 'outputs the change, with HLT and DAT lines for the price and the total (starting at 0)'),
        algo=['input price', 'REPEAT', '    input coin', '    total = total + coin', 'UNTIL total - price >= 0', 'output total - price'])
    program('lmc', 1990, '2026 C2 Q4', 'the rogue value loop of 2026 with a comparison that changes a stored value, so two branches have to be combined',
        'A weather station records the wind speed every hour. At the end of the day the speeds are input one at a time. All of the speeds are greater than 0, and an input of 0 shows that there are no more.',
        'output the highest wind speed that was input.',
        ['loop INP', 'BRZ end', 'STA speed', 'SUB highest', 'BRP new', 'BRA loop', 'new LDA speed', 'STA highest', 'BRA loop', 'end LDA highest', 'OUT', 'HLT', 'speed DAT', 'highest DAT 0'],
        [([12, 31, 8, 27, 0], [31]), ([5, 0], [5]), ([3, 9, 14, 0], [14])],
        S(6, 'inputs each speed inside a labelled loop', 'uses BRZ to leave the loop when 0 is input', 'stores the speed before comparing it', 'subtracts the highest so far and branches on the result', 'replaces the highest with the new speed when it is larger (or equal)', 'outputs the highest after the loop, with HLT and DAT lines (highest starting at 0)'))
    program('lmc', 2020, '2023 C2 Q4', 'division has no command, so the loop has to be designed; two outputs come from different stored values',
        'Eggs are packed in boxes. The number of eggs and the number that fit in a box are input. The processor has no divide instruction.',
        'output the number of full boxes, followed by the number of eggs left over.',
        ['INP', 'STA eggs', 'INP', 'STA box', 'loop LDA eggs', 'SUB box', 'BRP full', 'LDA count', 'OUT', 'LDA eggs', 'OUT', 'HLT', 'full STA eggs', 'LDA count', 'ADD one', 'STA count', 'BRA loop', 'eggs DAT', 'box DAT', 'count DAT 0', 'one DAT 1'],
        [([20, 6], [3, 2]), ([12, 12], [1, 0]), ([5, 6], [0, 5]), ([18, 6], [3, 0])],
        S(6, 'inputs and stores both numbers', 'a loop that subtracts the size of a box from the number of eggs', 'uses BRP so that the loop continues only while there are enough eggs to fill a box', 'stores the reduced number of eggs each time a box is filled', 'adds 1 to a count that starts at 0', 'outputs the count and then the eggs left over, with HLT and suitable DAT lines',
          '!If a negative number is output for the eggs left over, do not award the last mark.'))
    program('lmc', 2020, '2019 C2 Q5', 'the 2019 door lock with a limit on the attempts: two reasons to leave the loop, the harder half of loop design',
        'A keypad controls the door of a laboratory. The correct code is 7395. The door unlocks when 1 is output. If three wrong codes are entered, 0 is output and the program stops.',
        'input codes until the correct code is entered or three wrong codes have been entered, and output 1 or 0.',
        ['loop INP', 'SUB code', 'BRZ open', 'LDA tries', 'SUB one', 'STA tries', 'BRZ locked', 'BRA loop', 'open LDA one', 'OUT', 'HLT', 'locked OUT', 'HLT', 'code DAT 7395', 'tries DAT 3', 'one DAT 1'],
        [([7395], [1]), ([1, 7395], [1]), ([1, 2, 7395], [1]), ([1, 2, 3], [0]), ([9999, 7394, 7396], [0])],
        S(6, 'inputs a code inside a labelled loop', 'subtracts the correct code, held in a DAT location', 'uses BRZ to branch when the code is correct, and outputs 1', 'counts the wrong codes in a memory location', 'leaves the loop when three wrong codes have been entered, and outputs 0', 'returns to the input otherwise, with HLT so that neither ending runs into the other'))
    m = ['MOV N, 0', 'MOV C, 0', 'loop: IN R', 'CMP R, 40', 'JGE next', 'INC C', 'next: INC N', 'CMP N, 5', 'JLT loop', 'OUT C', 'HLT']
    program('reg', 1930, '2026 C2 Q4', 'a counted loop and a condition inside it, using two counters; the 2026 program needs only one test',
        'A mountain rescue team tests the charge of five radio batteries. The charge of each battery, as a percentage, is input. A battery with a charge below 40 must be replaced. The program uses register R for the value input, N for the number of batteries tested and C for the number to be replaced.',
        'input the five values and output the number of batteries that must be replaced.', m,
        [([80, 39, 40, 12, 100], [2]), ([1, 2, 3, 4, 5], [5]), ([40, 41, 42, 43, 44], [0])],
        S(6, 'sets both counters to 0', 'IN R inside a labelled loop', 'compares R with 40 and jumps past the next instruction when it is 40 or more', 'adds 1 to C only when the charge is below 40', 'adds 1 to N every time and repeats exactly five times', 'outputs C once, after the loop'),
        ('b', 'Describe the change needed to test 60 batteries instead of 5, and explain why a loop is better than repeating the instructions for each battery.', S(3, 'change CMP N, 5 to CMP N, 60', 'the instructions are written only once, so the program is much shorter and uses less memory', 'only one line has to be changed, so there is less chance of a mistake')))

    # ---------------- assembly: programs to read ----------------
    dbl = ['INP', 'STA n', 'loop LDA x', 'ADD x', 'STA x', 'OUT', 'LDA n', 'SUB one', 'STA n', 'BRZ end', 'BRA loop', 'end HLT', 'n DAT', 'x DAT 3', 'one DAT 1']
    check('lmc', dbl, [([3], [6, 12, 24]), ([1], [6])])
    alt = [l.replace('x DAT 3', 'x DAT 1') for l in dbl]
    check('lmc', alt, [([4], [2, 4, 8, 16])])
    A(ASM, 1840, '2021 C2 Q3', 'a trace through three passes and then a one line change, the same demands as the 2021 validation routine',
      'The program below uses the commands in Figure 1.',
      ('a', 'The number 3 is input. Complete a trace of the program, giving the values of x and n at the end of each pass of the loop, and the output.', S(4, 'pass 1: x = 6 and n = 2', 'pass 2: x = 12 and n = 1', 'pass 3: x = 24 and n = 0, and the loop ends', 'output: 6, 12, 24')),
      ('b', 'Explain the purpose of the program.', S(2, 'it doubles a starting value of 3 each time', 'and outputs each result, for the number of times that was input', '!Do not accept a line by line description of the instructions.')),
      ('c', 'State the change needed so that an input of 4 gives the output 2, 4, 8, 16.', S(1, 'change x DAT 3 to x DAT 1')),
      ('d', 'Explain what would happen if 0 was input.', S(2, 'n becomes -1 on the first pass, so it is not 0 when BRZ is reached', 'n keeps decreasing and does not reach 0, so the loop does not end as intended')),
      code=dbl, diagram=set_fig('lmc'))
    assert len(run(dbl, [0], 'lmc', steps=300)) > 20
    bug = ['INP', 'STA a', 'INP', 'STA b', 'SUB a', 'BRZ show', 'LDA a', 'SUB b', 'show OUT', 'HLT', 'a DAT', 'b DAT']
    fix = [l.replace('BRZ show', 'BRP show') for l in bug]
    check('lmc', bug, [([9, 4], [5]), ([4, 9], [-5]), ([6, 6], [0])]); check('lmc', fix, [([9, 4], [5]), ([4, 9], [5]), ([6, 6], [0])])
    A(ASM, 1860, '2023 C2 Q4', 'the learner must find which inputs fail before the fault can be explained; the correction itself is one command',
      'The program below should input two numbers and output the difference between them as a positive number or zero. For example, inputs of 4 and 9, or 9 and 4, should both give 5. The commands are described in Figure 1.',
      ('a', 'State the output of the program for each of these pairs of inputs:\n- 9 then 4\n- 4 then 9\n- 6 then 6.', S(3, '9 then 4: 5', '4 then 9: -5', '6 then 6: 0')),
      ('b', 'Explain the error in the program.', S(2, 'BRZ branches only when the difference is zero, so when the second number is larger the program does not branch', 'it goes on to calculate a - b, which is negative, and outputs that')),
      ('c', 'Write the corrected instruction.', S(1, 'BRP show in place of BRZ show')),
      ('d', 'The programmer tested the program with only one pair of numbers and thought that it was correct. Suggest which kind of pair was used, and state what should have been done.', S(2, 'a pair in which the first number is larger, or two equal numbers', 'test every case: first larger, second larger and both equal')),
      code=bug, diagram=set_fig('lmc'))

    # ---------------- processor ----------------
    A(CPU, 1840, '2019 C2 Q1', 'the 2019 fetch and execute with an arithmetic step; the 2019 report says the buses were the marks lost',
      'A processor has the registers PC, MAR, MDR, CIR and an accumulator. The next instruction, stored at address 01A4, adds the value stored at address 03F0 to the accumulator.',
      ('a', 'Describe how the instruction is fetched. You should refer to the registers and buses used.', S(4, 'the address 01A4 is copied from the PC to the MAR', 'it is sent along the address bus and a read signal is sent on the control bus', 'the instruction is returned along the data bus to the MDR', 'it is copied to the CIR',
        'the PC is increased so that it points to the next instruction')),
      ('b', 'Describe how the instruction is decoded and executed.', S(4, 'the control unit decodes the instruction held in the CIR', 'the address 03F0 is copied to the MAR and sent along the address bus', 'the value at that address is returned along the data bus to the MDR', 'the ALU adds the value in the MDR to the value in the accumulator, and the result is stored in the accumulator')),
      expl='The MAR and MDR are used twice: once for the instruction and once for the data.')
    mem = {50: ('LDA', 70), 51: ('ADD', 71), 52: ('STA', 72)}; data = {70: 14, 71: 9, 72: 0}
    acc, tr = 0, []
    for pc in (50, 51, 52):
        op, a = mem[pc]
        if op == 'LDA': acc = data[a]; mdr = data[a]
        elif op == 'ADD': mdr = data[a]; acc += mdr
        else: mdr = acc; data[a] = acc
        tr.append((pc + 1, '%s %d' % (op, a), a, mdr, acc))
    assert tr == [(51, 'LDA 70', 70, 14, 14), (52, 'ADD 71', 71, 9, 23), (53, 'STA 72', 72, 23, 23)] and data[72] == 23
    A(CPU, 1900, '2021 C2 Q3', 'the register roles of 2021 have to be used, not recalled: five registers followed through three instructions',
      'Part of the main memory of a computer is shown in Figure 1. LDA loads the value at an address into the accumulator, ADD adds the value at an address to the accumulator, and STA stores the accumulator at an address. The PC contains 50. It is increased by 1 during each fetch.',
      ('a', 'State the contents of the PC, CIR, MAR, MDR and accumulator when each of the three instructions has been executed.', S(6,
        *[x for pc, cir, mar, md, ac in tr for x in ('CIR %s, PC %d' % (cir, pc), 'MAR %d, MDR %d, accumulator %d' % (mar, md, ac))])),
      ('b', 'State which memory location has changed, and its new contents.', S(1, 'address 72 now contains %d' % data[72])),
      ('c', 'Explain why the MAR contains 70 at the end of the first instruction, although it contained 50 during the fetch.', S(2, 'during the fetch the MAR holds the address of the instruction (50)', 'during execution it is reused to hold the address of the data that the instruction needs (70)')),
      diagram=svg_tables([('Main memory', ['Address', 'Contents'], [[str(k), '%s %d' % v] for k, v in mem.items()] + [['70', '14'], ['71', '9'], ['72', '0']])]))
    ins, st = 6, 3
    assert ins * st == 18 and st + ins - 1 == 8
    A(CPU, 1880, '2021 C2 Q7', 'pipelining has not been examined on the papers held; the table is easy, the wasted work after a branch is not',
      'A processor deals with an instruction in three stages: fetch, decode and execute. Each stage takes one clock cycle. A second processor uses pipelining, so it can fetch one instruction while decoding another and executing a third.',
      ('a', 'Calculate the number of clock cycles each processor needs to complete six instructions, if there are no branches.', S(3, 'without pipelining: 6 x 3 = 18 cycles', 'with pipelining: the first instruction is complete after 3 cycles', 'and one more is completed in each cycle after that: 3 + 5 = 8 cycles')),
      ('b', 'Explain why pipelining gives less benefit in a program that contains many branch instructions.', S(3, 'the processor has already fetched and decoded the instructions that follow the branch', 'if the branch is taken, these are the wrong instructions and must be discarded (the pipeline is flushed)', 'the pipeline then has to be filled again, which wastes clock cycles')),
      ('c', 'State one other situation in which an instruction in the pipeline has to wait.', S(1, 'it needs the result of an instruction that has not been completed', 'data has to be fetched from slow main memory')))
    hit, miss, p1, p2 = 4, 60, F(95, 100), F(80, 100)
    av = lambda p: p * hit + (1 - p) * miss
    assert av(p1) == F(34, 5) and av(p2) == F(76, 5)
    A(CPU, 1820, '2020 C2 Q8', 'a weighted average done by hand like the 2020 timing question, then the reason a loop benefits',
      'Reading a value takes %d nanoseconds (ns) if it is in the cache and %d ns if it has to be read from main memory.' % (hit, miss),
      ('a', 'When program P runs, 95%% of the values needed are found in the cache. For program Q the figure is 80%%. Calculate the average time taken to read a value for each program.'.replace('%%', '%'), S(4,
        'P: 0.95 x %d + 0.05 x %d' % (hit, miss), '= %s ns' % g_(av(p1)), 'Q: 0.8 x %d + 0.2 x %d' % (hit, miss), '= %s ns' % g_(av(p2)))),
      ('b', 'Program P repeats a short loop many times. Explain why this means that most of its reads use the cache.', S(2, 'the instructions of the loop are copied to the cache the first time they are read', 'and the later repeats read them from the cache, so main memory is not needed')),
      ('c', 'Explain why computers are not built with cache memory in place of all of their main memory.', S(2, 'cache memory is much more expensive for each byte', 'and it takes up more space on the chip, and a very large cache would be slower to search')))
    assert 2 ** 16 == 65536 and 2 ** 20 == 1048576
    A(CPU, 1760, '2019 C2 Q1', 'powers of two applied to the buses named in 2019, with the two buses kept apart',
      'A simple processor has an address bus with 16 lines and a data bus with 8 lines. Each memory location holds one byte.',
      ('a', 'Calculate the largest amount of memory that the processor can use, giving your answer in kibibytes (1 KiB = 1,024 bytes).', S(2, '2^16 = 65,536 locations', '65,536 / 1,024 = 64 KiB')),
      ('b', 'A new version must be able to use 1 MiB (1,048,576 bytes). State the number of address lines needed.', S(1, '20, because 2^20 = 1,048,576')),
      ('c', 'The new version also has a data bus with 16 lines. Explain how this improves performance.', S(2, 'two bytes can be moved between memory and the processor at once', 'so a 16-bit value or instruction needs one memory access and not two', '!Do not accept "it can use more memory": that depends on the address bus.')),
      ('d', 'Explain why the address bus carries signals in only one direction but the data bus carries them in both.', S(2, 'only the processor sends addresses, to select a location in memory or a device', 'data is read from memory into the processor and written from the processor to memory')))
    A(CPU, 1760, '2021 C2 Q7', 'a table of figures to weigh for two users, as in the 2021 discussion; the fastest looking processor is not right for both',
      'A company is choosing processors for two computers. One will run an accounts program that can use only a single core. The other will be used to convert many video files at the same time. The processors available are shown in Figure 1.',
      ('a', 'Recommend a processor for the accounts computer, justifying your choice.', S(3, 'processor X', 'the program uses one core, so the clock speed of that core matters most', 'the extra cores of Y would be idle while this program runs')),
      ('b', 'Recommend a processor for the video computer, justifying your choice.', S(3, 'processor Y', 'the files can be converted separately, so one can be given to each core', 'sixteen cores working at once will finish sooner than four, even though each is slower')),
      ('c', 'Explain the benefit of the larger cache in processor Y for the video computer.', S(2, 'each core needs its own instructions and data', 'so a larger cache reduces the number of times that the cores have to wait for main memory')),
      diagram=svg_tables([('Processors', ['Processor', 'Cores', 'Clock speed (GHz)', 'Cache (MB)'], [['X', '4', '5.2', '16'], ['Y', '16', '3.4', '64']])]))

    # ---------------- parallel processing ----------------
    T, s, goal = 60, F(1, 10), 10
    need = (T * (1 - s)) / (goal - T * s); pn = math.ceil(need)
    assert need == F(27, 2) and pn == 14
    A(PAR, 1910, '2020 C2 Q8', 'the 2020 calculation run backwards, then the limit that candidates blamed on the processors instead of the serial part',
      'A program takes 60 minutes to analyse a day\'s sales on one processor. 10% of the program must be run in serial. The rest can be shared equally between processors.',
      ('a', 'Calculate the time taken with 9 processors.', S(2, 'serial part 6 minutes, parallel part 54 / 9 = 6 minutes', 'total 12 minutes')),
      ('b', 'The analysis must be finished in 10 minutes or less. Calculate the smallest number of processors needed. You must show your working.', S(3, 'the parallel part must take no more than 10 - 6 = 4 minutes', '54 / 4 = 13.5', '14 processors, because the number must be rounded up')),
      ('c', 'A manager asks for the analysis to be finished in 5 minutes. Explain why this cannot be done by adding more processors.', S(2, 'the serial part takes 6 minutes however many processors are used', 'so the total can never be less than 6 minutes', '!Do not accept "it would be too expensive".')),
      ('d', 'Suggest how the target of 5 minutes could be reached.', S(1, 'rewrite the program so that less of it has to be run in serial', 'use faster processors, so that the serial part takes less time')))
    f = lambda p: 4 + F(36, p) + F(p, 2)
    assert [f(p) for p in (4, 8, 16)] == [15, F(25, 2), F(57, 4)]
    A(PAR, 1930, '2021 C2 Q7', 'the 2021 table and discussion with a cost for communication, so the best answer is not the most processors',
      'A simulation takes 40 minutes on one processor. 4 minutes of this is serial. The other 36 minutes can be shared equally between processors. Sharing the work and collecting the results adds 0.5 minutes for each processor used.',
      ('a', 'Calculate the total time taken with 4, 8 and 16 processors.', S(3, '4 processors: 4 + 36/4 + 4 x 0.5 = 15 minutes', '8 processors: 4 + 36/8 + 8 x 0.5 = 12.5 minutes', '16 processors: 4 + 36/16 + 16 x 0.5 = 14.25 minutes')),
      ('b', 'Discuss what these results show about using more processors.', S(4, 'going from 4 to 8 processors reduces the time, because the parallel part is shared further', 'going from 8 to 16 increases the time', 'because the extra 4 minutes of communication is more than the 2.25 minutes saved',
        'the serial part of 4 minutes is never reduced', 'so there is a best number of processors, and it depends on the task and not on how many can be afforded')))
    A(PAR, 1840, 'SAM C2 Q5', 'the specimen fragment made longer: the dependencies have to be traced to find how many steps are needed',
      'A program contains these six statements:\n1. a = p + q\n2. b = r * s\n3. c = a * 2\n4. d = b - r\n5. e = c + d\n6. f = p * s\nThe values of p, q, r and s are already known. Each statement takes one time unit.',
      ('a', 'State which statements can be carried out in the first time unit if there are enough processors, giving a reason.', S(2, 'statements 1, 2 and 6', 'because they use only the values p, q, r and s, which are already known')),
      ('b', 'Explain why statement 5 cannot be carried out in the second time unit.', S(2, 'it needs c and d', 'which are themselves calculated in the second time unit, by statements 3 and 4')),
      ('c', 'State the smallest number of time units needed for all six statements, and the smallest number of processors that achieves this.', S(2, '3 time units', '2 processors, for example 1 and 2, then 3 and 4, then 5 and 6')),
      expl='With two processors: statements 1 and 2, then 3 and 4, then 5 and 6. Statement 6 depends on nothing, so it can wait.')
    dep = {1: [], 2: [], 3: [1], 4: [2], 5: [3, 4], 6: []}
    lev = {}
    for k in dep: lev[k] = 1 + max([lev[d] for d in dep[k]] or [0])
    assert max(lev.values()) == 3 and [k for k in lev if lev[k] == 1] == [1, 2, 6] and len(dep) == 6
    A(PAR, 1740, '2020 C2 Q8', 'why a task suits parallel processing, applied both ways as the 2020 film question does for one side',
      'A laboratory has 5,000 microscope pictures. Software counts the cells in each one. When all of the pictures have been processed, a report is produced that puts the results in order and calculates the average.',
      ('a', 'Explain why counting the cells is well suited to parallel processing.', S(3, 'the same process is carried out on every picture', 'the result for one picture does not depend on any other', 'so different pictures can be given to different processors and counted at the same time')),
      ('b', 'Explain why producing the report cannot begin until all of the counting is complete.', S(2, 'the average and the order depend on the results from every picture', 'so this part has to wait and is run in serial')),
      ('c', 'Give two problems that a programmer faces when writing software for parallel processing.', S(2, 'dividing the task into parts that do not depend on each other', 'making processors wait for each other at the right times (synchronisation)', 'stopping two processors from changing the same data at once', 'testing is harder, because errors may appear only when the parts finish in a particular order')))

    # ---------------- hardware ----------------
    A(HW, 1640, '2023 C2 Q1', 'the 3 + 4 shape of the 2023 QR code opener with a different technology',
      'A clothes shop replaces the barcodes on its products with radio frequency identification (RFID) tags.',
      ('a', 'Give three advantages of RFID tags over barcodes for the shop.', S(3, 'a tag does not have to be in view of the reader', 'many tags can be read at the same time, for example a whole basket or rail', 'each item can have its own number, not just one for each type of product', 'a tag can be read at a door, to detect items that have not been paid for', '!Do not accept "it is faster" without a reason.')),
      ('b', 'Describe one disadvantage of RFID tags for the shop.', S(2, 'each tag costs more than printing a barcode', 'which matters when thousands of cheap items need one', 'metal or liquids can block the signal', 'so some items may be missed')),
      ('c', 'Describe two other uses of RFID.', S(4, 'contactless payment', 'a card held near a reader sends the account details', 'identifying pets', 'a chip under the skin holds a number that is linked to the owner\'s details', 'entry to buildings', 'a card or fob is read at the door and checked against a list of people allowed in',
        '#One mark for each use and one for its description, up to a maximum of 4 marks.')))
    A(HW, 1660, '2023 C2 Q1', 'choosing storage for three needs; one mark for the device and one for a reason that fits',
      'A wildlife film company needs storage for three purposes:\n1. inside a small camera fixed to a bird\n2. for 400 TB of old film that must be kept for 20 years but is hardly ever watched\n3. for files that several editors are working on over the company\'s network.',
      ('a', 'Recommend a suitable type of storage for each purpose, justifying each choice.', S(6, 'camera: flash memory, such as a microSD card', 'because it is very small and light, with no moving parts to be affected by movement', 'old film: magnetic tape', 'because it has a very low cost for each terabyte, and slow access does not matter',
        'editing: solid state drives in a file server', 'because large files are read and written quickly, even when several people use them at once', '!Accept other suitable devices with a matching reason. Do not accept "it is good" or "it is reliable" alone.')),
      ('b', 'Explain one risk of keeping the only copy of the old film on tapes in the company\'s office.', S(2, 'a fire, flood or theft could destroy the tapes', 'and the film could not be recovered, so a copy should be kept in another place')))
    A(HW, 1640, '2021 C2 Q3', 'memory types placed in a real device; familiar knowledge with a reason for each',
      'A microwave oven is controlled by an embedded computer that has ROM, RAM and a small amount of flash memory.',
      ('a', 'For each type of memory, suggest one item that would be stored in it, giving a reason.', S(6, 'ROM: the control program', 'because it must be there when the power is switched on and should not be changed by the user', 'RAM: the cooking time remaining', 'because it changes all the time and is not needed after the power is switched off',
        'flash memory: the user\'s saved settings', 'because they can be changed but must be kept when the power is off')),
      ('b', 'State two ways in which an embedded computer differs from a personal computer.', S(2, 'it carries out one fixed task and not many different programs', 'it is built into the device that it controls', 'it needs less memory and processing power, so it is cheaper')))

    # ---------------- banded essays ----------------
    A(PAR, 1970, '2021 C2 Q7', 'the 2021 discussion as a full banded answer; examiners say candidates blame the processors and miss the serial part',
      'A computer manufacturer claims: "Our new model has twice as many processor cores, so it will run your software twice as fast."\nDiscuss this claim.' + SYN,
      scheme=essay(9, 'The best answers explain when the claim could be nearly true, why it is usually false, and what else affects speed.',
        'each core can fetch and execute its own instructions at the same time as the others', 'separate programs can be run on separate cores, so multitasking improves', 'tasks that divide into independent parts, such as rendering frames, could be almost twice as fast', 'many programs are written to use only one core, so they would gain nothing',
        'part of every program has to be run in serial', 'Amdahl\'s law: the serial part limits the speed-up, for example with 50% serial, going from 4 to 8 cores changes the speed-up from 1.6 to only 1.78', 'sharing the work and combining the results takes extra time', 'the cores share main memory and its bus, so they may have to wait for data',
        'the clock speed of each core may be lower, to limit heat', 'the size of the cache, the amount of RAM and the speed of storage may be the real limit', 'a program that waits for the user or for a network is not limited by the processor', 'a conclusion: the claim is only true for software that is almost completely parallel'))
    sp = lambda P, N: 1 / ((1 - P) + P / N)
    assert round(sp(.5, 4), 2) == 1.6 and round(sp(.5, 8), 2) == 1.78
    A(CPU, 1960, '2023 C2 Q12', 'starts from the bottleneck and asks for methods and their limits, the need, method and consequence plan of the 2023 essay',
      'In the Von Neumann architecture, instructions and data are held in the same main memory and reach the processor by the same bus.\nDiscuss the problem that this causes and the ways in which modern computers reduce it.' + SYN,
      scheme=essay(9, 'The best answers explain the bottleneck clearly, link every method to it, and recognise the limits of each method.',
        'an instruction and its data cannot be fetched at the same time, because they share a bus', 'the processor can execute instructions much faster than main memory can supply them', 'so the processor is often idle, waiting for memory: the Von Neumann bottleneck', 'cache memory close to the processor holds instructions and data that are used often',
        'loops benefit most, because the same instructions are read again and again', 'several levels of cache balance speed against size and cost', 'a cache miss still needs main memory, so programs that jump around large amounts of data gain less', 'separate level 1 caches for instructions and data allow both to be read at once, an idea taken from the Harvard architecture',
        'a wider data bus moves more bits in each access', 'pipelining fetches the next instruction while others are decoded and executed', 'a branch can empty the pipeline and waste the work done', 'more registers mean that values stay in the processor and fewer reads are needed', 'more cores increase the demand on the same memory, so they can make the bottleneck worse'))
