// Display only. Preserve manual folders and avoid guessing from incidental
// mentions or links in the note's prose.
const subjects = [
  ['Maths', /\b(maths|mathematics|edexcel|madasmaths|calculus|algebra|trigonometry)\b/i],
  ['Computer Science', /\b(cs|computer science|eduqas)\b/i],
  ['Economics', /\b(econ|economics|microeconomics|macroeconomics|monopoly|globalisation|supply.side|price taking|eval cards)\b/i]
]
function subject(text) {
  const matches = subjects.filter(([,pattern]) => pattern.test(text))
  return matches.length === 1 ? matches[0][0] : ''
}
export function mapGroup(note) {
  if (note.folder) return note.folder
  const tags = (note.body || '').trim().split('\n',1)[0].match(/(?:^|\s)#[\w-]+/g) || []
  return subject(note.tutorUse || '') || subject(tags.join(' ')) ||
    subject(note.title || '') || 'General'
}
