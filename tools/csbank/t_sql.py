"""SQL questions for Databases and SQL, twins of the real Component 2 SQL blocks (2019 Q9, Oct 2020 Q4, Oct 2021 Q4,
2023 Q7, SAM Q3; see docs/cs-c2-replication.md). Every model answer is run on SQLite against the printed rows, and
the rows it returns go into the explanation, so a wrong answer cannot be written in."""
import re, sqlite3
from core import svg_tables, pts
from sql_contexts import C

TOPIC = 'Databases and SQL'
SQ = 'SQL'
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
DATE_NOTE = 'Accept any recognisable date format.'

def ftype(table, f):
    return dict(table[1])[f]

def show(v, t):
    """a value as printed in the paper's table"""
    if t == 'DATE': return '%s/%s/%s' % (v[8:10], v[5:7], v[0:4])
    if t == 'BOOLEAN': return v if isinstance(v, str) else ('TRUE' if v else 'FALSE')
    if t.startswith('NUMERIC') and ',2)' in t: return '%.2f' % v
    if t.startswith('NUMERIC'): return ('%.1f' % v)
    return str(v)

def lit(v, t):
    """a value as written in an SQL command"""
    if t == 'DATE': return "'%s'" % show(v, t)
    if t == 'BOOLEAN': return show(v, t)
    if t.startswith(('INT', 'NUMERIC')): return show(v, t)
    return "'%s'" % str(v).replace("'", "''")

def to_exec(sql):
    return re.sub(r"'(\d\d)/(\d\d)/(\d{4})'", r"'\3-\2-\1'", sql)

class DB:
    def __init__(self, ctx):
        self.ctx, self.c = ctx, sqlite3.connect(':memory:')
        for tb in (ctx['P'], ctx['K']):
            name, fields = tb[0], tb[1]
            self.c.execute('CREATE TABLE %s (%s)' % (name, ', '.join('%s %s' % (f, 'TEXT' if t in ('DATE',) or t.startswith(('CHAR', 'VARCHAR')) else ('INTEGER' if t in ('INT', 'BOOLEAN') else 'REAL')) for f, t in fields)))
            rows = tb[-1]
            for r in rows:
                vals = [(1 if v == 'TRUE' else 0) if t == 'BOOLEAN' else v for v, (f, t) in zip(r, fields)]
                self.c.execute('INSERT INTO %s VALUES (%s)' % (name, ','.join('?' * len(vals))), vals)
    def run(self, sql):
        return self.c.execute(to_exec(sql)).fetchall()

def out_text(rows, types):
    if not rows: raise AssertionError('query returns nothing')
    return '; '.join(', '.join(show(v, t) if t != 'BOOLEAN' else ('TRUE' if v else 'FALSE') for v, t in zip(r, types)) for r in rows)

def figure(ctx, extra=None):
    tabs = []
    for tb in (ctx['P'], ctx['K']):
        tabs.append((tb[0], [f for f, _ in tb[1]], [[show(v, t) for v, (f, t) in zip(r, tb[1])] for r in tb[-1]]))
    if extra: tabs.append(extra)
    return svg_tables(tabs)

def schema_line(tb):
    return '%s (%s)' % (tb[0], ', '.join(f for f, _ in tb[1]))

def stem(ctx, create=False):
    s = ctx['intro'] + ' It contains two tables, ' + ctx['P'][0] + ' and ' + ctx['K'][0] + ':\n' + schema_line(ctx['P']) + '\n' + schema_line(ctx['K'])
    s += '\nSample data from both tables is shown in Figure 1.'
    return s

def tab(ctx, name):
    return ctx['P'] if ctx['P'][0] == name else ctx['K']

