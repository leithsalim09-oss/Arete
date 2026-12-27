"""Runs Eduqas board pseudocode (docs/cs-replication.md section 4) by turning it into Python, so every model
algorithm and every given algorithm in the Component 1 bank is executed on test data before it is written into a
question or a mark scheme."""
import re

def cond(c):
    c = re.sub(r'\{[^}]*\}', '', c)
    c = re.sub(r'(?<![<>!=])=(?!=)', '==', c)
    c = c.replace('<>', '!=')
    c = re.sub(r'\bAND\b', 'and', c); c = re.sub(r'\bOR\b', 'or', c); c = re.sub(r'\bNOT\b', 'not', c)
    c = re.sub(r'\bTRUE\b', 'True', c); c = re.sub(r'\bFALSE\b', 'False', c)
    c = re.sub(r'\bMOD\b', '%', c); c = re.sub(r'\bDIV\b', '//', c); c = re.sub(r'\bSQRT\b', '_sqrt', c)
    c = re.sub(r'(\w+)\[([^\[\],]+),([^\[\]]+)\]', r'\1[\2][\3]', c)
    return c

def expr(e):
    return cond(e).replace('==', '=')  # not used for conditions

def value(e):
    e = re.sub(r'\{[^}]*\}', '', e).replace('^', '**')
    e = e.replace('<>', '!=')
    e = re.sub(r'\bAND\b', 'and', e); e = re.sub(r'\bOR\b', 'or', e); e = re.sub(r'\bNOT\b', 'not', e)
    e = re.sub(r'\bTRUE\b', 'True', e); e = re.sub(r'\bFALSE\b', 'False', e)
    e = re.sub(r'\bMOD\b', '%', e); e = re.sub(r'\bDIV\b', '//', e); e = re.sub(r'\bSQRT\b', '_sqrt', e)
    e = re.sub(r'(\w+)\[([^\[\],]+),([^\[\]]+)\]', r'\1[\2][\3]', e)
    return e

def strip_num(line):
    return re.sub(r'^\s*\d+\s+', '', line) if re.match(r'^\s*\d+\s+\S', line) else line

def translate(lines, shared=(), trace=False):
    out, ind, stack = [], 0, []
    def emit(s): out.append('    ' * ind + s)
    for raw in lines:
        line = re.sub(r'\{[^}]*\}', '', strip_num(raw)).strip()
        if not line: continue
        low = line.lower()
        m = None
        if low.startswith('algorithm ') or low in ('start', 'end', 'startfunction', 'startproc', 'startprog', 'startsub'): continue
        if (m := re.match(r'declare (function|subprocedure|procedure) (\w+)\s*(\((.*)\))?', line)):
            emit('def %s(%s):' % (m.group(2), m.group(4) or '')); ind += 1; stack.append('def'); emit('global ' + ', '.join(('OUT', 'INP') + tuple(shared))); continue
        if low in ('endfunction', 'endproc', 'endprog', 'endsub', 'end function', 'end procedure'):
            ind -= 1; stack.pop(); continue
        if (m := re.match(r'declare (\w+)\s*=\s*(.+)$', line)):
            emit('%s = %s' % (m.group(1), value(m.group(2)))); continue
        if (m := re.match(r'declare (\w+)\[(.+?)\] as', line)):
            emit('%s = [None] * (%s)' % (m.group(1), value(m.group(2)))) if m.group(2).strip() else None; continue
        if low.startswith('declare ') or re.match(r'^\w+(, *\w+)* is (integer|real|string|boolean|char|float)', low): continue
        if (m := re.match(r'(?:start )?call (\w+)\s*(\((.*)\))?$', line)):
            emit('%s(%s)' % (m.group(1), value(m.group(3) or ''))); continue
        if (m := re.match(r'for (\w+) = (.+?) to (.+?)(?: step (.+))?$', line)):
            st = m.group(4) or '1'
            emit('for %s in range(%s, (%s) %s, %s):' % (m.group(1), value(m.group(2)), value(m.group(3)), '+ 1' if not st.strip().startswith('-') else '- 1', value(st))); ind += 1; stack.append('for'); continue
        if re.match(r'next\b', low): ind -= 1; stack.pop(); continue
        if (m := re.match(r'while\s*\((.*)\)\s*$', line)) or (m := re.match(r'while (.*)$', line)):
            if stack and stack[-1] == 'do':
                emit('if not (%s): break' % cond(m.group(1))); ind -= 1; stack.pop(); continue
            emit('while %s:' % cond(m.group(1))); ind += 1; stack.append('while'); continue
        if low in ('end while', 'endwhile'): ind -= 1; stack.pop(); continue
        if low == 'repeat': emit('while True:'); ind += 1; stack.append('repeat'); continue
        if low == 'do': emit('while True:'); ind += 1; stack.append('do'); continue
        if (m := re.match(r'until\s*\(?(.*?)\)?$', line)):
            emit('if %s: break' % cond(m.group(1))); ind -= 1; stack.pop(); continue
        if (m := re.match(r'if\s*\((.*)\)\s*then$', line)) or (m := re.match(r'if (.*) then$', line)):
            emit('if %s:' % cond(m.group(1))); ind += 1; stack.append('if'); continue
        if (m := re.match(r'(?:elseif|else if)\s*\((.*)\)\s*then$', line)) or (m := re.match(r'(?:elseif|else if) (.*) then$', line)):
            ind -= 1; emit('elif %s:' % cond(m.group(1))); ind += 1; continue
        if low == 'else': ind -= 1; emit('else:'); ind += 1; continue
        if low in ('end if', 'endif'): ind -= 1; stack.pop(); continue
        if (m := re.match(r'return (.+)$', line)): emit('return %s' % value(m.group(1))); continue
        if (m := re.match(r'input (\w+(?:\[.+\])?)$', line)): emit('%s = INP.pop(0)' % value(m.group(1))); continue
        if (m := re.match(r'output (.+)$', line)): emit('OUT.append((%s,))' % value(m.group(1))); continue
        if (m := re.match(r'(?:set )?(\w+(?:\[[^\]]+\])?(?:\.\w+)?) = (.+)$', line)):
            emit('%s = %s' % (value(m.group(1)), value(m.group(2))))
            if trace: emit('TR.append((%r, %s))' % (m.group(1).split('[')[0], m.group(1).split('[')[0]))
            continue
        raise ValueError('cannot translate: ' + raw)
    assert ind == 0 and not stack, (ind, stack)
    return '\n'.join(out)

def run(lines, env=None, inputs=None, call=None, steps=200000, shared=(), trace=False):
    src = translate(lines, shared, trace)
    g = {'OUT': [], 'TR': [], 'INP': list(inputs or []), 'len': len, '_sqrt': lambda x: x ** 0.5, 'int': int, 'str': str}
    g.update(env or {})
    try:
        exec(compile(src, '<pseudo>', 'exec'), g)
        if call: exec(call, g)
    except Exception as e:
        raise RuntimeError('%s\n---\n%s' % (e, src))
    return g
