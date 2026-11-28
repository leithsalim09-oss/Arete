/* Page shell, theme, and small drawing helpers. */
(function () {
  const A = window.A;
  A.ui = { dock: false, scope: 'all', book: null, review: null, intervals: [] };
  A.routes = {};

  /* ---------- theme ---------- */
  A.ACC = [['Auto', null], ['Lime', '#C6F135'], ['Orange', '#FF5A36'], ['Violet', '#8B7CFF'], ['Teal', '#2DE2C4'], ['Gold', '#FFC83D'], ['Pink', '#FF5C9E'], ['Sky', '#4DB8FF']];
  A.SURF = [
    ['Black', '#07080B', '#0D0F14', '#12151C', '#1B1F28', '#2A2F3A', '#161A22', '#F2F4F8', '#8A93A6', '#C4CAD6'],
    ['Navy', '#060912', '#0B1020', '#10172A', '#18213A', '#2A3556', '#121A30', '#EEF2FB', '#8C98B5', '#C3CCE2'],
    ['Graphite', '#0F1013', '#17181C', '#1E2025', '#26282F', '#383B44', '#1F2127', '#F1F2F4', '#9096A3', '#C6C9D1'],
    ['Forest', '#060C09', '#0B1510', '#101D16', '#182A20', '#2A4235', '#15241B', '#EDF6F0', '#86A092', '#BED0C5'],
    ['Wine', '#0D0709', '#160D10', '#1D1216', '#281A1F', '#40262E', '#211419', '#F8EEF0', '#A38890', '#D3BFC4']
  ];
  // The three looks. Each has its own sky gradient, accent colour and icon.
  A.THEMES = {
    column: { id: 'column', name: 'Column', blurb: 'Deep violet night sky with the Greek column.', sky: 'linear-gradient(160deg, #050811, #130B2E)', page: '#050811', meta: '#050811', accent: '#A99BFF', favicon: 'icon-192.png', apple: 'apple-touch-icon.png', logo: 'svg',
      vars: { '--bg': '#09091A', '--panel': 'rgba(6, 9, 20, 0.6)', '--panel2': 'rgba(9, 8, 26, 0.9)', '--line': 'rgba(255, 255, 255, 0.09)', '--line2': 'rgba(255, 255, 255, 0.17)', '--hover': 'rgba(255, 255, 255, 0.07)', '--text': '#F2F4F8', '--muted': '#A9A5C9', '--soft': '#D2CEEC', '--accent': '#A99BFF', '--onaccent': '#07080B' } },
    tank: { id: 'tank', name: 'Tank', blurb: 'Dark green sky with the green tank artwork.', sky: 'linear-gradient(160deg, #05110B, #0B2E27)', page: '#05110B', meta: '#05110B', accent: '#58E4C1', favicon: 'icon-tank-192.png', apple: 'icon-tank-180.png', logo: 'logo-tank.png',
      vars: { '--bg': '#081A11', '--panel': 'rgba(6, 20, 13, 0.6)', '--panel2': 'rgba(7, 26, 18, 0.9)', '--line': 'rgba(255, 255, 255, 0.09)', '--line2': 'rgba(255, 255, 255, 0.17)', '--hover': 'rgba(255, 255, 255, 0.07)', '--text': '#F2F4F8', '--muted': '#A2C3BD', '--soft': '#C9E8E2', '--accent': '#58E4C1', '--onaccent': '#07080B' } },
    blade: { id: 'blade', name: 'Blade', blurb: 'Black and silver with the sword artwork.', sky: 'linear-gradient(160deg, #050505, #131313)', page: '#050505', meta: '#050505', accent: '#E8E8E8', favicon: 'icon-blade-192.png', apple: 'icon-blade-180.png', logo: 'logo-blade.png',
      vars: { '--bg': '#0C0C0C', '--panel': 'rgba(8, 8, 8, 0.62)', '--panel2': 'rgba(14, 14, 14, 0.92)', '--line': 'rgba(255, 255, 255, 0.09)', '--line2': 'rgba(255, 255, 255, 0.17)', '--hover': 'rgba(255, 255, 255, 0.07)', '--text': '#F2F4F8', '--muted': '#9A9A9A', '--soft': '#CFCFCF', '--accent': '#E8E8E8', '--onaccent': '#07080B' } }
  };
  A.look = () => (A.state && A.THEMES[A.state.look] ? A.state.look : 'column');
  A.applyTheme = () => {
    const t = A.THEMES[A.look()], root = document.documentElement;
    Object.keys(t.vars).forEach((k) => root.style.setProperty(k, t.vars[k]));
    root.style.setProperty('--sky', t.sky); root.style.setProperty('--page', t.page);
    const set = (sel, attr, v) => { const el = document.querySelector(sel); if (el) el.setAttribute(attr, v); };
    set('meta[name=theme-color]', 'content', t.meta); set('link[rel=icon]', 'href', t.favicon); set('link[rel=apple-touch-icon]', 'href', t.apple);
  };
  A.logoHtml = () => { const t = A.THEMES[A.look()]; return t.logo === 'svg' ? A.icons.logo : '<span class="logo-tile"><img src="' + t.logo + '" alt="" width="34" height="34"></span>'; };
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
  const NAV = [['home', 'Home', '#/'], ['book', 'Sessions', '#/book'], ['quali', 'Qualifying', '#/quali'], ['standings', 'Standings', '#/standings'], ['cards', 'Cards', '#/cards'], ['brain', 'Brain', '#/brain'], ['topics', 'Topics', '#/topics']];
  const TAB_ICONS = {
    home: 'M3 11l9-8 9 8v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z',
    book: 'M12 7v5l3 2M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0z',
    quali: 'M5 3v18M5 4h13l-2 4 2 4H5',
    standings: 'M6 20V10M12 20V4M18 20v-7',
    cards: 'M6 7h13v12H6zM9 4h10M4 10v9',
    brain: 'M12 9.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM5 5a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM19 14.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM6.6 8.6l3.7 3.4M13.9 13.2l3.8 1.7',
    topics: 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z',
    settings: 'M4 7h10M18 7h2M4 17h2M10 17h10M14 5v4M8 15v4'
  };
  A.shell = (name, inner) => {
    const st = A.streak();
    const nav = NAV.map((n) => `<a href="${n[2]}" class="${n[0] === name ? 'on' : ''}" ${n[0] === name ? 'aria-current="page"' : ''}>${n[1]}</a>`).join('');
    const tabs = NAV.filter((n) => ['home', 'book', 'quali', 'cards', 'brain'].indexOf(n[0]) >= 0).concat([['settings', 'Settings', '#/settings']]).map((n) => `<a href="${n[2]}" class="${n[0] === name ? 'on' : ''}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${TAB_ICONS[n[0]]}"/></svg>${n[1] === 'Qualifying' ? 'Quali' : n[1]}</a>`).join('');
    return `<header class="top"><a class="brand" href="#/">${A.logoHtml()}<span>ARETÉ</span></a>
      <nav class="nav" aria-label="Main">${nav}</nav>
      <div class="top-r">${A.sync ? A.sync.dotHtml() : ''}<span class="streak">${A.icons.flame}${st} DAY STREAK</span><a class="icon-btn" href="#/telos" aria-label="Telos: your countdown to exams and results">${A.icons.hourglass}</a><a class="icon-btn" href="#/settings" aria-label="Settings">${A.icons.gear}</a></div></header>
      <main class="wrap">${inner}</main><nav class="tabs" aria-label="Tabs">${tabs}</nav>`;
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