# ---------- one builder per kind of ask: (question text, model SQL, scheme rows, check note) ----------
def a_order(ctx, db):
    fields, by, desc, what = ctx['asks']['order'][:4]
    words = ctx['asks']['order'][4] if len(ctx['asks']['order']) > 4 else None
    tb = next(t for t in (ctx['P'], ctx['K']) if by in dict(t[1]))
    if not words:
        words = ('alphabetical order of ' + by) if ftype(tb, by).startswith(('CHAR', 'VARCHAR')) and not desc else (('descending' if desc else 'ascending') + ' order of ' + by)
    q = 'Write an SQL command to output the %s and %s of all %s in %s.' % (fields[0], fields[1], what, words)
    sql = 'SELECT %s FROM %s ORDER BY %s%s' % (', '.join(fields), tb[0], by, ' DESC' if desc else '')
    rows = db.run(sql)
    sch = [['1', 'SELECT %s FROM %s' % (', '.join(fields), tb[0])], ['1', 'ORDER BY %s%s' % (by, ' DESC' if desc else ' (accept ASC)')]]
    return q, sql, sch, out_text(rows, [ftype(tb, f) for f in fields])

def a_text(ctx, db):
    fields, field, value, phrase = ctx['asks']['text']
    tb = next(t for t in (ctx['P'], ctx['K']) if field in dict(t[1]))
    q = 'Write an SQL command to output the %s and %s of all %s.' % (fields[0], fields[1], phrase)
    cond = '%s = %s' % (field, lit(value, ftype(tb, field)))
    sql = 'SELECT %s FROM %s WHERE %s' % (', '.join(fields), tb[0], cond)
    sch = [['1', 'SELECT %s FROM %s' % (', '.join(fields), tb[0])], ['1', 'WHERE ' + cond]]
    return q, sql, sch, out_text(db.run(sql), [ftype(tb, f) for f in fields])

def a_num(ctx, db):
    table, fields, field, op, value, phrase = ctx['asks']['num']
    tb = tab(ctx, table)
    q = 'Write an SQL command to output the %s and %s of all %s.' % (fields[0], fields[1], phrase)
    cond = '%s %s %s' % (field, op, value)
    sql = 'SELECT %s FROM %s WHERE %s' % (', '.join(fields), table, cond)
    sch = [['1', 'SELECT %s FROM %s' % (', '.join(fields), table)], ['1', 'WHERE %s (do not accept quotes around the number)' % cond]]
    return q, sql, sch, out_text(db.run(sql), [ftype(tb, f) for f in fields])

def a_range(ctx, db):
    fields, df, (yy, mm), nf, op, v, phrase = ctx['asks']['range']
    tb = next(t for t in (ctx['P'], ctx['K']) if df in dict(t[1]))
    last = DAYS[mm - 1] + (1 if mm == 2 and yy % 4 == 0 else 0)
    d1, d2 = "'01/%02d/%d'" % (mm, yy), "'%02d/%02d/%d'" % (last, mm, yy)
    q = 'Write an SQL command to output the %s and %s of all %s.' % (fields[0], fields[1], phrase)
    vv = ('%.2f' % v if ftype(tb, nf).startswith('NUMERIC') and ',2)' in ftype(tb, nf) else str(v))
    sql = 'SELECT %s FROM %s WHERE %s BETWEEN %s AND %s AND %s %s %s' % (', '.join(fields), tb[0], df, d1, d2, nf, op, vv)
    sch = [['1', 'SELECT %s FROM %s WHERE %s BETWEEN ... AND ...' % (', '.join(fields), tb[0], df)],
           ['1', 'dates %s and %s, and AND %s %s %s' % (d1, d2, nf, op, vv)],
           ['', 'Accept >= %s AND <= %s in place of BETWEEN. %s' % (d1, d2, DATE_NOTE)]]
    return q, sql, sch, out_text(db.run(sql), [ftype(tb, f) for f in fields])

