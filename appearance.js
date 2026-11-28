/* Appearance: choose between the three looks. Each look has its own sky, accent colour and app icon. */
(function () {
  const A = window.A;
  A.routes.appearance = {
    render() {
      const cur = A.look();
      const cards = Object.keys(A.THEMES).map((id) => {
        const t = A.THEMES[id], on = id === cur;
        const img = t.favicon.replace('192', '512');
        return `<button class="look ${on ? 'on' : ''}" data-act="setLook" data-id="${id}" aria-pressed="${on}">
          <span style="display:flex;gap:16px;align-items:center"><span class="tile"><img src="${img}" alt="" width="120" height="120"></span>
            <span><span style="display:block;font-size:22px;font-weight:700">${t.name}</span><span class="soft" style="display:block;font-size:14px;margin-top:4px;line-height:1.4">${A.esc(t.blurb)}</span></span></span>
          <span class="mini" style="background:${t.sky};border:1px solid rgba(255,255,255,0.12)">
            <span class="mono" style="font-size:11px;letter-spacing:0.12em;color:${t.vars['--muted']}">RATING</span>
            <span class="mono" style="font-size:30px;font-weight:700;color:${t.accent};letter-spacing:-0.03em">1,842</span>
            <span style="height:8px;border-radius:99px;background:rgba(255,255,255,0.12);display:block"><i style="display:block;height:100%;width:64%;border-radius:99px;background:${t.accent}"></i></span>
            <span style="color:${t.vars['--soft']};font-size:13px">Maths. On track for A*</span></span>
          <span class="mono" style="font-size:12px;font-weight:700;letter-spacing:0.1em;color:${on ? 'var(--accent)' : 'var(--muted)'}">${on ? 'IN USE' : 'TAP TO USE'}</span></button>`;
      }).join('');
      return `<section><div class="label">Appearance</div><h1 class="h1" style="margin-top:6px">Pick your look</h1></section>
        <section class="row" style="align-items:stretch">${cards}</section>
        <section class="panel"><h2 class="label">About the app icon</h2><p class="note">Switching a look changes the colours, the logo in the top bar and the browser tab icon straight away. Your iPhone home-screen icon is fixed when you add the app, so it will not change by itself. To use the new icon there, delete the app from your home screen, open the site in Safari, and use Share, then Add to Home Screen again.</p>
          <div><a class="btn ghost sm" href="#/settings">Back to Settings</a></div></section>`;
    }
  };
  A.acts.setLook = (el) => {
    if (!A.THEMES[el.dataset.id]) return;
    A.state.look = el.dataset.id; A.save(); A.applyTheme(); A.render();
  };
})();
