// The connector's card_progress tool: what was answered today, what is due, what is missed most, and nothing is written.
import assert from 'node:assert/strict'
import {makeHandler} from '../../supabase/functions/arete-mcp/index.ts'

const token = 'test'.repeat(8), HOUR = 3600000, RealNow = Date.now
let now = Date.UTC(2026, 11, 28, 15), data
Date.now = () => now
const handler = makeHandler({ARETE_TOKEN: token, ARETE_USER_ID: 'student'}, async (url, opt) => {
  assert.ok(!opt?.method, 'card_progress must only read')
  assert.match(url, /ascent_data\?.*user_id=eq.student/)
  return Response.json([{data}])
})
const call = async (method, params) => (await (await handler(new Request('https://example.invalid/' + token, {method: 'POST', body: JSON.stringify({jsonrpc: '2.0', id: 1, method, params})}))).json()).result
const read = async (args = {}) => { const r = await call('tools/call', {name: 'card_progress', arguments: args}); return (r.isError ? 'ERROR ' : '') + r.content[0].text }
const card = (id, subjectId, topicId, queue, due) => ({id, front: '<b>' + id + '</b>', subjectId, topicId, queue, due})
const t0 = Date.UTC(2026, 11, 28, 4)
data = {
  subjects: [{id: 'econ', name: 'Economics', topics: [{id: 'lab', name: 'The labour market'}, {id: 'el', name: 'Elasticity'}]}, {id: 'cs', name: 'Comp Sci', topics: [{id: 'sql', name: 'Databases and SQL'}]}],
  cards: [card('Monopsony', 'econ', 'lab', 'review', t0 + 72 * HOUR), card('Union', 'econ', 'lab', 'review', t0 - 24 * HOUR), card('PED', 'econ', 'el', 'new', 0), card('Joins', 'cs', 'sql', 'relearn', now + HOUR), card('Tomorrow', 'cs', 'sql', 'review', t0 + 24 * HOUR), card('Off', 'cs', 'sql', 'suspended', 0)],
  revlog: [{c: 'Joins', t: now - HOUR, g: 0, q: 'review'}, {c: 'Joins', t: now - HOUR / 2, g: 2, q: 'relearn'}, {c: 'Union', t: t0 - 1, g: 0, q: 'review'}, {c: 'Monopsony', t: t0, g: 3, q: 'new'}, {c: 'gone', t: now, g: 0, q: 'new'}, {c: 'Union', t: now - 40 * 24 * HOUR, g: 0, q: 'new'}]
}
assert.ok((await call('tools/list')).tools.some((t) => t.name === 'card_progress'))
const all = await read()
assert.match(all, /Answered today: 2 cards/)
assert.match(all, /"Joins" \(Comp Sci: Databases and SQL\): missed, then good/)
assert.match(all, /Started and due again today: 2 cards\n- "Union" \(Economics: The labour market\), overdue\n- "Joins" .*still learning/)
assert.match(all, /"Union" .*missed 1 of 1/) // the one from 40 days ago is left out
assert.match(all, /Economics: 2 answers, 50% not missed/)
assert.ok(!/Tomorrow|"Off"|"PED"|gone/.test(all))
assert.ok(!/Joins/.test(await read({subject: 'econ'})))
assert.match(await read({topic: 'Elasticity'}), /Answered today: 0 cards/)
assert.match(await read({topic: 'nonsense'}), /^ERROR Topic/)
// summer: 4am in London is 3am UTC, and before it is still yesterday
now = Date.UTC(2027, 5, 1, 2, 30)
data.revlog = [{c: 'Union', t: Date.UTC(2027, 4, 31, 3), g: 2, q: 'review'}, {c: 'Joins', t: Date.UTC(2027, 4, 31, 2, 59), g: 2, q: 'review'}]
assert.match(await read(), /Answered today: 1 cards\n- "Union"/)
data = {}
assert.match(await read(), /None yet/)
Date.now = RealNow
console.log('Card progress checks passed')
