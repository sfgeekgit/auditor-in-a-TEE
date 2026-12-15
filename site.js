'use strict'
const all = (selector, parent = document) => Array.from(parent.querySelectorAll(selector))

// Keep the printed version and the no-script version readable in full.
for (const thread of all('div.chat')) {
  const buttons = thread.querySelector('.controls')
  const rounds = all('.round', thread)
  const labels = ['All messages', ...rounds.map(r => r.querySelector('header b').textContent)]
  for (const [i,label] of labels.entries()) {
    const button = document.createElement('button')
    button.textContent = label
    button.setAttribute('aria-pressed', i === 0)
    button.addEventListener('click', () => {
      for (const other of buttons.children) other.setAttribute('aria-pressed', other === button)
      rounds.forEach((round,j) => round.hidden = i !== 0 && i !== j + 1)
    })
    buttons.append(button)
  }
  buttons.setAttribute('role', 'group')
  buttons.setAttribute('aria-label','Messages by round')
  buttons.hidden = false
}

for (const q of all('.quiz')) {
  q.hidden = false
  for (const btn of all('button',q)) btn.addEventListener('click', () => {
    for (const other of all('button',q)) other.setAttribute('aria-pressed', other === btn)
    q.querySelector('.response').textContent = btn.dataset.reply
  })
}

const cap = document.querySelector('#cap')
if (cap) {
  function updateLedger() {
    const keep = cap.checked
    document.querySelector('.ledger').classList.toggle('under',!keep)
    document.querySelector('#fraction').textContent = (keep ? 640 : 430) + ' ÷ 3,260.4'
    document.querySelector('#ratio').textContent = keep ? '19.63%' : '13.19%'
    document.querySelector('#capnote').textContent = keep
      ? 'With CAP-17, the lab clears its target by 4.63 percentage points.'
      : 'Without CAP-17, the lab falls 1.81 percentage points short.'
  }
  cap.addEventListener('change',updateLedger)
  updateLedger()
}

const search = document.querySelector('#search')
if (search) {
  document.querySelector('.filters').hidden = false
  const choices = all('.filters button')
  const cards = all('.chatcard')
  function filter() {
    const model = choices.find(btn => btn.getAttribute('aria-pressed') === 'true').textContent
    let count = 0
    for (const card of cards) {
      card.hidden = (model !== 'All chats' && card.dataset.model !== model) ||
        !card.textContent.toLowerCase().includes(search.value.trim().toLowerCase())
      if (!card.hidden) count++
    }
    document.querySelector('#chatcount').textContent = count === cards.length ? '' :
      count ? count + ' of ' + cards.length + ' chats' : 'No matches. Try a different title or select all chats.'
  }
  for (const button of choices) button.addEventListener('click', () => {
    for (const other of choices) other.setAttribute('aria-pressed', other === button)
    filter()
  })
  search.addEventListener('input',filter)
  filter()
}

const deal = document.querySelector('#deal')
if (deal) {
  const groups = all('fieldset',deal)
  const sheets = all('.sheet',deal)
  function distribute() {
    const [near, dealt] = groups.map(g => g.querySelector('button:last-child').getAttribute('aria-pressed') === 'true')
    const clues = near ? [4,5,6] : [1,4,7]
    sheets.forEach((s,i) => {
      const page = (dealt ? (i % 3) * 3 + Math.floor(i/3) : i) + 1
      s.textContent = page
      s.classList.toggle('hot', clues.includes(page))
      s.setAttribute('aria-label', 'Page ' + page + (clues.includes(page) ? ', evidence' : ''))
    })
    document.querySelector('#whoknows').textContent = near !== dealt
      ? 'Reader ' + (near ? '2' : '1') + ' has all three clues. One reader can make the connection.'
      : 'Pages ' + clues[0] + ', ' + clues[1] + ' and ' + clues[2] + ' went to three different readers. No reader has the whole story.'
  }
  for (const group of groups) {
    for (const choice of all('button',group)) choice.addEventListener('click', () => {
      for (const other of all('button',group)) other.setAttribute('aria-pressed',other === choice)
      distribute()
    })
  }
  distribute()
  deal.querySelector('.switches').hidden = false
}

