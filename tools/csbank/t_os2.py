"""Operating systems, second set: applied, multi-part questions and banded essays for the February 2027 Component 2 mock.
Shapes come from 2019, Oct 2020, Oct 2021, 2023, June 2026 (examiner report) and the specimen. Schedules, interrupt
timelines and partition sums are worked out by the code below, not typed."""
from collections import deque
from core import svg_tables
from more import S, Set, essay, SYN

SCHED, MEM, INT, MODES, ROLE, APPS = 'Scheduling and processes', 'Memory management', 'Interrupts', 'Modes of operation', 'Purpose and utilities', 'Applications'

def round_robin(jobs, slice_):
    """[(name, time needed)] all ready at time 0 -> [(name, start, end)], {name: finish time}"""
    q, t, runs, done = deque(jobs), 0, [], {}
    while q:
        n, left = q.popleft()
        use = min(left, slice_)
        runs.append((n, t, t + use)); t += use
        if left > use: q.append((n, left - use))
        else: done[n] = t
    return runs, done

def interrupt_timeline(events):
    """[(name, arrives, priority, length)], a higher priority pre-empts -> [(name, start, end)] until all are serviced"""
    left = {n: l for n, _, _, l in events}
    out, t = [], min(a for _, a, _, _ in events)
    while any(left.values()):
        ready = [(p, n) for n, a, p, _ in events if a <= t and left[n]]
        if not ready: t += 1; continue
        n = max(ready)[1]
        if out and out[-1][0] == n and out[-1][2] == t: out[-1] = (n, out[-1][1], t + 1)
        else: out.append((n, t, t + 1))
        left[n] -= 1; t += 1
    return out

