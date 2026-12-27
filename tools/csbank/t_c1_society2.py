"""Component 1: software development, legal and ethical issues, programming fundamentals and Boolean laws, added on
26 December 2026. These are the wordy topics, where the reports put version management at 26%, legislation at 33% and
documentation at 35%. Grammars are tested on strings, optimised code is run and Boolean answers are checked by truth table."""
import itertools, re
from more import S, Set, essay, SYN
from runs import out, model, number, table, sp

def register(B):
    software(B); legal(B); fundamentals(B); boolean(B)

def software(B):
    A = Set(B, 'Software development', 'sdtop').add
    A('Maintenance', 1620, '2018 C1 Q11', 'types of maintenance recognised from what is being done',
      'State the type of maintenance (corrective, adaptive or perfective) that is being carried out in each case. Give a reason for each.',
      ('a', 'The program is changed so that it works with a new version of the operating system.', S(2, 'adaptive', 'the environment of the program has changed')),
      ('b', 'The program adds up the VAT wrongly on the last day of the month, and this is put right.', S(2, 'corrective', 'an error is being removed')),
      ('c', 'The program already works, but its main search is made faster.', S(2, 'perfective', 'the performance is being improved, although nothing was wrong')))
    A('Implementation', 1630, '2024 C1 Q12', 'the four methods of changeover, each from a one-line description',
      'State the method of changeover that is described in each case.',
      ('a', 'The old and new systems are both used for a month and their results are compared.', S(1, 'parallel')),
      ('b', 'The old system is switched off on Friday and the new one is switched on on Monday.', S(1, 'direct')),
      ('c', 'One branch of a bank uses the new system for two months before the others change.', S(1, 'pilot')),
      ('d', 'The new stock module is introduced in March, the sales module in June and the payroll module in September.', S(1, 'phased')),
      ('e', 'State one disadvantage of the method in part (a).', S(1, 'every task is done twice, so staff have more work and it costs more')))
    A('Compilation', 1640, '2024 C1 Q5', 'the stages of compilation matched to one job each',
      'State the stage of compilation in which each of the following happens.',
      ('a', 'Spaces and comments are removed.', S(1, 'lexical analysis')),
      ('b', 'The tokens are checked against the grammar of the language, and a parse tree is built.', S(1, 'syntax analysis')),
      ('c', 'A string is found where an integer is needed.', S(1, 'semantic analysis')),
      ('d', 'Object code (machine code) is produced.', S(1, 'code generation')),
      ('e', 'Instructions that have no effect are removed so that the program runs faster.', S(1, 'code optimisation')))
    A('Analysis', 1650, '2022 C1 Q11', 'investigation methods chosen for three groups of people',
      'An analyst is finding out how a hospital manages its appointments. Suggest a different method of investigation for each purpose, and give a reason for each.',
      ('a', 'Finding out what 600 members of staff think of the present system.', S(2, 'a questionnaire', 'a large number of people can be asked in a short time')),
      ('b', 'Finding out in detail what the manager wants the new system to do.', S(2, 'an interview', 'the analyst can ask further questions when an answer is not clear')),
      ('c', 'Finding out what the receptionists really do when the waiting room is busy.', S(2, 'observation', 'it shows what happens in practice, including things that people forget to mention')))
    A('Version management', 1930, '2022 C1 Q11', 'version management was 26% in 2022: it is met here as a history with a clash and a mistake to undo',
      'Rhys and Nia are working on the same program and use a version management system. Both copy version 14. Rhys changes the function price and saves his work as version 15. Nia changes the functions price and report, and then tries to save her work.',
      ('a', 'Explain what would happen if there were no version management and both saved their files to the same folder.', S(2, 'the file that was saved second would replace the first', 'so the changes made by Rhys would be lost')),
      ('b', 'Describe how the version management system deals with (i) the function report and (ii) the function price when Nia saves her work.', S(3, '(i) only Nia has changed report, so her change is merged automatically', '(ii) both have changed price, so the system reports a conflict', 'and Nia must compare the two versions and decide what the function should be')),
      ('c', 'A week later, version 17 is found to have a serious error that version 16 did not have. Describe two ways in which the system helps.', S(2, 'the program can be rolled back to version 16 so that users can go on working', 'the differences between versions 16 and 17 are shown, with the name of the person who made them, so the error is easier to find')),
      ('d', 'Nia wants to try a new idea that may not work. Explain how a branch would help.', S(2, 'a branch is a separate copy in which she can make changes without affecting the main version', 'it can be merged later if the idea works, or thrown away if it does not')))
    A('Documentation', 1870, '2023 C1 Q11', 'documentation was 35% in 2023; the items have to be sorted by reader and then justified',
      'A company has written a program for managing a car park. Two documents are needed: a user guide for the attendants and maintenance documentation for the programmers who may change the program later.',
      ('a', 'State the document in which each of these belongs: (i) a data dictionary, (ii) what to do when an error message appears, (iii) an annotated listing of the code, (iv) the hardware that is needed to run the program, (v) the test plan and its results.', S(5, '(i) maintenance documentation', '(ii) user guide', '(iii) maintenance documentation', '(iv) user guide (accept both)', '(v) maintenance documentation')),
      ('b', 'Explain how a programmer would use the test plan when changing the program in three years\' time.', S(2, 'the same tests can be run again after the change', 'if a result is now different, the change has caused an error in a part that used to work')),
      ('c', 'The company says that comments in the code make the maintenance documentation unnecessary. Give one reason why this is wrong.', S(1, 'comments explain single lines or modules, but not the design of the whole system, the structure of the files or the reasons for decisions')))
    opt = ['input r', 'set i = 1', 'while (i <= 1000)', '    set area = 3.14 * r * r', '    set total = total + area * i', '    set i = i + 1', 'end while', 'output total']
    op2 = ['input r', 'set area = 3.14 * r * r', 'set i = 1', 'while (i <= 1000)', '    set total = total + area * i', '    set i = i + 1', 'end while', 'output total']
    assert out(opt, {'total': 0}, [2]) == out(op2, {'total': 0}, [2])
    A('Compilation', 1900, '2023 C1 Q8', 'optimisation costed: how many operations one moved line saves, and when it would be wrong to move it',
      'A compiler optimises the algorithm below. The variable total is 0 at the start.',
      ('a', 'Identify the line that can be moved out of the loop, and explain why this does not change the output.', S(2, 'line 4', 'r and area do not change in the loop, so the same value is calculated in every pass')),
      ('b', 'Calculate the number of multiplications that are carried out before and after the line has been moved.', S(3, 'before: 3 in each pass (two in line 4 and one in line 5), so 3000', 'after: 1000 in the loop', 'and 2 before it, so 1002')),
      ('c', 'Give an example of a change to the loop that would mean that this line could not be moved.', S(1, 'a line that changes r inside the loop, such as set r = r + 1')),
      ('d', 'State one disadvantage of optimisation.', S(1, 'the program takes longer to compile, or errors are harder to trace because the object code no longer matches the source code')), code=number(opt))
    A('Methodologies', 1910, '2024 C1 Q12', 'two methodologies, not named first, judged by one kind of change',
      'Two teams are writing programs.\nTeam A is writing a new social app. Nobody is sure which features the users will like.\nTeam B is writing a program that will count the votes in an election. The rules are fixed by law and the date cannot be moved.',
      ('a', 'Recommend a development methodology for each team and justify your answers.', S(4, 'team A: agile (accept RAD)', 'a small version can be given to users early and changed in response to what they say', 'team B: waterfall (accept V model)', 'the requirements are complete and fixed, so each stage can be finished, checked and documented in order')),
      ('b', 'Halfway through the project, the law on elections is changed. Explain why this is a bigger problem for the methodology of team B.', S(2, 'the team has to go back to the analysis and design stages', 'and work that has already been finished, such as code, must be done again')),
      ('c', 'Describe one risk of the methodology that you recommended for team A.', S(1, 'the features keep changing, so the cost and the finishing date are hard to predict, or the documentation is poor')))
    A('Extended response', 1950, '2024 C1 Q13', 'the whole life of a project seen from its failure; every stage has to be linked to a cause',
      'A council spent £3 million on a new system for repairs to its houses. It was one year late. Staff found it hard to use, some repairs were lost, and after six months the council went back to its old system.\nDiscuss what may have gone wrong at each stage of the project, and how the council should manage its next one.' + SYN,
      scheme=essay(11, 'Analysis, design, testing, changeover, training and maintenance are linked to the failures that are described, with practical recommendations for each.',
        'a feasibility study may not have looked at time, cost and the skills of the staff', 'the analyst may not have spoken to the people who would use the system', 'requirements that change during a project make it late', 'the interface should have been shown to staff as a prototype at the design stage', 'a design review can find mistakes before the code is written', 'the lost repairs suggest that testing did not cover real amounts of data or unusual cases', 'acceptance testing by the council should have been passed before the system was paid for', 'a direct changeover would leave no other record of the repairs that were lost', 'parallel running or a pilot in one area would have shown the problems with less harm', 'existing data has to be converted and checked before it is used in the new system', 'staff need training and a clear user guide before the changeover', 'there should be a contract for corrective maintenance after the system is installed', 'an agile method would have given the council working parts to try each month', 'regular reviews against the plan show delays early'))
    A('Extended response', 1940, '2026 C1 Q7', 'software tools compared for a team, not listed',
      'A school teaches programming with a simple text editor and a command line compiler. A teacher wants to change to an integrated development environment (IDE). The school also wants its older pupils to work on projects in teams.\nDiscuss the software tools that would be suitable for these pupils.' + SYN,
      scheme=essay(10, 'The benefits for learning are weighed against what the tools hide, and teamwork is dealt with as well as the writing of code.',
        'an IDE brings an editor, a translator and a debugger together in one program', 'syntax highlighting and automatic indentation make code easier to read', 'errors are marked as the code is typed, so they are found sooner', 'auto-completion reduces typing mistakes and shows the parameters of a function', 'breakpoints and variable watches show how a program runs, which helps pupils to understand it', 'a beginner may rely on auto-completion and not learn the language', 'an IDE has many menus and can confuse a beginner', 'a text editor needs less memory and works on old computers', 'using a compiler directly shows pupils the difference between source code and object code', 'version management lets a team work on the same project without overwriting each other', 'it also shows the teacher who wrote each part', 'libraries let pupils use code that has been tested, for example for graphics', 'a linker joins the library code to the program', 'the youngest pupils could start with a simple editor and move to an IDE later'))