def a_sub(ctx, db, marks=2):
    pfields, cond, phrase = ctx['asks']['sub']
    P, K = ctx['P'], ctx['K']
    pk, fk = P[2], K[3]
    q = 'Write an SQL command to output the %s and %s of all %s.' % (pfields[0], pfields[1], phrase)
    inner = 'SELECT %s FROM %s WHERE %s' % (fk, K[0], cond)
    sql = 'SELECT %s FROM %s WHERE %s IN (%s)' % (', '.join(pfields), P[0], pk, inner)
    if marks == 3:
        sch = [['1', 'SELECT %s FROM %s' % (', '.join(pfields), P[0])], ['1', 'WHERE %s IN ( ... )' % pk], ['1', '(%s)' % inner]]
    else:
        sch = [['1', 'SELECT %s FROM %s WHERE %s IN' % (', '.join(pfields), P[0], pk)], ['1', '(%s)' % inner]]
    qual = ', '.join('%s.%s' % (P[0], f) if f in dict(K[1]) else f for f in pfields)
    join = 'SELECT %s FROM %s, %s WHERE %s.%s = %s.%s AND %s' % (qual, P[0], K[0], P[0], pk, K[0], fk, cond)
    sch.append(['', 'Accept = in place of IN only if the sub query returns one row. A JOIN is accepted but not expected: ' + join])
    rows = db.run(sql)
    alt = db.run(join.replace('SELECT ', 'SELECT DISTINCT ', 1))
    assert sorted(alt) == sorted(rows), (ctx['id'], rows, alt)
    return q, sql, sch, out_text(rows, [ftype(P, f) for f in pfields])

def a_join(ctx, db):
    fields, cond, phrase = ctx['asks']['join']
    P, K = ctx['P'], ctx['K']
    q = 'Write an SQL command to output the %s, %s and %s of all %s.' % (fields[0], fields[1], fields[2], phrase)
    sql = 'SELECT %s FROM %s, %s WHERE %s.%s = %s.%s AND %s' % (', '.join(fields), K[0], P[0], K[0], K[3], P[0], P[2], cond)
    sch = [['1', 'SELECT %s FROM %s, %s' % (', '.join(fields), K[0], P[0])], ['1', 'WHERE %s.%s = %s.%s AND %s' % (K[0], K[3], P[0], P[2], cond)],
           ['', 'Accept INNER JOIN ... ON %s.%s = %s.%s, or a sub query for the condition.' % (K[0], K[3], P[0], P[2])]]
    types = [ftype(K, f) if f in dict(K[1]) else ftype(P, f) for f in fields]
    return q, sql, sch, out_text(db.run(sql), types)

def a_insert(ctx, db, marks=2):
    table, vals, sentence = ctx['asks']['insert']
    tb = tab(ctx, table)
    q = sentence + ' Write an SQL command to add this %s to the %s table.' % ('record', table)
    v = ', '.join(lit(x, t) for x, (f, t) in zip(vals, tb[1]))
    sql = 'INSERT INTO %s VALUES (%s)' % (table, v)
    db.run(sql)  # it must fit the table
    sch = [['1', 'INSERT INTO %s' % table], ['1', 'VALUES (%s)' % v]] if marks == 2 else [['1', sql]]
    sch.append(['', 'Values in the order of the fields: %s. Accept the field names listed after the table name. %s' % (', '.join(f for f, _ in tb[1]), DATE_NOTE)])
    db.run('DELETE FROM %s WHERE %s = %s' % (table, tb[1][0][0], lit(vals[0], tb[1][0][1])))
    return q, sql, sch, None

def a_update(ctx, db, marks=2):
    table, field, value, kf, key, sentence = ctx['asks']['update']
    tb = tab(ctx, table)
    q = sentence + ' Write an SQL command to make this change.'
    setv, keyv = lit(value, ftype(tb, field)), lit(key, ftype(tb, kf))
    sql = 'UPDATE %s SET %s = %s WHERE %s = %s' % (table, field, setv, kf, keyv)
    before = db.run('SELECT COUNT(*) FROM %s WHERE %s = %s' % (table, kf, keyv))[0][0]
    assert before == 1
    sch = [['1', 'UPDATE %s SET %s = %s' % (table, field, setv)], ['1', 'WHERE %s = %s' % (kf, keyv)]] if marks == 2 else [['1', sql]]
    return q, sql, sch, None

