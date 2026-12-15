// Run with node tools/checks/lessons.cjs. No saved state, network or YouTube API.
const assert = require('node:assert/strict');
const A = {};
global.window = {A};
for (const file of ['util','data','lessons','ui','mocks','packs-maths-pure']) require('../../' + file + '.js');
const subjects = A.defaultSubjects();
const titles = new Set();
for (const l of A.lessons) {
  assert(l.topic && subjects.find(s => s.id === l.subject)?.topics.some(t => t.id === l.topic), l.title);
  assert(!titles.has(l.title), 'Ambiguous lesson link ' + l.title);
  titles.add(l.title);
  assert(l.video || l.list, l.title);
  if (l.video) assert.match(l.video, /^[\w-]{11}$/);
  if (l.list) assert.match(l.list, /^PL[\w-]{32}$/);
  const html = A.lessonLinks(l.topic, l.sub || l.title);
  assert(html.includes(l.teacher) && html.includes(l.video || l.list), l.title);
  assert(html.includes('target="_blank" rel="noopener noreferrer"'));
}
for (const mock of A.MOCKS) {
  const subject = subjects.find(s => s.id === mock.subjectId);
  const topics = mock.topics(subject);
  assert(topics.every(Boolean));
  if (mock.subjectId === 'cs') assert(topics.every(t => !A.lessonLinks(t.id)));
  if (mock.ctg === 'econ-feb') assert(topics.every(t => A.lessonLinks(t.id).includes('EconplusDal')));
  if (mock.ctg === 'maths-mid') {
    assert(topics.some(t => t.id === A.parametricArea.topic));
    for (const t of topics) if (!t.name.startsWith('1.8.3 ')) assert(A.lessonLinks(t.id).includes('Bicen Maths'), t.name);
  }
}
const area = A.parametricArea;
const name = subjects.find(s => s.id === 'maths').topics.find(t => t.id === area.topic).name;
const qs = A.SEEDS.packs['maths-pure'].filter(q => q.topic === name && q.subtopic === area.sub && q.style === 'exam');
assert(qs.length > 0);
assert.match(A.lessonLinks(area.topic, area.sub), /watch\?v=lW55do5piCs&amp;list=PL/);
assert(!A.lessonLinks(area.topic, 'Converting to Cartesian').includes(area.title));
console.log('Lesson references, mock subjects and parametric area bank checked');
