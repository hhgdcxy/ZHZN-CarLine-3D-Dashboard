import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {entryView,backAction} from '../src/navigation.js'

test('The default page and offline opening screen both start on the campus',()=>{
  for(const hash of ['', '#campus', '#unknown'])assert.equal(entryView(hash),'campus')
  assert.equal(entryView('#assembly'),'assembly')
  assert.equal(entryView('#studio'),'studio')
  for(const file of ['src/screen.html','index.html']){
    const markup=readFileSync(file,'utf8').split('<script>')[0]
    const heading=markup.match(/<h1 id="aerialHeading">([^<]+)<\/h1>/)[1]
    assert.ok(markup.includes('<title>'+heading+'</title>'))
    assert.match(markup,/<div id="loader">.*加载厂区与设备模型/)
    assert.doesNotMatch(markup,/<section id="campusBoard"[^>]*\bhidden\b/)
    assert.match(markup,/<section id="board"[^>]*\bhidden\b/)
  }
})

test('Escape leaves the campus home in place and backs out of nested views in order',()=>{
  assert.equal(backAction({campus:0}),null)
  assert.equal(backAction({campus:0,clean:true}),'clean')
  assert.equal(backAction({campus:2,trace:{}}),'endTrace')
  for(const campus of [-1,1,2,3,4,5,6,7,8,9])assert.equal(backAction({campus}),'bird')
  const station={campus:-1,focus:true,single:true}
  assert.equal(backAction({...station,explode:true}),'extra')
  assert.equal(backAction({...station,hub:true}),'wheel')
  assert.equal(backAction(station),'overview')
  assert.equal(backAction({campus:-1,zone:3}),'overview')
})