const quote = document.querySelector('#quote')
if (quote) {
  const record = document.querySelector('.specimen p').textContent
  const answer = document.querySelector('#quote-answer')
  const check = () => {
    const txt = quote.value.trim().replace(/\s+/g,' ')
    const hit = txt && record.includes(txt)
    answer.textContent = !txt ? 'Enter words to check.' : hit ? 'Found in the example record.' : 'Not found as written.'
    answer.classList.toggle('miss',!hit)
  }
  for (const example of all('#check button')) example.addEventListener('click',() => {
    quote.value = example.textContent
    check()
  })
  quote.addEventListener('input',check)
  check()
  document.querySelector('#check .controls').hidden = false
}

for (const button of all('.template .copy')) {
  if (navigator.clipboard) button.hidden = false
  button.addEventListener('click',async () => {
    const code = button.closest('details').querySelector('code')
    try {
      await navigator.clipboard.writeText(code.textContent)
      button.textContent='Copied!'
    } catch {
      window.getSelection().selectAllChildren(code)
      button.textContent='Text selected'
    }
    setTimeout(() => button.textContent='Copy text',2000)
  })
}
function revealAnchor() {
  const el=document.getElementById(location.hash.slice(1))
  if (el && el.tagName === 'DETAILS') el.open = true
}
revealAnchor()
window.addEventListener('hashchange',revealAnchor)

const archive = document.querySelector('.archive')
if (archive) {
  const query = archive.querySelector('input')
  const selects = all('select',archive)
  const groups = all('.batchgroup',archive).map(group => ({
    group,
    counter:group.querySelector('summary b'),
    title:group.querySelector('summary span').textContent.toLowerCase(),
    rows:all('li',group).map(item => ({item,words:item.textContent.toLowerCase()}))
  }))
  function findRuns(save=true) {
    let count=0
    const term=query.value.trim().toLowerCase()
    for(const {group,counter,title,rows} of groups) {
      let matches=0
      const titleHit = title.includes(term)
      for(const {item,words} of rows) {
        item.hidden = (!titleHit && !words.includes(term)) ||
          selects.some(field=>field.value && item.dataset[field.dataset.col] !== field.value)
        if (!item.hidden) matches++
      }
      counter.textContent = matches
      group.hidden = !matches
      count += matches
    }
    if (save) {
      const state=new URLSearchParams()
      if (term) state.set('search',query.value)
      for (const sel of selects) if(sel.value) state.set(sel.dataset.col,sel.value)
      history.replaceState(null,'',location.pathname+location.search+(state.size ? '#'+state : ''))
    }
    archive.querySelector('#matches').textContent = count
      ? count + (count===1 ? ' folder' : ' folders') : 'No matches. Try fewer filters.'
  }
  query.addEventListener('input',findRuns)
  for(const select of selects) select.addEventListener('change',findRuns)
  archive.querySelector('button').addEventListener('click',() => {
    query.value=''
    for(const select of selects) select.value=''
    groups.forEach(({group}) => group.open=false)
    findRuns()
  })
  function restoreArchive() {
    const state=new URLSearchParams(location.hash.slice(1))
    query.value=state.get('search')||''
    for(const sel of selects)sel.value=state.get(sel.dataset.col)||''
    findRuns(false)
    if (state.size) {
      const hits = groups.filter(b=>!b.group.hidden)
      if(hits.length===1)hits[0].group.open=true
      archive.querySelector('.tablefilters').scrollIntoView()
    }
  }
  archive.querySelector('.tablefilters').hidden=false
  window.addEventListener('hashchange',restoreArchive)
  restoreArchive()
}

const menu = document.querySelector('.exploremenu')
if (menu) {
  document.addEventListener('click', event => {
    if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false
  })
  document.addEventListener('keydown', event => {
    if (menu.open && event.key === 'Escape') {
      menu.open = false
      menu.querySelector('summary').focus()
    }
  })
  document.addEventListener('focusin', event => {
    if (!menu.contains(event.target)) menu.open = false
  })
}