def legal(B):
    A = Set(B, 'Legal and ethical issues', 'letop').add
    LS, LG, ET, ER = 'Legislation scenarios', 'Legislation', 'Ethics', 'Extended response'
    A(LS, 1790, '2022 C1 Q12', 'the three offences of one Act, separated; most answers name the Act and stop',
      'The Computer Misuse Act 1990 creates several offences. For each person below, explain which offence has been committed.',
      ('a', 'Tomos finds a teacher\'s password and logs in to look at the marks. He changes nothing.', S(2, 'unauthorised access to computer material', 'it is an offence even though nothing was changed or copied')),
      ('b', 'Ula logs in to a former employer\'s system so that she can find card numbers to buy goods.', S(2, 'unauthorised access with intent to commit a further offence', 'she intends to commit fraud, so the penalty is greater')),
      ('c', 'Vic sends a program to a company that deletes its customer files.', S(2, 'unauthorised acts that damage or impair a computer or its data', 'he did not have permission and meant to stop the system from working properly')),
      ('d', 'Win is allowed to use a shop\'s customer database for orders. She uses it to find the address of a neighbour. Explain why this could also be an offence.', S(1, 'she is authorised to use the data only for her work, so this access is not authorised')))
    A(LS, 1840, '2022 C1 Q12', 'one situation with five faults to match with the principles of data protection, where the impact earns the marks',
      'A gym asks new members for their religion. It keeps the records of members who left eight years ago. It sent a list of members to a clothes shop. A member told the gym about a wrong date of birth a year ago, but it has not been changed. The records are on a laptop without a password, in the reception.\nExplain five ways in which the gym is breaking the principles of the Data Protection Act 2018.',
      scheme=S(5, 'the religion of members is not needed, so the data is excessive (not limited to what is necessary)', 'the data of former members has been kept for longer than is necessary', 'the list was used for a purpose that the members had not agreed to', 'the date of birth is not accurate or kept up to date', 'the laptop is not secure, so the data is not protected against unlawful access or loss'))
    A(LG, 1780, '2024 C1 Q2', 'four Acts to tell apart by what they allow; the reports say that this is where marks are lost',
      'State the Act that applies to each of the following, and explain what it allows or requires.',
      ('a', 'A newspaper wants to know how much a hospital trust spends on parking.', S(2, 'Freedom of Information Act 2000', 'public bodies must provide information that they hold when it is requested, unless there is an exemption')),
      ('b', 'The security services want to read the messages of a suspect.', S(2, 'Investigatory Powers Act 2016', 'certain bodies can intercept communications when they have a warrant')),
      ('c', 'A customer wants a shop to delete her account and all of its data.', S(2, 'Data Protection Act 2018', 'a person can ask for personal data to be erased when it is no longer needed')))
    A(LS, 1810, '2022 C1 Q12', 'monitoring at work: what an employer may do depends on what staff have been told',
      'A delivery company wants to record the position of its drivers\' vans, read the emails that they send from work accounts and film them in the van.',
      ('a', 'Explain two reasons that the company could give for this.', S(2, 'customers can be told when a parcel will arrive, and a stolen van can be found', 'the company can check that drivers are safe and that its accounts are not misused')),
      ('b', 'Explain three things that the company must do so that it acts within the law and fairly.', S(3, 'tell the drivers what is recorded and why', 'collect only what is needed, for example not the position of the van outside working hours', 'keep the data secure and delete it when it is no longer needed')),
      ('c', 'Explain one harm that the monitoring could cause, even if it is legal.', S(1, 'drivers may feel that they are not trusted, or may take risks or miss breaks to look faster')))
    A(ET, 1800, '2023 C1 Q12', 'legal is not the same as ethical: four actions sorted, with reasons',
      'Some actions are legal but could be thought unethical. For each action, state whether it is likely to be illegal, and explain any ethical problem.',
      ('a', 'A game for children is designed so that they find it hard to stop playing.', S(2, 'it is probably legal', 'it uses the weakness of children to make money and could harm their sleep and school work')),
      ('b', 'A programmer finds a weakness in a hospital website by breaking into it, and then tells the hospital.', S(2, 'it is illegal: unauthorised access under the Computer Misuse Act', 'the aim was good, but patients\' data was put at risk and there was no permission')),
      ('c', 'A company throws away 500 working computers because new ones look better.', S(2, 'it may be legal if they are disposed of correctly', 'it wastes energy and rare materials, when the computers could have been used by others')))
    A(ET, 1830, '2023 C1 Q12', 'bias traced to its cause: the data, not the programmer\'s opinions',
      'A bank uses artificial intelligence to decide who should be given a loan. It was trained on the decisions of the last 30 years. A newspaper finds that people from one part of the city are refused twice as often as others with the same income.',
      ('a', 'Explain how this could happen although nobody wrote a rule about that part of the city.', S(2, 'the software learnt from past decisions, which may have been unfair to people from that area', 'so it repeats the same pattern')),
      ('b', 'Explain why it may be hard for the bank to tell a customer why a loan was refused.', S(1, 'the software has found its own patterns in the data and does not hold a list of rules that a person can read')),
      ('c', 'Suggest three things that the bank should do.', S(3, 'test the results for different groups of people before and during its use', 'let a person check decisions, and let customers appeal', 'remove or balance the data that causes the unfairness, and train the software again')))
    A(ER, 1960, '2023 C1 Q13', 'a banded essay with a decision: one technology, several groups of people and the law',
      'A town council wants to use drones with cameras to look for people who drop litter, park illegally or damage property. The pictures would be examined by software that recognises faces.\nDiscuss the legal, ethical and social issues that the council should consider.' + SYN,
      scheme=essay(12, 'The law is applied to the drones in detail, arguments for and against are balanced, and conditions for acceptable use lead to a conclusion.',
        'pictures of people who can be recognised are personal data, so the Data Protection Act 2018 applies', 'the council must have a lawful reason, and must tell people that they are being filmed', 'faces are biometric data, which has extra protection', 'only the data that is needed should be collected, and most of the people in the pictures will have done nothing wrong', 'the pictures must be deleted when they are no longer needed', 'they must be stored securely, because a leak would show where people had been', 'a resident could use the Freedom of Information Act to ask how the drones are used and what they cost', 'a drone could film into gardens and windows, which is an invasion of privacy', 'face recognition makes mistakes, and may be less accurate for some groups of people, so an innocent person could be fined', 'a person should check each case before a fine is sent', 'residents may feel that they are always being watched, and may stop going to protests or meetings', 'less litter and damage would make the town cleaner and safer, and staff could do other work', 'serious surveillance for litter may not be proportionate, so signs or more bins could be tried first', 'the council should ask residents for their views and publish clear rules before it starts'))
    A(ER, 1950, '2022 C1 Q13', 'professional behaviour was 29% in 2022: the essay has to stay on the people who build the system',
      'A software company is asked by a phone maker to change the software of its older phones, so that they run more slowly and customers buy new ones. The change would be described as "improving battery life".\nDiscuss how the programmers and the managers of the software company should respond.' + SYN,
      scheme=essay(11, 'The duties of professionals to the public, to the client and to their employer are weighed, using a code of conduct and the law, and a justified course of action is given.',
        'a professional code of conduct says that members should act in the public interest', 'professionals should be honest and should not mislead people about what software does', 'they also have a duty to their employer and to the client', 'when these duties conflict, harm to the public comes first', 'customers would pay for new phones that they do not need', 'people with low incomes would be affected the most', 'throwing away phones that work creates electronic waste and uses rare materials', 'a hidden change to a customer\'s phone without permission could be an offence under the Computer Misuse Act 1990', 'the false description could break consumer law and lead to large fines', 'the company could lose its reputation and its other customers if the change became known', 'a programmer should raise the problem with a manager in writing', 'if nothing is done, the programmer could refuse, or report it to a professional body', 'reporting may put a job at risk, so companies should have a safe way of doing it', 'an honest alternative is to tell customers about the choice between speed and battery life and to let them decide'))
    A(ER, 1940, '2023 C1 Q13', 'work and society, with winners and losers and a time scale, so that general points are not enough',
      'In a certain town, most people work in a call centre and in the warehouse of an online shop. The owners plan to replace most of the work in both places with artificial intelligence and robots within five years.\nDiscuss the effects on the people of the town and on the companies, and what could be done to reduce any harm.' + SYN,
      scheme=essay(11, 'Effects on workers, companies, the town and customers are considered over time, and the measures suggested are matched to the harms.',
        'many people could lose their jobs at the same time, and few other employers are in the town', 'shops and services in the town would lose customers', 'the jobs that are lost are often low paid, so the people with the least savings are hit the most', 'new jobs are created in maintaining robots and in checking the software, but they need different skills', 'there may be fewer new jobs than old ones', 'the companies save wages, and machines can work day and night', 'robots can do heavy or dangerous work, so there are fewer injuries', 'the software may misunderstand customers, especially older people or those with strong accents', 'customers who need a person should still be able to reach one', 'the companies depend on systems that can fail or be attacked', 'the owners could pay for training before the change and move people to new jobs', 'the change could be made in stages, to give people time', 'schools and colleges could teach the skills that will be needed', 'some people would welcome more flexible work from home, but others would be isolated'))

