import test from 'node:test'
import assert from 'node:assert/strict'
import {mapGroup} from './src/map-group.js'

test('manual folders, tutor assignments, tags and titles take precedence in order',()=>{
  const note={folder:'Personal',tutorUse:'lesson:cs',body:'#lesson #econ\nTest',title:'Edexcel 2025'}
  assert.equal(mapGroup(Object.freeze(note)),'Personal')
  assert.equal(mapGroup({...note,folder:''}),'Computer Science')
  assert.equal(mapGroup({...note,folder:'',tutorUse:''}),'Economics')
  assert.equal(mapGroup({title:note.title}),'Maths')
})
test('legacy notes and shared material',()=>{
  assert.equal(mapGroup({title:'Eduqas June 2024'}),'Computer Science')
  assert.equal(mapGroup({title:'AQA Economics June 2024'}),'Economics')
  assert.equal(mapGroup({title:'Maths and CS',body:'See [[Maths]]'}),'General')
  assert.equal(mapGroup({title:'Brain guide',body:'Read [[Economics]]'}),'General')
})