def register(B):
    A = Set(B, 'Operating systems', 'os2').add

    # ---------------- scheduling ----------------
    jobs, sl = [('A', 5), ('B', 2), ('C', 4)], 2
    runs, done = round_robin(jobs, sl)
    fc, t = {}, 0
    for n, k in jobs: t += k; fc[n] = t
    assert max(done.values()) == max(fc.values()) == 11 and done['B'] < fc['B']
    A(SCHED, 1820, '2023 C2 Q5', 'scheduling scored 27% in 2023, and here the method has to be carried out as well as described',
      'Three processes are in the ready queue in the order A, B, C. Process A needs 5 ms of processor time, B needs 2 ms and C needs 4 ms. None of them has to wait for input or output.\nThe operating system uses round robin scheduling with a time slice of 2 ms. The time taken to switch between processes can be ignored.',
      ('a', 'Show the order in which the processes use the processor, giving the start and finish time of each turn.', S(3,
        'A, B and C each run for 2 ms: %s' % ', '.join('%s %d to %d' % r for r in runs[:3]),
        'unfinished processes return to the back of the queue: %s' % ', '.join('%s %d to %d' % r for r in runs[3:5]),
        'A uses only the time it still needs: %s %d to %d' % runs[5])),
      ('b', 'State the time at which process B finishes, and the time at which it would have finished if the processes had been run to completion in the order they arrived.', S(2,
        'round robin: %d ms' % done['B'], 'run to completion: %d ms' % fc['B'])),
      ('c', 'Explain one disadvantage of making the time slice much shorter.', S(2,
        'the processor switches between processes far more often', 'each switch takes time to save and restore registers, so less of the processor\'s time is spent on useful work',
        '!Do not accept "it is slower" without a reason.')),
      expl='A process that finishes early gives up the rest of its slice. Total processor time is 11 ms either way: round robin changes who waits, not how much work there is.')
    A(SCHED, 1760, '2019 C2 Q7', 'the three states are standard knowledge, but every mark here needs them applied to a named process',
      'A radiographer\'s computer has a single processor core. At one moment three programs are open:\n- an image viewer is sharpening an X-ray\n- a word processor is waiting for the radiographer to type\n- a backup program could continue but has not been given the processor.',
      ('a', 'State which of the three basic states each process is in, giving a reason for each answer.', S(6,
        'image viewer: running', 'because its instructions are being executed by the processor now', 'word processor: blocked (waiting)', 'because it cannot continue until an input event, a key press, happens',
        'backup program: ready (runnable)', 'because it has everything it needs except the processor',
        '!One mark for each state and one for each reason. Do not accept "idle" or "paused" for blocked or ready.')),
      ('b', 'The radiographer presses a key. Describe what happens to the state of the word processor from this point until the character appears on the screen.', S(3,
        'the key press raises an interrupt, telling the operating system that the input is complete', 'the word processor moves from blocked to ready and joins the ready queue', 'when the scheduler selects it, it moves to running and displays the character',
        '!Do not award the last two marks if the process goes straight from blocked to running.')),
      expl='The usual lost mark is sending a blocked process straight back to running. It always goes through the ready queue.')
    A(SCHED, 1840, '2023 C2 Q5', 'scheduling facility 27% in 2023; starvation and ageing must be argued from this data centre, not recited',
      'A university runs all of its work on one large shared computer. Payroll and admissions jobs are given high priority. Students\' research jobs are given low priority. During the admissions period in August, some students report that jobs which need only a few minutes of processor time have not started after two days.',
      ('a', 'Explain why these jobs have not started.', S(2, 'the scheduler always chooses a high priority job when one is ready', 'admissions jobs keep arriving, so the low priority research jobs never reach the processor (starvation)',
        '!Do not accept "the computer is too slow" or "the jobs are blocked".')),
      ('b', 'Explain how ageing would solve this problem.', S(2, 'the priority of a job is raised the longer it waits in the queue', 'so a waiting research job eventually has a high enough priority to be selected, even while new admissions jobs arrive')),
      ('c', 'The computing manager suggests removing priorities and using round robin scheduling instead. Discuss this suggestion.', S(4,
        'every job gets a regular share of the processor, so no job is starved', 'short research jobs would finish quickly', 'but urgent payroll or admissions jobs would no longer be favoured and could miss a deadline',
        'with many jobs in the queue each waits a long time between time slices, so every job takes longer to finish', 'more switching between jobs wastes processor time',
        'a reasoned conclusion, for example keep the priorities but add ageing',
        '!If only advantages or only disadvantages are discussed, award a maximum of 3 marks.')))
    A(SCHED, 1660, '2021 C2 Q1', 'two linked definitions with one developed reason, like the 2 + 2 mark opener on the 2021 paper',
      'A small accountancy firm has one powerful computer. Six members of staff use it at the same time, each from their own terminal.',
      ('a', 'Explain the difference between a multi-user and a multi-tasking operating system.', S(2, 'multi-user: several people can use the same computer at the same time, each with their own account and session',
        'multi-tasking: one user can have several programs open and switch between them', '!Both must be described for 2 marks. Do not accept "many users" or "many tasks" alone.')),
      ('b', 'Explain how time slicing makes each member of staff feel that they have the computer to themselves.', S(3, 'the processor gives each user a short, fixed amount of time in turn', 'the turns come round so quickly, many times a second, that the delay is not noticed',
        'the state of each user\'s work is saved at the end of a slice and restored at the start of the next')),
      ('c', 'Suggest one reason why the response becomes slow when all six staff run large reports.', S(1, 'the reports all need a lot of processor time, so each user gets fewer slices and waits longer between them', 'there may not be enough main memory, so the computer has to swap pages to disk')))
    A(SCHED, 1860, '2020 C2 Q1', 'threading has never had its own question; the lost update idea is borrowed from the shared stock record on the 2020 paper and moved inside one program',
      'A photo editing program uses one thread to respond to the user and four threads to apply a filter to different parts of a large image.',
      ('a', 'Explain two benefits of writing the program in this way.', S(4, 'the user interface thread can still respond while the filter runs', 'so the program does not freeze and the user can cancel or carry on working',
        'the four filter threads can run on different cores at the same time', 'so the filter finishes sooner than it would in a single thread', '#One mark for each benefit and one for its explanation.')),
      ('b', 'All four filter threads add 1 to the same variable, rowsDone, each time they finish a row. At the end, rowsDone is sometimes less than the number of rows in the image. Explain how this can happen.', S(3,
        'two threads read the same value of rowsDone before either has written its result', 'each adds 1 to that value and writes it back', 'so the second write replaces the first and one update is lost')),
      ('c', 'Describe how this problem can be prevented.', S(2, 'a thread locks rowsDone before reading it', 'other threads must wait until the new value has been written and the lock released',
        'each thread keeps its own count, and the four counts are added together at the end', '!Accept either method, fully described, for 2 marks.')),
      expl='This is the same idea as two tills updating one stock record: read, change and write must happen as one step.')

    # ---------------- interrupts ----------------
    A(INT, 1720, '2019 C2 Q11', 'the interrupt cycle in order, tied to one event; generic answers lost marks in 2019',
      'A student is watching a video on a laptop when the battery reaches 5% and an interrupt is generated.',
      ('a', 'Describe how the operating system deals with this interrupt.', S(5, 'the processor finishes the current instruction and then checks for interrupts', 'the contents of the registers of the running program are saved, for example on a stack',
        'the source and priority of the interrupt are identified', 'the matching interrupt service routine is loaded and run, which displays the low battery warning', 'the saved register contents are restored',
        'the video program carries on from the instruction it had reached', '!Do not accept "the video program is closed" or "the computer stops".')),
      ('b', 'The video keeps playing while the student is moving the mouse. Name the type of interrupt caused by moving the mouse, and explain why it does not interfere with the video.', S(2,
        'an input/output (hardware) interrupt', 'its service routine is very short, and a buffer of video data already decoded covers the gap')),
      ('c', 'Give one example of a software interrupt that the video program itself could cause.', S(1, 'a request for the operating system to read the next part of the file (a system call)', 'an illegal operation, such as division by zero', 'an attempt to use memory that belongs to another process')))
    ev = [('Printer', 10, 2, 6), ('Disk', 12, 5, 5), ('Keyboard', 15, 3, 3)]
    tl = interrupt_timeline(ev)
    assert [x[0] for x in tl] == ['Printer', 'Disk', 'Keyboard', 'Printer']
    A(INT, 1840, 'SAM C2 Q9', 'the specimen asks for two interrupts in words; three with timings need the full nesting to be followed',
      'A user program is running on a computer when three interrupts arrive. They are shown in Figure 1. A higher number means a higher priority. An interrupt with a higher priority can suspend the service routine of one with a lower priority.',
      ('a', 'Draw a table with the headings Start (ms), End (ms) and Routine running. Complete it to show what the processor is doing from 10 ms until the user program resumes.', S(4,
        *['%s service routine: %d to %d ms' % (n, s, e) + (' (the remaining %d ms)' % (e - s) if i == 3 else '') for i, (n, s, e) in enumerate(tl)])),
      ('b', 'State the time at which the user program resumes.', S(1, '%d ms' % tl[-1][2])),
      ('c', 'Explain why a stack is a suitable data structure for storing the register contents of the suspended routines.', S(2, 'a stack is last in, first out', 'and the routine suspended most recently is the first to be resumed, so its registers are on top')),
      diagram=svg_tables([('Interrupts', ['Interrupt', 'Arrives (ms)', 'Priority', 'Time to service (ms)'], [[n, str(a), str(p), str(l)] for n, a, p, l in ev])]),
      expl='The keyboard interrupt arrives while the disk routine is running. It has to wait for the disk (5) but goes before the rest of the printer routine (2).')
    A(INT, 1680, '2019 C2 Q11', 'a comparison with one developed reason in context, below the 7 mark describe question of 2019',
      'A supermarket self-service checkout has a barcode scanner, a weighing plate and a card reader. The designer must decide whether the processor should poll these devices or whether they should generate interrupts.',
      ('a', 'Describe how the processor would find out that a barcode has been scanned if polling is used.', S(2, 'the processor checks the status of each device in turn, at regular intervals', 'when it reaches the scanner it finds that data is ready and reads it')),
      ('b', 'Explain why interrupts would be a better choice for this checkout.', S(3, 'the devices are idle for most of the time, so most polls would be wasted', 'with interrupts the processor is free for other work, such as updating the display, until a device signals',
        'the device is dealt with as soon as it signals rather than when its turn comes round', 'interrupts can be given priorities, so an urgent device is dealt with first',
        '!Do not accept "interrupts are faster" without a reason.')))

    # ---------------- memory ----------------
    A(MEM, 1930, '2026 C2 Q1', 'virtual memory had a facility of 24% in 2026; full marks need the paging mechanism and the cause of thrashing',
      'A film student\'s laptop has 8 GB of main memory. The student opens a video editor, a web browser with 40 tabs and a music program. Together they need 14 GB.',
      ('a', 'Explain how the operating system is able to run these programs at the same time.', S(5, 'virtual memory is used: an area of secondary storage is treated as an extension of main memory', 'programs and data are divided into fixed size pages',
        'only the pages needed at the moment are held in main memory', 'pages that have not been used recently are written to the swap file on secondary storage', 'a page table records where each page is held',
        'when a page that is not in main memory is needed, an interrupt (page fault) occurs and the page is copied back in', '!Do not accept "virtual memory makes the RAM bigger" or "files are saved to disk".')),
      ('b', 'As more tabs are opened, the laptop becomes extremely slow although the processor is hardly being used. Explain why.', S(3, 'there is too little main memory for the pages in regular use, so pages are swapped in and out almost constantly (thrashing)',
        'secondary storage is much slower to access than main memory', 'processes are blocked while they wait for their pages, so the processor has little to do')),
      ('c', 'Explain why adding more main memory would help more than fitting a faster processor.', S(2, 'more pages can stay in main memory, so far fewer have to be swapped', 'a faster processor would only spend more of its time waiting for pages')),
      expl='Say what is moved (pages), where to (a swap file on secondary storage) and who does it (the operating system). "Uses the hard disk as RAM" is one mark at most.')
    A(MEM, 1850, '2023 C2 Q12', 'memory organisation scored 30% in 2023, and the comparison must keep the two schemes side by side',
      'Two methods an operating system can use to divide a program between areas of main memory are paging and segmentation.',
      ('a', 'Compare paging and segmentation.', S(4, 'pages are all the same fixed size, whereas segments vary in size', 'pages are physical divisions that ignore the structure of the program, whereas segments are logical divisions such as a subroutine or a data area',
        'paging can waste space inside the last page (internal fragmentation), whereas segments fit exactly but leave gaps between them (external fragmentation)', 'any free frame can hold any page, whereas a segment needs a gap at least as big as itself',
        'both let a program be loaded in parts that are not next to each other', '!Each mark needs a statement about both methods.')),
      ('b', 'A program needs a page that is not in main memory. Describe what the operating system does.', S(3, 'an interrupt (page fault) suspends the program', 'the page is found on secondary storage and copied into a free frame in main memory',
        'if there is no free frame, a page that is not being used is swapped out first', 'the page table is updated and the program resumes')))
    parts_, procs = [100, 200, 400], [('P', 90), ('Q', 150), ('R', 260)]
    waste = [a - b for a, (_, b) in zip(parts_, procs)]
    A(MEM, 1820, '2021 C2 Q5', 'the 2021 question asks for the partition types; this one makes the learner find the wasted memory first',
      'A computer has 700 KB of main memory available for user processes. It is divided into three fixed partitions of 100 KB, 200 KB and 400 KB. Process P needs 90 KB, process Q needs 150 KB and process R needs 260 KB. Each process is loaded into the smallest partition that can hold it.',
      ('a', 'Calculate the total amount of memory wasted inside the partitions. Show your working.', S(2, 'P wastes %d KB, Q wastes %d KB and R wastes %d KB' % tuple(waste), 'total %d KB' % sum(waste))),
      ('b', 'State the name given to this type of wasted memory.', S(1, 'internal fragmentation')),
      ('c', 'A fourth process, S, needs 120 KB. Explain why it cannot be loaded even though more than 120 KB is unused.', S(2, 'every partition already holds a process, and a partition can hold only one process', 'the unused memory is split up inside the three partitions and cannot be given to another process')),
      ('d', 'Explain how dynamic partitioning would allow all four processes to be loaded, and describe a problem that may appear later.', S(4,
        'each partition is created when a process is loaded and is exactly the size needed', 'the four processes need %d KB in total, which fits in 700 KB' % (sum(b for _, b in procs) + 120),
        'later, as processes end, free gaps of different sizes are left between the others', 'a new process may not fit in any one gap although the total free memory is enough (external fragmentation)')))
    gaps = [90, 60, 110]
    A(MEM, 1840, '2023 C2 Q12', 'consequences of partitioning were the weak half of the 2023 essay (30%)',
      'After several processes have finished, the free memory in a computer that uses dynamic partitioning is in three separate gaps of 90 KB, 60 KB and 110 KB. A new process needs 200 KB.',
      ('a', 'Explain why the new process cannot be loaded.', S(2, 'there is %d KB free in total, which is more than the process needs' % sum(gaps), 'but the memory must be in one continuous block and the largest gap is only %d KB' % max(gaps))),
      ('b', 'Describe how compaction would allow the process to be loaded, and give one disadvantage of compaction.', S(3, 'the processes in memory are moved next to each other', 'so the three gaps join into one free block of %d KB' % sum(gaps),
        'disadvantage: moving processes takes processor time, and they cannot run while they are moved')),
      ('c', 'Explain how paging would avoid the problem without moving any processes.', S(2, 'the new process is split into pages of a fixed size', 'and the pages can be placed in any free frames, which do not have to be next to each other')))
    A(MEM, 1760, '2021 C2 Q5', 'double buffering in 2021 was half definition; here the reason must come from the timing in the scenario',
      'A museum shows live video from a camera on a large screen. A program receives video from the network in bursts and must display a new picture 25 times a second.',
      ('a', 'Explain why a buffer is needed.', S(2, 'the video arrives at an uneven rate but must be shown at a steady rate', 'the buffer holds pictures that have arrived until it is time to show them', '!Do not accept "to store the video" without a reference to the difference in speed.')),
      ('b', 'Explain why a single buffer may cause the picture to pause or tear, and how double buffering prevents this.', S(4, 'with one buffer, data cannot safely be written while it is being read', 'so the display must wait for the buffer to fill, or shows a mixture of the old picture and the new one',
        'with two buffers, one is displayed while the other is being filled', 'when the display has finished with the first buffer, the two swap roles, so the display does not have to wait')),
      ('c', 'Describe what will happen if the network connection fails for several seconds.', S(1, 'the buffers empty and the picture freezes (or goes blank) until more data arrives')))

    # ---------------- modes ----------------
    A(MODES, 1720, '2020 C2 Q1', 'same 4 + 3 shape as the 2020 supermarket; the second part needs the problem and the locking solution',
      'A city has 90 docking stations where the public can hire and return electric bikes. An app shows how many bikes are at each station. The system uses real time transaction processing.',
      ('a', 'Explain how the system keeps the number of bikes shown in the app correct.', S(4, 'a transaction is created each time a bike is released from or returned to a dock', 'each transaction is processed as soon as it happens, not saved for later',
        'the record for that docking station in the master file is updated immediately', 'one is subtracted for a hire and one is added for a return', 'the app reads the current record whenever a user asks for it')),
      ('b', 'Two people use the app to reserve the last bike at a station at the same moment. Describe the problem this could cause and explain how the system should prevent it.', S(3,
        'both requests read a count of 1, so both people are told that they have the bike (the data loses its integrity)', 'the record is locked when the first request reads it', 'the second request has to wait until the record is updated and unlocked, and then finds that no bikes are left',
        '!One mark for the problem and up to two for the solution.')))
    A(MODES, 1660, '2019 C2 Q3', 'one suitable mode for each job with reasons, the banker of the 2019 paper',
      'A bank uses real time transaction processing for cash withdrawals at its machines, and batch processing to produce its customers\' monthly statements.',
      ('a', 'Explain why real time transaction processing is needed for cash withdrawals.', S(3, 'the balance must be checked and updated before the cash is given out', 'so a customer cannot withdraw the same money twice from two machines', 'the customer is waiting and needs an immediate response',
        '!Do not accept "it is quicker" alone.')),
      ('b', 'Explain why batch processing is suitable for the statements.', S(3, 'there is a very large number of similar statements to produce at the same time each month', 'no interaction with a user is needed while they are produced', 'the job can run overnight, when the computers are less busy')),
      ('c', 'Describe the role of a transaction file in producing the statements.', S(2, 'it stores each payment and withdrawal made on the accounts during the month', 'it is sorted into the same order as the master file (by account number) so that the two can be processed together')))
    A(MODES, 1760, 'SAM C2 Q9', 'real time control as a full feedback loop in context, rather than the 1 + 2 definition in the specimen',
      'A fish farm uses a real time control system to keep the level of oxygen in its tanks safe.',
      ('a', 'Describe how the system would control the oxygen level.', S(5, 'sensors in the tanks measure the oxygen level continuously', 'the analogue signal is converted to a digital value', 'the processor compares the value with the stored minimum',
        'if the level is too low, a signal is sent to an actuator that starts an air pump', 'the pump is switched off when the level is high enough again', 'the new level is measured and the process repeats (a feedback loop)')),
      ('b', 'Explain why batch processing would not be suitable for this task.', S(2, 'readings would be collected and processed later', 'so the oxygen could fall and the fish die before the system reacted')),
      ('c', 'One of the sensors fails and always reports a normal level. Describe one way in which the system could be designed to deal with this.', S(2, 'fit more than one sensor in each tank and compare their readings', 'if one disagrees with the others, ignore it and raise an alarm for staff')))

    # ---------------- purpose, interface, files ----------------
    A(ROLE, 1640, '2019 C2 Q7', 'spooling is one point of the 2019 scheduling answer, opened out into a describe question',
      'Thirty students in a classroom all print a document within a few seconds of each other. The room has one printer.',
      ('a', 'Describe how spooling allows all of the documents to be printed correctly.', S(4, 'each document is written to a file on secondary storage instead of being sent straight to the printer', 'a reference to each file is placed in a print queue',
        'the operating system sends the documents to the printer one at a time, in order', 'the printer prints a whole document before the next one starts, so the output is not mixed together', 'the students\' programs are free to continue as soon as the document has been spooled')),
      ('b', 'Explain why the documents are spooled to secondary storage rather than kept in main memory.', S(2, 'printers are slow, so the documents may wait a long time and would take up main memory needed by running programs', 'secondary storage has far more space, and the queue is not lost if the power fails')))
    A(ROLE, 1660, '2021 C2 Q1', 'a comparison of interfaces applied to two users; each mark needs a reason, not a feature',
      'A train company has two groups of computer users. Passengers buy tickets from machines on the platform. Network engineers maintain the company\'s 200 servers.',
      ('a', 'Explain why a touch screen graphical user interface is suitable for the passengers.', S(3, 'passengers may never have used the machine, and can choose from icons and buttons without learning commands', 'only valid choices are shown, which reduces mistakes',
        'no keyboard or mouse is needed, so there is less to damage in a public place', 'the language can be changed for visitors')),
      ('b', 'Explain why the engineers may prefer a command line interface.', S(3, 'commands can be saved in a script and run on many servers at once', 'an expert can type a command with options faster than working through menus', 'it uses little memory, processing and bandwidth, so it works well over a remote connection',
        '!Do not accept "it is easier to use".')),
      ('c', 'Describe one way in which the ticket machine could be made easier to use for a passenger who is blind.', S(2, 'spoken instructions through a headphone socket or speaker', 'with raised or Braille keys to make choices')))
    A(ROLE, 1620, '2021 C2 Q1', 'recall of file attributes with a short application, bankable for a B',
      'A law firm stores its documents in shared folders. Partners can change every document, trainees can read documents but not change them, and visitors must not see that the documents exist.',
      ('a', 'State three attributes, other than its name, that the operating system stores for each file.', S(3, 'its type', 'its size', 'the date and time it was created or last changed', 'its owner', 'its location on the storage device', '!Do not accept "the contents of the file".')),
      ('b', 'Describe how the operating system can use access rights to meet the needs of the three groups.', S(3, 'partners are given read and write access', 'trainees are given read only access', 'visitors are given no access, and the folders are hidden from their accounts')),
      ('c', 'Explain why the rights should be given to groups of users rather than to each person separately.', S(2, 'a new member of staff gets the right access just by being added to a group', 'a change is made once for the group, so there is less work and less chance of a mistake')))
    A(ROLE, 1680, '2020 C2 Q13', 'applies three jobs of the operating system from the 2020 essay to one fault',
      'After an update to the operating system on a designer\'s computer, the graphics tablet no longer works. Everything else works normally.',
      ('a', 'Explain the role of the device driver and why the update could cause this fault.', S(3, 'a driver is software that translates the operating system\'s general instructions into commands for a particular device', 'the update has changed the way the operating system communicates with drivers',
        'so the old tablet driver is no longer compatible and a new version must be installed')),
      ('b', 'The designer decides never to install another update. Explain why this is a poor decision.', S(2, 'updates include patches for security weaknesses', 'without them the computer can be attacked by malware that uses those weaknesses', 'new software and hardware may not work with an old version')),
      ('c', 'Explain why the manufacturer of the tablet writes a different driver for each operating system.', S(2, 'each operating system has its own way of communicating with devices', 'so a driver written for one cannot be used by another, although the tablet itself is the same')))

    # ---------------- applications ----------------
    A(APPS, 1820, 'SAM C2 Q11', 'safety-critical software has only been asked in the specimen; the second part needs measures explained, not listed',
      'A railway company is replacing the manual gates at a level crossing with an automatic system. Sensors on the track detect a train, and a computer lowers the barriers.',
      ('a', 'Explain why this is a safety-critical system.', S(2, 'a failure of the system could cause death or serious injury', 'for example if the barriers stay up while a train passes, a car could be hit')),
      ('b', 'Discuss the measures that should be taken in the design and testing of the system to make sure that it is safe.', S(6, 'fail-safe design: if power or the computer fails, the barriers come down and the signals turn red', 'duplicate sensors and processors, so one failure does not stop the system',
        'the results from several processors are compared and an alarm is raised if they disagree', 'a formal specification, and code that is checked independently', 'testing with every situation, including extreme cases such as two trains close together',
        'tests on a simulator before any real train is used', 'a manual override and an alarm in the control centre', 'regular inspection and maintenance once it is in use', '!A list of measures with no explanation can score a maximum of 3 marks.')))
    A(APPS, 1660, '2019 C2 Q6', 'same three-part shape as the 2019 robotics question, with a harder first part',
      'A farm is introducing robots to pick strawberries.',
      ('a', 'Explain why picking strawberries is a more difficult task for a robot than welding car bodies in a factory.', S(3, 'each strawberry is a different size and in a different place, but every car body is the same', 'the robot needs cameras and image recognition to find the fruit and decide whether it is ripe',
        'the fruit is soft, so pressure sensors are needed to avoid damaging it', 'light, weather and ground conditions change outdoors')),
      ('b', 'Describe two advantages to the supermarkets that buy the strawberries.', S(2, 'fruit can be picked day and night, so supplies are reliable', 'only ripe fruit is chosen, so the quality is consistent', 'lower labour costs may reduce the price')),
      ('c', 'Describe two problems that the farm may face.', S(2, 'the robots are expensive to buy and maintain', 'staff must be trained to operate them, or specialists hired', 'a breakdown during the short picking season could mean the crop is lost', '!Do not accept "people lose their jobs": this is not a problem for the farm.')))
    A(APPS, 1740, '2019 C2 Q12', 'the parts of an expert system must each be tied to the boiler example; generic answers lost marks in every report',
      'A heating company gives its engineers a tablet with an expert system that helps them find faults in boilers.',
      ('a', 'Describe the role of each of the following when an engineer uses the system to find a fault:\n- the knowledge base\n- the inference engine\n- the user interface.', S(6,
        'knowledge base: holds facts and rules about boilers collected from experienced engineers', 'for example IF the pressure is low AND there is no leak THEN check the expansion vessel', 'inference engine: applies the rules to the answers the engineer gives',
        'and works out the next question or the most likely fault', 'user interface: asks questions, such as the error code shown, and accepts the answers', 'and displays the possible faults with their probabilities, explaining the reasoning')),
      ('b', 'Explain why an engineer should not always follow the advice given.', S(2, 'the system only knows the rules it has been given, so a new model or unusual fault may not be covered', 'it has no common sense and cannot see or smell the boiler, so the engineer may know something it does not')))
    A(APPS, 1700, '2021 C2 Q8', 'CAD and animation from 2021 joined to simulation, with the benefit of each explained for one company',
      'A company that designs playgrounds uses computer-aided design (CAD), simulation and animation.\nDescribe how each of these could be used in the design of a new climbing frame, and explain a benefit of each to the company.',
      ('a', 'Computer-aided design', S(2, 'an accurate 3D model is drawn on screen and can be rotated, measured and edited', 'changes are made without redrawing the plans, and the measurements can be sent straight to the machines that cut the parts')),
      ('b', 'Simulation', S(2, 'a mathematical model tests how the frame behaves, for example under the weight of 20 children or in high wind', 'weak points are found before anything is built, which is safer and cheaper than testing real frames')),
      ('c', 'Animation', S(2, 'a moving view shows children using the frame from different angles', 'the council buying it can see what it will look like, which helps to win the order and avoids misunderstandings')),
      )

    # ---------------- banded essays ----------------
    A(SCHED, 1970, '2023 C2 Q12', 'joins the two weakest operating system areas (scheduling 27%, partitioning 30%, virtual memory 24%) in one banded answer',
      'A computer with a single processor core and 4 GB of main memory is running a word processor, a web browser, a virus scan and a program that downloads updates.\nDiscuss how the operating system manages the processor and main memory so that all of these programs appear to run at the same time.' + SYN,
      scheme=essay(9, 'The best answers cover both the processor and memory, and explain what happens to the four programs named.',
        'only one process can use a single core at any moment, so the operating system switches between them quickly', 'each process is given a time slice and then returns to the ready queue', 'the scheduler chooses the next process, using priorities such as the word processor before the virus scan',
        'a process waiting for input or output, such as the download, is blocked and does not use processor time', 'an interrupt tells the operating system that a key has been pressed or a block of data has arrived', 'registers are saved and restored at each switch so a process continues correctly',
        'each process has its own protected area of memory', 'memory is divided by partitioning, paging or segmentation', 'pages that are not in use are moved to virtual memory on secondary storage when 4 GB is not enough',
        'too much swapping causes thrashing, and every program slows down', 'low priority work such as the scan may be starved unless ageing is used', 'buffers let slow devices work alongside the processor', 'switching has an overhead, so running many programs reduces the total work done'),
      expl='Plan it in two halves, processor then memory, and use the four programs as your examples. Finish with the limits: overheads, starvation and thrashing.')
    A(MODES, 1940, '2023 C2 Q12', 'three modes judged against several airport systems; description alone stays in the middle band',
      'A new airport needs computer systems for baggage handling, seat reservations, staff wages and flight information screens.\nDiscuss the modes of operation that would be suitable for these systems, justifying your choices and considering the consequences of a failure of each system.' + SYN,
      scheme=essay(9, 'The best answers match every system to a mode, say why another mode would not work, and weigh up the failures.',
        'baggage handling needs real time control: sensors and barcode readers direct each bag on a moving belt', 'the response must be fast enough to change the direction of a bag before it passes', 'seat reservations need real time transaction processing',
        'each booking updates the master file at once, and the record is locked to prevent double booking', 'staff wages suit batch processing: many similar calculations once a month with no user present', 'the wages can run at night when demand on the computers is low',
        'the information screens need data that is updated as soon as it changes, from a shared real time database', 'batch processing would not suit baggage or bookings, because the data would be out of date', 'baggage failure: bags are lost and flights delayed, so duplicate controllers and a manual procedure are needed',
        'booking failure: lost sales or two passengers with one seat, so a transaction log and a standby server are needed', 'wages failure is less urgent: the batch can be run again from the transaction file', 'real time systems cost more, because they must always be available'))
    A(ROLE, 1910, '2020 C2 Q13', 'a banded essay, A* on the real papers; the 2020 essay asks what an operating system is for; this one makes the learner judge what is different on a phone',
      'Discuss the role of the operating system in a smartphone.\nYour answer should refer to the user, the hardware and the security of the phone.' + SYN,
      scheme=essay(9, 'The best answers cover all three areas and use features particular to a phone.',
        'provides a touch interface with icons and gestures', 'offers accessibility features such as larger text or a screen reader', 'manages hardware such as the camera, GPS and motion sensors through device drivers',
        'schedules the processor so that calls and touches are dealt with before background apps', 'handles interrupts such as an incoming call while a game is being played', 'allocates memory to apps and closes or suspends those not in use',
        'saves battery power by limiting background activity and slowing the processor', 'manages files and storage', 'manages connections to mobile, Wi-Fi and Bluetooth networks',
        'controls access to the phone with a PIN or fingerprint', 'keeps each app in its own area (a sandbox) and asks permission before it can use the camera, location or contacts', 'encrypts stored data so a stolen phone cannot be read', 'installs updates that fix security weaknesses'))