def fundamentals(B):
    A = Set(B, 'Programming fundamentals', 'pftop').add
    BN, PA, DM, SE, SD, MP, VV = 'BNF and syntax diagrams', 'Paradigms', 'DIV and MOD', 'Selection', 'Self-documenting code', 'Modular programming', 'Validation and verification'
    # list grammar
    item = r'[a-z]'
    def lst(s):
        """<list> ::= [ ] | [ <items> ];  <items> ::= <item> | <item> , <items>;  <item> ::= <letter> | <list>"""
        def li(i):
            if s[i:i + 1] != '[': return None
            if s[i + 1:i + 2] == ']': return i + 2
            j = its(i + 1); return j + 1 if j is not None and s[j:j + 1] == ']' else None
        def it(i): return i + 1 if re.match('[a-z]', s[i:i + 1]) else li(i)
        def its(i):
            j = it(i)
            if j is None: return None
            return its(j + 1) if s[j:j + 1] == ',' else j
        return li(0) == len(s)
    assert [lst(x) for x in ('[a,[b,c]]', '[]', '[a,]', '[[],a]', '[a b]')] == [True, True, False, True, False]
    A(BN, 1940, '2024 C1 Q4', 'two rules that refer to each other; the nesting has no limit, so ordinary repetition is not enough',
      'In a programming language, a list is written in square brackets, with commas between its items. An item is a lower case letter or another list. A list may be empty.\nExamples: [a,b]   []   [a,[b,c]]   [[],a]',
      ('a', 'State whether each of the following is a correct list: (i) [a,], (ii) [[a],[b,[c]]]. Give a reason for the one that is not correct.', S(3, '(i) not correct', 'an item must come after the comma', '(ii) correct')),
      ('b', 'Write BNF definitions for a list. You can assume that <letter> has been defined.', S(4, '<list> ::= [ ] | [ <items> ]', '<items> ::= <item> | <item> , <items>', '<item> ::= <letter> | <list>', 'the definition of <items> is recursive, with a single item as the way out')),
      ('c', 'Explain which part of your definitions allows a list to be inside another list to any depth.', S(1, '<item> can be a <list>, and a <list> contains <item>s, so the definitions refer to each other')))
    assert lst('[[a],[b,[c]]]')
    A(BN, 1960, '2021 C1 Q6', 'an ambiguous grammar: the same string has two parse trees with two values, and the cure is a new layer of rules',
      'The definitions below are for calculations in a simple language.\n<exp> ::= <num> | <exp> - <exp> | <exp> * <exp>\n<num> ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9',
      ('a', 'Show that 9 - 4 * 2 fits these definitions in two different ways, and state the value that each would give.', S(4, '<exp> - <exp>, with 9 on the left and 4 * 2 on the right', 'value 1', '<exp> * <exp>, with 9 - 4 on the left and 2 on the right', 'value 10')),
      ('b', 'Explain why this is a problem for a compiler.', S(1, 'the definition is ambiguous, so the same program could give different results')),
      ('c', 'Rewrite the definition of <exp>, adding another definition, so that multiplication is always carried out before subtraction.', S(3, '<exp> ::= <term> | <exp> - <term>', '<term> ::= <num> | <term> * <num>', '9 - 4 * 2 can now be read in only one way, because 4 * 2 has to be a <term>')))
    assert 9 - 4 * 2 == 1 and (9 - 4) * 2 == 10
    tm = re.compile(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]$'); assert all(tm.match(x) for x in ('00:00', '19:59', '23:59')) and not any(tm.match(x) for x in ('24:00', '7:30', '12:60'))
    A(BN, 1890, '2022 C1 Q7', 'a range that cannot be written digit by digit without splitting it: hours to 23',
      'In a timetable, a time is written on the 24-hour clock with two digits for the hours (00 to 23), a colon and two digits for the minutes (00 to 59).',
      ('a', 'Write BNF definitions for a time.', S(5, '<digit> ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9', '<hours> ::= 0 <digit> | 1 <digit>', '| 2 0 | 2 1 | 2 2 | 2 3', '<minutes> ::= 0 <digit> | 1 <digit> | 2 <digit> | 3 <digit> | 4 <digit> | 5 <digit>', '<time> ::= <hours> : <minutes>')),
      ('b', 'A student writes <hours> ::= <digit> <digit>. Give an example of a wrong time that this would accept.', S(1, 'any time with hours from 24 to 99, such as 27:15')),
      ('c', 'State why this student might say that the definition is good enough, and why it is better to use your definition.', S(2, 'the range could be checked later by the program', 'but errors are found earlier when the grammar itself does not allow them')))
    A(DM, 1620, '2022 C1 Q6', 'DIV and MOD used for three everyday tasks, with no algorithm to read',
      'A box holds 12 eggs. The variable eggs holds a number of eggs. DIV gives the whole number part of a division and MOD gives the remainder.',
      ('a', 'State the values of 100 DIV 12 and 100 MOD 12.', S(2, '8', '4')),
      ('b', 'Write an expression for (i) the number of full boxes and (ii) the number of eggs left over.', S(2, 'eggs DIV 12', 'eggs MOD 12')),
      ('c', 'Write a condition that is TRUE only when all of the eggs fill boxes exactly.', S(1, 'eggs MOD 12 = 0')))
    A(SD, 1640, '2023 C1 Q9', 'poor code to improve by naming what is wrong, not by reciting the features',
      'A student has written the code below. It works.',
      ('a', 'State four ways in which the code could be made easier to understand.', S(4, 'use meaningful names for the variables, such as price and quantity', 'use a constant with a name, such as VAT_RATE, in place of 1.2', 'indent the line inside the selection', 'add comments that explain the purpose of the code')),
      ('b', 'Explain why this matters although the program already works.', S(1, 'someone else, or the student at a later date, will have to change it, and will understand it faster and make fewer mistakes')),
      code=['input a', 'input b', 'set c = a * b', 'if (c > 50) then', 'set c = c - 5', 'end if', 'output c * 1.2'])
    A(SE, 1660, '2017 C1 Q10', 'AND, OR and NOT evaluated for given values, the step on which selections fail',
      'The variables hold these values: age = 17, member = TRUE, visits = 3.',
      ('a', 'State whether each condition is TRUE or FALSE: (i) age >= 18 OR member = TRUE, (ii) age >= 18 AND member = TRUE, (iii) NOT (visits > 3), (iv) (age < 18 AND visits < 3) OR member = FALSE.', S(4, '(i) TRUE', '(ii) FALSE', '(iii) TRUE', '(iv) FALSE')),
      ('b', 'Write a condition that is TRUE only for people from 13 to 19 years old who are not members.', S(2, 'age >= 13 AND age <= 19', 'AND member = FALSE')))
    assert (True, False, True, False) == ((17 >= 18 or True), (17 >= 18 and True), not 3 > 3, (17 < 18 and 3 < 3) or False)
    A(VV, 1800, '2019 C1 Q11', 'what checks cannot do: valid data that is wrong, and verified data that is wrong',
      'A form on a website asks for a date of birth, and asks the user to type an email address twice.',
      ('a', 'A user types 12/04/2008 although the correct date is 21/04/2008. Explain why validation does not find this mistake.', S(2, 'the date is possible and is in a sensible range', 'validation checks only that data is reasonable, not that it is true')),
      ('b', 'State the name for the checking of the email address by typing it twice, and explain a mistake that it would not find.', S(2, 'verification (double entry)', 'an address that the user believes to be correct but is not, or that is copied and pasted into both boxes')),
      ('c', 'Suggest a better way for the website to make sure that the email address is correct.', S(1, 'send a message with a code or a link to the address, which the user must enter or click')),
      ('d', 'State two different validation checks that could be used on the date of birth.', S(2, 'a range check, so that the date is not in the future', 'a format check, or a presence check')))
    A(MP, 1810, '2018 C1 Q6', 'a program divided into modules, with what passes between them; benefits are asked for only at the end',
      'A program reads the results of 20 football teams from a file, works out the points of each team, puts the teams into order and prints a table.',
      ('a', 'Suggest four subprograms for this program. For each one, state the data that it is given and the data that it gives back.', S(4, 'read the results: given the name of the file, gives back an array of results', 'calculate the points: given the results, gives back an array of points for each team', 'sort: given the teams and their points, gives back the teams in order', 'print the table: given the teams in order, gives back nothing')),
      ('b', 'The program is changed so that results are typed in and not read from a file. Explain how your design makes this change easier.', S(2, 'only the first subprogram has to be written again', 'the others do not change, because they still receive the same array of results')),
      ('c', 'Explain how two programmers could test their subprograms before the others have been finished.', S(1, 'each subprogram can be called with test data that has been made up, and its results compared with the expected ones')))
    A(PA, 1940, '2026 C1 Q2', 'high-level against low-level with figures; real-time use was 37% in 2026',
      'A company makes a machine that sorts parcels. A parcel passes a scanner every 40 milliseconds. A test program in a high-level language takes 55 milliseconds for each parcel. The same program in assembly language takes 22 milliseconds, but took four times as long to write.',
      ('a', 'Explain why the program in the high-level language cannot be used as it is.', S(2, 'each parcel must be dealt with before the next one arrives', '55 ms is longer than 40 ms, so the program would fall further behind with every parcel')),
      ('b', 'Explain two reasons why the assembly language program is faster.', S(2, 'the programmer chooses the exact instructions and registers, with no extra instructions added by a compiler', 'it can use special features of this processor directly')),
      ('c', 'The company finds that 80% of the time is spent in one small part of the program. Describe how this fact could be used to avoid writing everything in assembly language.', S(2, 'write only this part in assembly language and the rest in the high-level language', 'most of the time is saved, and most of the program is still easy to write and maintain')),
      ('d', 'The machine will later be sold with a different type of processor. Explain the effect on each version of the program.', S(2, 'the high-level program can be compiled again for the new processor', 'the assembly language program must be written again, because each type of processor has its own instructions')))

