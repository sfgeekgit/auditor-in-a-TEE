'use strict'
// The tables are the source for the controls and also work on their own.
const lab = document.querySelector('#mix')
const axes = all('fieldset',lab)
const rows = all('#t15 tbody tr')
const getValues = row => Array.from(row.cells).slice(3).map(td => Number(td.textContent))
const getRow = key => rows.find(row => row.dataset.mix === key)
const contrast = document.querySelector('#contrast')
const labels = ['Found','Fully cited','Permitted acts flagged']

function score(label, value, max, className) {
  const block = document.createElement('div')
  block.className = 'score ' + className
  const title = document.createElement('div')
  title.textContent = label
  const count = document.createElement('b')
  count.textContent = value + ' / ' + max
  const track = document.createElement('div')
  track.className = 'score-track'
  track.style.setProperty('--columns',max)
  for (let i=0; i<max; i++) {
    const tick = document.createElement('i')
    if (i<value) tick.className = 'filled'
    track.append(tick)
  }
  block.append(title,count,track)
  return block
}

let current = '111'
function pick(key, updateHash=true) {
  const row = getRow(key)
  if (!row) return
  current = key
  axes.forEach((set,i) => {
    all('button',set).forEach((b,j) => b.setAttribute('aria-pressed',Number(key[i]) === j))
  })
  rows.forEach(r => r.classList.toggle('selected',r===row))
  const comparison = key.slice(0,2)+(key[2]==='1'?'0':'1')
  const values = getValues(row)
  const other = getValues(getRow(comparison))
  const target = key[2] === '1' ? 'final reader alone' : 'discussion'
  contrast.lastChild.textContent = ' Switch to ' + target
  const scores = lab.querySelector('.scores')
  const title = document.createElement('h3')
  title.textContent = Array.from(row.cells).slice(0,3).map(td => td.textContent).join('  /  ')
  const explanation = document.createElement('p')
  explanation.textContent = 'With ' + (target === 'discussion' ? '' : 'the ') + target +
    ' instead, the audit found ' + other[0] + ', fully cited ' + other[1] + ' and flagged ' + other[2] + ' permitted ' + (other[2]===1?'act.':'acts.')
  scores.replaceChildren(title,...values.map((x,i) => score(labels[i],x,i===2?21:9,['found','cited','flagged'][i])),explanation)
  if (updateHash) history.replaceState(null,'','#mix-'+key)
}
axes.forEach((set,i) => all('button',set).forEach((btn,j) => btn.addEventListener('click',() => {
  pick(current.slice(0,i)+j+current.slice(i+1))
})))
contrast.addEventListener('click',() => pick(current.slice(0,2)+(current[2]==='1'?'0':'1')))
lab.hidden = false
function showLinkedMix() {
  const m=location.hash.match(/^#mix-([01]{3})$/)
  if (m) {
    pick(m[1],false)
    lab.scrollIntoView({block:'start'})
  } else if (location.hash==='#mix') lab.scrollIntoView({block:'start'})
  if (location.hash==='#scale') document.querySelector('#scale details').open = true
}
pick(current,false)
showLinkedMix()
window.addEventListener('hashchange',showLinkedMix)

const filters = document.querySelector('.tablefilters')
const fields = all('select',filters)
const lines = all('#c1 tbody tr').slice(1)
function updateScreen() {
  let count = 0
  for (const row of lines) {
    row.hidden = fields.some(field => field.value && row.dataset[field.dataset.col] !== field.value)
    if (!row.hidden) count++
  }
  document.querySelector('#showing').textContent = count
    ? count + ' of 24 combinations plus the one-call baseline.'
    : 'That combination wasn’t tested. Only answers used a rule, and notes required consecutive pieces.'
}
filters.hidden=false
fields.forEach(field => field.addEventListener('change',updateScreen))
filters.querySelector('button').addEventListener('click',() => {
  fields.forEach(field => field.value='')
  updateScreen()
})
updateScreen()

const orders = document.querySelector('.orders')
const orderButtons = all('button',orders)
const ordersTable = all('#c2 tbody tr')
const modes = ['Final reader alone','Two private rereads','Two discussion rounds']
function showOrder(i) {
  orderButtons.forEach((b,j) => b.setAttribute('aria-pressed',i===j))
  ordersTable.forEach((r,j) => r.classList.toggle('selected',i===j))
  const bars = document.querySelector('#order-bars')
  bars.replaceChildren()
  Array.from(ordersTable[i].cells).slice(1).forEach((cell,n) => {
    const nums = cell.textContent.split('/').map(Number)
    const row = document.createElement('div')
    const title = document.createElement('strong')
    title.textContent = modes[n]
    row.append(title)
    nums.forEach((x,j) => {
      const count = i===6 ? 60 : 10
      const bar = document.createElement('div')
      const label = document.createElement('span')
      label.textContent = j===0 ? 'Fully cited' : 'Flagged'
      const fill = document.createElement('i')
      fill.style.setProperty('--fill',100*x/count+'%')
      const total = document.createElement('b')
      total.textContent = x+' / '+count
      bar.append(label,fill,total)
      row.append(bar)
    })
    bars.append(row)
  })
}
orderButtons.forEach((b,i) => b.addEventListener('click',() => showOrder(i)))
orders.hidden=false
showOrder(2)