def a_all(ctx, db):
    table, cond, phrase = ctx['asks']['all']
    tb = tab(ctx, table)
    q = 'Write an SQL command to output details of %s, where all the data is required.' % phrase
    sql = 'SELECT * FROM %s WHERE %s' % (table, cond)
    sch = [['1', 'SELECT * FROM %s' % table], ['1', 'WHERE ' + cond]]
    return q, sql, sch, out_text(db.run(sql), [t for f, t in tb[1]])

def a_two(ctx, db):
    """2019 Q9(a): two named fields of every record"""
    P = ctx['P']
    f1, f2 = P[1][1][0], P[1][2][0]
    q = 'Write an SQL command to output only the %s and %s of every record in the %s table.' % (f1, f2, P[0])
    sql = 'SELECT %s, %s FROM %s' % (f1, f2, P[0])
    return q, sql, [['1', 'SELECT %s, %s' % (f1, f2)], ['1', 'FROM ' + P[0]]], out_text(db.run(sql), [P[1][1][1], P[1][2][1]])

def create_rows(tb, pk, marks):
    fields = tb[1]
    body = ', '.join('%s %s%s' % (f, t, ' NOT NULL PRIMARY KEY' if f == pk else '') for f, t in fields)
    model = 'CREATE TABLE %s (%s)' % (tb[0], body)
    money = [f for f, t in fields if t.startswith('NUMERIC') and ',2)' in t]
    boolf = [f for f, t in fields if t == 'BOOLEAN']
    if marks == 4:
        sch = [['1', 'CREATE TABLE %s ( ... ) with every field and a suitable data type and size for each: %s' % (tb[0], ', '.join('%s %s' % (f, t) for f, t in fields))],
               ['1', '%s PRIMARY KEY' % pk], ['1', '%s NOT NULL' % pk]]
        if money: sch.append(['1', '%s NUMERIC(%s) or DECIMAL with 2 decimal places (the 2 must be there)' % (money[0], dict(fields)[money[0]][8:-1])])
        else: sch.append(['1', 'sizes given for every text field: %s' % ', '.join('%s %s' % (f, t) for f, t in fields if t.startswith(('CHAR', 'VARCHAR')))])
    elif marks == 3:
        sch = [['1', 'CREATE TABLE %s ( ... )' % tb[0]], ['1', '%s %s PRIMARY KEY' % (pk, dict(fields)[pk])],
               ['1', 'the other fields with suitable types: %s' % ', '.join('%s %s' % (f, t) for f, t in fields if f != pk)]]
    else:
        sch = [['1', 'CREATE TABLE %s with the four fields and suitable types%s' % (tb[0], (' (BOOLEAN for %s' % boolf[0] + (', a decimal type for %s)' % money[0] if money else ')')) if boolf else '')],
               ['1', '%s PRIMARY KEY' % pk], ['ALT 1', 'sizes given for every text field']]
        sch.insert(0, ['', 'Award one mark for each of the following, up to a maximum of 2 marks.'])
    sch.append(['', 'Model answer: ' + model + '. Accept other sensible types and sizes (for example VARCHAR for CHAR, DATETIME for DATE, INTEGER for INT).'])
    sqlite3.connect(':memory:').execute(model.replace('BOOLEAN', 'INTEGER'))
    return model, sch

def a_create(ctx, db):
    K = ctx['K']
    q = 'Write an SQL command that will create the %s table using appropriate data types and sizes.' % K[0]
    model, sch = create_rows(K, K[2], 4)
    return q, model, sch, None

def a_new(ctx, db, marks=2):
    name, fields, rows, pk, sentence = ctx['asks']['new']
    tb = (name, fields)
    ex = ', '.join('%s %s' % (f, show(v, t)) for (f, t), v in zip(fields, rows[0]))
    q = sentence + ' The fields and an example record are:\n%s\nWrite an SQL command that will create this table using suitable data types.' % ex
    model, sch = create_rows(tb, pk, marks)
    return q, model, sch, None

