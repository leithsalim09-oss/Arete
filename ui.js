/* Page shell, theme, and small drawing helpers. */
(function () {
  const A = window.A;
  A.ui = { dock: false, scope: 'all', book: null, review: null, intervals: [] };
  A.routes = {};

  // Keep the selected topic and timer state in this tab. No YouTube requests until a click.
  A.lessonLinks = (topicId, sub = '', cardTitle = '') => {
    const lessons = A.lessons.filter(l => l.topic === topicId);
    const exact = lessons.filter(l => (l.sub || l.title) === sub);
    const visible = exact.length ? exact : lessons.filter(l => !sub || !l.sub);
    if (!visible.length) return '';
    return '<div class="lesson-links">' + visible.map(l => {
      const path = l.video ? 'watch?v=' + l.video + (l.list ? '&amp;list=' + l.list : '') : 'playlist?list=' + l.list;
      const label = l.title === cardTitle ? l.video ? 'Video lesson' : 'Playlist' : l.title;
      return `<div data-lesson="${A.esc(l.title)}"><span>${A.esc(label)}</span><a class="btn ghost sm" href="https://www.youtube.com/${path}" target="_blank" rel="noopener noreferrer" aria-label="${A.esc(l.teacher)} · ${A.esc(l.title)} on YouTube (new tab)">${A.esc(l.teacher)} <svg aria-hidden="true" width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 13 13 3M4 3h9v9"/></svg></a></div>`;
    }).join('') + '</div>';
  };

  /* ---------- theme ---------- */
  A.ACC = [['Auto', null], ['Lime', '#C6F135'], ['Orange', '#FF5A36'], ['Violet', '#8B7CFF'], ['Teal', '#2DE2C4'], ['Gold', '#FFC83D'], ['Pink', '#FF5C9E'], ['Sky', '#4DB8FF']];
  A.SURF = [
    ['Black', '#07080B', '#0D0F14', '#12151C', '#1B1F28', '#2A2F3A', '#161A22', '#F2F4F8', '#8A93A6', '#C4CAD6'],
    ['Navy', '#060912', '#0B1020', '#10172A', '#18213A', '#2A3556', '#121A30', '#EEF2FB', '#8C98B5', '#C3CCE2'],
    ['Graphite', '#0F1013', '#17181C', '#1E2025', '#26282F', '#383B44', '#1F2127', '#F1F2F4', '#9096A3', '#C6C9D1'],
    ['Forest', '#060C09', '#0B1510', '#101D16', '#182A20', '#2A4235', '#15241B', '#EDF6F0', '#86A092', '#BED0C5'],
    ['Wine', '#0D0709', '#160D10', '#1D1216', '#281A1F', '#40262E', '#211419', '#F8EEF0', '#A38890', '#D3BFC4']
  ];
  // One look now. This only keeps the browser bar colour in step with the page.
  A.applyTheme = () => { const m = document.querySelector('meta[name=theme-color]'); if (m) m.setAttribute('content', '#03080B'); };
  A.logoHtml = () => '<span class="logo-tile" aria-hidden="true"><img src="icon-192-v3.png" alt="" width="34" height="34"></span>';
  A.dockHtml = () => {
    const t = A.state.theme || { acc: 0, surf: 0 };
    const S = A.SURF[t.surf] || A.SURF[0];
    const accent = (A.ACC[t.acc] || A.ACC[0])[1] || S[7];
    const accs = A.ACC.map((a, i) => `<button class="sw ${i === t.acc ? 'on' : ''}" data-act="theme" data-k="acc" data-v="${i}" aria-label="${a[0]} accent" aria-pressed="${i === t.acc}" style="background:${a[1] || S[7]}"></button>`).join('');
    const surfs = A.SURF.map((s, i) => `<button class="sw surf ${i === t.surf ? 'on' : ''}" data-act="theme" data-k="surf" data-v="${i}" aria-label="${s[0]} surface" aria-pressed="${i === t.surf}" style="background:${s[1]}"><i style="background:${s[2]}"></i></button>`).join('');
    return `<div class="dock">${A.ui.dock ? `<div class="pop" role="dialog" aria-label="Theme">
      <div style="display:flex;justify-content:space-between"><span class="label">Accent</span><span class="mono" style="font-size:11px">${A.ACC[t.acc][0]}</span></div>
      <div style="display:flex;flex-wrap:wrap;gap:8px" role="group" aria-label="Accent colour">${accs}</div>
      <div style="display:flex;justify-content:space-between"><span class="label">Surface</span><span class="mono" style="font-size:11px">${S[0]}</span></div>
      <div style="display:flex;flex-wrap:wrap;gap:8px" role="group" aria-label="Surface tone">${surfs}</div>
      <button class="btn ghost sm" data-act="theme-reset">Reset</button></div>` : ''}
      <button class="toggle" data-act="dock" aria-expanded="${A.ui.dock}"><i></i>Theme</button></div>`;
  };

  /* ---------- shell ---------- */
  const NAV = [['home', 'Home', '#/'], ['pitwall', 'Pit wall', '#/pitwall'], ['race', 'Race Simulator', '#/papers'], ['cards', 'Cards', '#/cards'], ['drivers', 'Drivers', '#/drivers'], ['lyceum', 'Lyceum', '#/lyceum'], ['brain', 'Brain', '#/brain'], ['telos', 'Telos', '#/telos']];
  A.shell = (name, inner) => {
    const page = document.body.dataset.page;
    if (page === 'home') return A.galleryHeader(true) + inner;
    if (page === 'brain' && inner.includes('id="vault"')) return '<main class="wrap">' + inner + '</main>';
    if (page !== 'overview') return A.galleryHeader(false) + '<main class="wrap">' + inner + '</main>';
    const st = A.streak();
    const nav = NAV.map((n) => `<a href="${n[2]}" class="${n[0] === name ? 'on' : ''}" ${n[0] === name ? 'aria-current="page"' : ''}>${n[1]}</a>`).join('');
    return `<header class="top"><div class="topin"><a class="brand" href="#/">${A.logoHtml()}<span>Areté</span></a>
      <nav class="nav" aria-label="Main">${nav}</nav>
      <div class="top-r">${A.sync ? A.sync.dotHtml() : ''}<span class="streak">${st} day streak</span>${A.updateButton()}<a class="icon-btn" href="#/settings" aria-label="Settings">${A.icons.gear}</a></div></div></header>
      <main class="wrap">${inner}</main>`;
  };

  A.toast = (msg) => {
    const el = document.createElement('div');
    el.className = 'toast'; el.setAttribute('role', 'status'); el.textContent = msg;
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 2600);
  };

  /* ---------- drawing helpers ---------- */
  A.down = (arr, n) => {
    if (arr.length <= n) return arr;
    const out = [];
    for (let i = 0; i < n; i++) out.push(arr[Math.round((i * (arr.length - 1)) / (n - 1))]);
    return out;
  };
  A.spark = (vals, color, label) => {
    if (vals.length < 2) return '<svg class="spark" viewBox="0 0 200 60" aria-hidden="true"></svg>';
    const mn = Math.min.apply(null, vals), mx = Math.max.apply(null, vals);
    const pts = vals.map((v, i) => ((i * 200) / (vals.length - 1)).toFixed(1) + ',' + (56 - ((v - mn) / (mx - mn || 1)) * 52).toFixed(1)).join(' ');
    return `<svg class="spark" viewBox="0 0 200 60" preserveAspectRatio="none" role="img" aria-label="${A.esc(label || 'Rating trend')}"><polyline fill="none" stroke="${color}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke" points="${pts}"/></svg>`;
  };
  A.pips = (r) => {
    const idx = A.rank(r).idx;
    return '<span class="pips" aria-hidden="true">' + A.RANKS.map((x, i) => `<i class="${i <= idx ? 'on' : ''}"></i>`).join('') + '</span>';
  };
  A.subjectOptions = (sel) => A.state.subjects.map((s) => `<option value="${s.id}" ${s.id === sel ? 'selected' : ''}>${A.esc(s.name)}</option>`).join('');
  A.topicOptions = (subjectId, sel) => {
    const s = A.subject(subjectId);
    if (!s) return '';
    const groups = {};
    s.topics.forEach((t) => { (groups[t.group || 'Topics'] = groups[t.group || 'Topics'] || []).push(t); });
    return Object.keys(groups).map((g) => `<optgroup label="${A.esc(g)}">${groups[g].map((t) => `<option value="${t.id}" ${t.id === sel ? 'selected' : ''}>${A.esc(t.name)}</option>`).join('')}</optgroup>`).join('');
  };
  A.color = (subjectId) => { const s = A.subject(subjectId); return s ? s.color : 'var(--muted)'; };

  // the oval track used on the ticket page and live session
  A.TRACK = 'M110 250 C70 230 70 150 140 120 L300 80 C380 60 440 110 410 160 C385 205 310 195 315 245 C320 295 430 305 500 265 L560 230 C620 195 700 215 690 280 C680 345 560 355 430 345 L230 335 C150 330 150 270 110 250 Z';
})();
