/* Bounties are derived on demand. One unit is a million berries.
   Never write to the save or change Elo, grades or championship points. */
(function () {
  const A = window.A, esc = A.esc;
  const periods = [7, 30, 90], horizon = Math.max(...periods);
  const history = () => Array(horizon + 1).fill(0);
  const total = rows => rows.reduce((sum, row) => {
    row.days.forEach((amount, i) => { sum[i] += amount; });
    return sum;
  }, history());

  A.bountyHistory = (state, now = Date.now()) => {
    const today = A.dayKey(now), byId = new Map();
    const subjects = state.subjects.map((s, index) => {
      const topics = s.topics.map(t => {
        const row = { id: t.id, name: t.name, subject: index, days: history() };
        byId.set(t.id, row);
        return row;
      });
      return { id: s.id, name: s.name, topics };
    });
    // Index zero holds the balance before the oldest selectable day.
    function credit(id, ts, earned, possible) {
      const topic = byId.get(id);
      if (!topic || !Number.isFinite(ts) || ts > now || !(earned > 0) || !Number.isFinite(+earned)) return;
      const age = A.daysBetweenKeys(A.dayKey(ts), today);
      const amount = possible == null ? +earned : Math.min(+earned, +possible);
      if (amount > 0) topic.days[Math.max(0, horizon - age)] += amount;
    }
    const linked = new Set();
    for (const p of state.papers || []) {
      // Papers also produce a rounded rating match per topic. Use actual marks,
      // including partial credit, and never count those matches a second time.
      if (p.matchId) linked.add(p.matchId);
      for (const id of p.matchIds || []) linked.add(id);
      if (p.qres?.length) {
        for (const q of p.qres) credit(q.topicId || p.topicId, p.ts, q.got, q.marks);
      } else credit(p.topicId, p.ts, p.got, p.marks);
    }
    for (const m of state.matches || []) {
      if (m.source !== 'paper' && !linked.has(m.id)) credit(m.topicId, m.ts, m.correct, m.n);
    }
    for (const subject of subjects) {
      for (const { days } of subject.topics) {
        for (let i = 1; i <= horizon; i++) days[i] += days[i - 1];
      }
      subject.days = total(subject.topics);
    }
    return { subjects, topics: [...byId.values()], days: total(subjects) };
  };

  const tiers = [[0,'Rookie'],[50,'Captain'],[200,'Supernova'],[500,'Warlord'],
    [1000,'Emperor'],[4000,'Legendary Pirate'],[5000,'Pirate King']];
  const colors = ['#f5cba9','#b7b3ef','#98d5c1'];
  const symbols = new Map([['maths','∫'],['cs','{ }'],['econ','£']]);
  const money = amount => amount >= 1000 ? '฿' + (amount / 1000) + 'B' : amount ? '฿' + amount + 'M' : '฿0';
  const balance = row => row.days[horizon];
  function milestone(amount) {
    const index = tiers.findIndex(([threshold]) => threshold > amount);
    if (index < 0) return '<div class="goal">Pirate King · Highest title</div>';
    const [target, next] = tiers[index];
    return `<div class="meter"><i style="width:${100 * amount / target}%"></i></div>
      <div class="flex fade goal"><span>${tiers[index - 1][1]}</span><span>${money(target - amount)} to ${next}</span></div>`;
  }

  function chart(row, period, ink, kind) {
    const small = kind === 'spark', values = row.days.slice(-period - 1);
    const start = values[0], end = balance(row), diff = end - start;
    const w = small ? 108 : 360, h = small ? 24 : 100;
    const points = values.map((value, i) => {
      const x = 4 + (w - 8) * i / period;
      const y = diff ? h - 5 - (h - 12) * (value - start) / diff : h * .72;
      return [x.toFixed(2), y.toFixed(2)];
    });
    const path = 'M' + points.join(' L'), last = points.at(-1);
    const color = diff ? ink : '#848488';
    const chartId = 'bounty-' + kind;
    const svg = `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"
      ${small ? 'aria-hidden="true"' : `role="img" aria-label="${money(start)} to ${money(end)} in ${period} days"`}>
      ${small ? '' : `<defs><linearGradient id="${chartId}" x2="0" y2="1">
        <stop stop-color="${color}" stop-opacity=".22"/><stop offset="1" stop-color="${color}" stop-opacity="0"/></linearGradient></defs>
        <path d="M4 20H356M4 50H356M4 80H356" stroke="#ffffff1a" stroke-dasharray="3 5"/>
        <path d="${path} V100H4Z" fill="url(#${chartId})"/>`}
      <path d="${path}" stroke="${color}" fill="none" stroke-width="${small ? 1.5 : 2.3}" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>
      ${small ? '' : `<circle cx="${last[0]}" cy="${last[1]}" r="3.5" fill="${color}"/>`}</svg>`;
    return small ? svg : `<div class="flex"><span>${money(start)}</span><span>${money(end)}</span></div>
      ${svg}<div class="flex"><span>${period} days ago</span><span>Today</span></div>`;
  }

  A.routes.bounty = {
    render: () => `<section id="bounty">
      <div class="flex headline"><h1>My <em>bounty.</em></h1>
        <div class="pills" role="group" aria-label="Progress period">
          ${periods.map(n => `<button data-period="${n}">${n}D</button>`).join('')}
        </div>
      </div>
      <div class="summary box"></div>
      <div class="groups" role="group" aria-label="Filter topics by subject"></div>
      <div class="flex tools"><h2>All topics</h2>
        <div class="flex">
          <input type="search" placeholder="Search topics" aria-label="Search topics">
          <select aria-label="Sort topics"><option value="gain">Biggest gains</option><option value="high">Highest bounty</option>
            <option value="low">Lowest bounty</option><option value="alpha">A to Z</option></select>
        </div>
      </div>
      <div class="box">
        <div class="headrow tiny"><span>Topic</span><span class="trend">Trend</span><span>Bounty</span><span class="period"></span><span></span></div>
        <div class="entries"></div>
        <div class="foot flex"><span class="fade" aria-live="polite"></span>
          <div><button data-page="-1">← Prev</button><button data-page="1">Next →</button></div>
        </div>
      </div>
      <details><summary>How bounties work</summary>
        <p>Earn ฿1M per mark on a submitted paper or per correct answer recorded in other scored sessions. Mixed papers split the marks across topics. Each result counts once.</p>
        <p>Topic totals add up to your subject and overall bounties. The date range changes the gains and graphs. Driver standings stay separate.</p>
        <p>${tiers.map(([n, title]) => title + ' ' + money(n)).join(' · ')}</p>
      </details>
    </section>`,
    mount() {
      const root = document.getElementById('bounty'), find = sel => root.querySelector(sel);
      const data = A.bountyHistory(A.state), { subjects, topics } = data;
      const state = A.ui.bounty ||= { period: 30, subject: -1, term: '', sort: 'gain', page: 0, open: null };
      if (!subjects[state.subject]) state.subject = -1;
      const size = 8, gain = row => balance(row) - row.days[horizon - state.period];
      const delta = row => gain(row) ? `<span class="gain">+${money(gain(row))}</span>` : '<span class="fade">฿0</span>';
      const color = i => colors[i % colors.length];
      const order = {
        gain: (a,b) => gain(b) - gain(a) || balance(b) - balance(a),
        high: (a,b) => balance(b) - balance(a),
        low: (a,b) => balance(a) - balance(b),
        alpha: (a,b) => a.name.localeCompare(b.name, 'en', { numeric: true })
      };
      find('input').value = state.term;
      find('select').value = state.sort;
      find('.groups').innerHTML = subjects.map((s, i) => `
        <button data-sub="${i}" class="box">
          <span class="flex"><span class="subject"><span class="symbol" style="color:${color(i)}">${symbols.get(s.id) || '•'}</span>${esc(s.name)}</span>
          <span class="tiny count">${s.topics.length} topics</span></span>
          <span class="subval flex">${money(balance(s))}<span class="delta"></span></span>
        </button>`).join('');

      function draw() {
        const amount = balance(data);
        root.querySelectorAll('[data-period]').forEach(b => b.setAttribute('aria-pressed', +b.dataset.period === state.period));
        find('.summary').innerHTML = `<div><div class="tiny">Overall bounty</div>
          <div class="sum"><span>฿</span>${A.fmt(amount * 1000000)}</div>
          <div aria-live="polite">${delta(data)} <span class="fade">in ${state.period} days</span></div>
          ${milestone(amount)}
          ${amount ? '' : '<a class="start" href="#/papers">Earn your first bounty with a practice paper →</a>'}
          </div><div class="graph">${chart(data, state.period, colors[0], 'overall')}</div>`;
        root.querySelectorAll('[data-sub]').forEach((button,i) => {
          button.setAttribute('aria-pressed', state.subject === i);
          button.querySelector('.delta').innerHTML = delta(subjects[i]);
        });
        drawRows();
      }

      function drawRows() {
        const subject = subjects[state.subject], query = state.term.trim().toLowerCase();
        const rows = (subject ? subject.topics : topics).filter(t => t.name.toLowerCase().includes(query)).sort(order[state.sort]);
        state.page = A.clamp(state.page, 0, Math.max(0, Math.ceil(rows.length / size) - 1));
        const first = state.page * size;
        find('h2').textContent = subject ? subject.name + ' topics' : 'All topics';
        find('.period').textContent = state.period + 'D gain';
        const visible = rows.slice(first, first + size);
        find('.entries').innerHTML = visible.map((t, i) => {
          const ink = color(t.subject), open = state.open === t.id;
          const code = t.name.match(/^(\d+(?:\.\d+)+)\s+/);
          const name = code ? t.name.slice(code[0].length) : t.name;
          return `<button class="entry" data-entry="${i}" aria-expanded="${open}">
            <span>${esc(name)}<small style="color:${ink}">${esc(subjects[t.subject].name)}${code ? ' · ' + code[1] : ''}</small></span>
            <span class="trend">${chart(t, state.period, ink, 'spark')}</span>
            <span>${money(balance(t))}</span>${delta(t)}<span aria-hidden="true">${open ? '−' : '+'}</span>
          </button>
          ${open ? `<div class="extra">
            <div><div class="flex"><span class="fade">Starting bounty</span>${money(balance(t) - gain(t))}</div>
            <div class="flex"><span class="fade">Earned in ${state.period} days</span>${delta(t)}</div>
            <div class="flex"><span class="fade">Current bounty</span>${money(balance(t))}</div></div>
            <div class="graph">${chart(t, state.period, ink, 'detail')}</div></div>` : ''}`;
        }).join('') || '<p class="empty">No matching topics</p>';
        find('.foot .fade').textContent = rows.length ? `${first + 1}–${first + visible.length} of ${rows.length} topics` : '0 topics';
        find('[data-page="-1"]').disabled = first === 0;
        find('[data-page="1"]').disabled = first + size >= rows.length;
        find('.entries').onclick = e => {
          const button = e.target.closest('[data-entry]');
          if (!button) return;
          const i = +button.dataset.entry, t = visible[i];
          state.open = state.open === t.id ? null : t.id;
          drawRows();
          find(`[data-entry="${i}"]`).focus({preventScroll:true});
        };
      }

      function reset() { state.page = 0; state.open = null; }
      find('input').oninput = e => { state.term = e.target.value; reset(); drawRows(); };
      find('select').onchange = e => { state.sort = e.target.value; reset(); drawRows(); };
      root.onclick = e => {
        const d = e.target.closest('button')?.dataset;
        if (!d) return;
        if (d.period) state.period = +d.period;
        else if (d.sub) {
          state.subject = state.subject === +d.sub ? -1 : +d.sub;
          find('input').value = state.term = '';
        } else if (d.page) {
          state.page += +d.page; state.open = null; drawRows(); return;
        } else return;
        reset(); draw();
      };
      draw();
    }
  };
})();