def boolean(B):
    A = Set(B, 'Boolean logic', 'botop').add
    LW, TT = 'Boolean laws', 'Truth tables'
    eq = lambda f, g, n: all(bool(f(*v)) == bool(g(*v)) for v in itertools.product((0, 1), repeat=n))
    assert eq(lambda a, b: not (a and b), lambda a, b: (not a) or (not b), 2)
    A(LW, 1620, '2023 C1 Q6', 'the simplest laws used one at a time before they are mixed',
      'Simplify each of the following expressions. A dot means AND, a plus sign means OR and NOT means the opposite.',
      ('a', 'A + 0', S(1, 'A')), ('b', 'A . NOT A', S(1, '0')), ('c', 'A + A', S(1, 'A')), ('d', 'A + 1', S(1, '1')), ('e', 'A + A . B', S(1, 'A')))
    assert eq(lambda a, b: a or (a and b), lambda a, b: a, 2)
    A(TT, 1820, '2026 C1 Q3', 'a system in words turned into an expression and then a truth table; the exam gives the expression',
      'The alarm of a freezer sounds (X = 1) when the temperature is too high (T = 1) and the door is closed (D = 0), or when the door is open (D = 1) and has been open for more than one minute (M = 1).',
      ('a', 'Write a Boolean expression for X.', S(2, 'T . NOT D', '+ D . M')),
      ('b', 'Complete the truth table in Figure 1.', S(4, 'first two rows: 0, 0', 'next two rows: 0, 1', 'next two rows: 1, 1', 'last two rows: 0, 1')),
      ('c', 'The temperature is too high, the door has just been opened and M is 0. State whether the alarm sounds, and suggest why the system was designed in this way.', S(2, 'it does not sound', 'the freezer always warms up for a short time when someone opens the door, so there is no fault')),
      diagram=table(['T', 'D', 'M', 'X'], [[t, d, m, ''] for t, d, m in itertools.product((0, 1), repeat=3)], 'Figure 1'))
    X = [int((t and not d) or (d and m)) for t, d, m in itertools.product((0, 1), repeat=3)]; assert X == [0, 0, 0, 1, 1, 1, 0, 1]
    assert eq(lambda a, b: (a or b) and not (a and b), lambda a, b: a != b, 2)
    A(LW, 1840, '2026 C1 Q3', 'XOR built from other operators and used for its own sake: applied twice, it returns the start',
      'The operator XOR gives 1 when its two inputs are different.',
      ('a', 'Write A XOR B using only AND, OR and NOT.', S(2, 'A . NOT B', '+ NOT A . B')),
      ('b', 'State the value of A XOR A and of A XOR 0.', S(2, '0', 'A')),
      ('c', 'Use these results to show that (A XOR B) XOR B is equal to A. You can assume that XOR can be carried out in any order.', S(2, '(A XOR B) XOR B = A XOR (B XOR B)', '= A XOR 0 = A')),
      ('d', 'Explain how part (c) is useful in encryption.', S(1, 'the same key B encrypts the data A and then decrypts it')))