def a_fk(ctx, db):
    P, K = ctx['P'], ctx['K']
    q = 'Using the tables in Figure 1, explain what is meant by a foreign key.'
    sch = [['1', 'a field in one table that is the primary key of another table: %s in %s is the primary key of %s' % (K[3], K[0], P[0])],
           ['1', 'it links the tables, so each %s record can be matched to its %s record' % (K[0], P[0])]]
    return q, None, sch, None

ASKS = dict(order=(a_order, 1600), text=(a_text, 1580), num=(a_num, 1600), range=(a_range, 1720), sub=(a_sub, 1780), join=(a_join, 1740),
            insert=(a_insert, 1580), update=(a_update, 1640), all=(a_all, 1570), create=(a_create, 1760), new=(a_new, 1700), two=(a_two, 1560))
SUBT = dict(order='SELECT queries', text='SELECT queries', num='SELECT queries', range='SELECT queries', all='SELECT queries', two='SELECT queries',
            sub='Sub queries and joins', join='Sub queries and joins', insert='INSERT and UPDATE', update='INSERT and UPDATE', create='CREATE TABLE', new='CREATE TABLE')

def expl(sql, out, extra=''):
    s = ('Model answer: ' + sql + '.') if sql else ''
    if out: s += ' On the sample data this outputs: ' + out + '.'
    return (s + (' ' + extra if extra else '')).strip()

# the five real block shapes: (source, [(label, kind, kwargs)])
BLOCKS = [
    ('2021 C2 Q4', [('a', 'create', {}), ('b(i)', 'order', {}), ('b(ii)', 'range', {}), ('b(iii)', 'sub', {})]),
    ('2020 C2 Q4', [('a', 'text', {}), ('b', 'num', {}), ('c', 'sub', {}), ('d', 'insert', {}), ('e', 'new', {})]),
    ('2023 C2 Q7', [('a', 'create', {}), ('b(i)', 'insert', {'marks': 1}), ('b(ii)', 'update', {'marks': 1}), ('b(iii)', 'order', {}), ('b(iv)', 'range', {})]),
    ('2019 C2 Q9', [('a', 'two', {}), ('b', 'sub', {'marks': 3}), ('c', 'new', {'marks': 3}), ('d', 'insert', {})]),
    ('SAM C2 Q3', [('a', 'fk', {}), ('b(i)', 'all', {}), ('b(ii)', 'update', {}), ('b(iii)', 'join', {}), ('b(iv)', 'order', {})]),
]

def register(B):
    for i, ctx in enumerate(C):
        db = DB(ctx)
        fig = figure(ctx)
        # one exam block per scenario, cycling through the five real shapes, and a second shape for every other one
        for j in ([i % 5] + ([(i + 2) % 5] if i % 2 == 0 else [])):
            src, plan = BLOCKS[j]
            parts, notes = [], []
            for lab, kind, kw in plan:
                fn = a_fk if kind == 'fk' else ASKS[kind][0]
                q, sql, sch, out = fn(ctx, db, **kw)
                if sql and not any('Model answer' in r[1] for r in sch): sch = sch + [['', expl(sql, out)]]
                parts.append((lab, q, sch))
            B.add(TOPIC, 'SQL blocks', stem(ctx), parts=parts, source=src, style='exam', rating=1760 + (20 if j in (0, 3) else 0), tpl='sql_block_%d' % j, diagram=fig,
                  explanation='Real Component 2 SQL blocks are 10 marks: one mark per clause, so write each clause in full even if the rest is wrong. Sub queries are the expected method for two tables; a JOIN is accepted.')
        # skill drills: every ask on its own
        for kind, (fn, r) in ASKS.items():
            q, sql, sch, out = fn(ctx, db)
            B.add(TOPIC, SUBT[kind], ctx['intro'] + ' Sample data from its two tables is shown in Figure 1.\n' + q, scheme=sch, style='skill', rating=r, tpl='sql_' + kind, diagram=fig,
                  explanation=expl(sql, out))
