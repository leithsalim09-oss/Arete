/* Small helpers shared by everything else. All code hangs off one global: A. */
(function () {
  const A = (window.A = window.A || {});
  A.views = {};
  A.acts = {};
  A.forms = {};

  A.esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  A.uid = () => Math.random().toString(36).slice(2, 9) + Date.now().toString(36).slice(-4);
  A.fmt = (n) => (n == null || isNaN(n) ? '--' : Math.round(n).toLocaleString('en-GB'));
  A.clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  A.DAY = 86400000;

  A.dayKey = (t) => {
    const d = new Date(t == null ? Date.now() : t);
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  };
  A.fromKey = (k) => {
    const p = k.split('-').map(Number);
    return new Date(p[0], p[1] - 1, p[2], 12).getTime();
  };
  A.daysBetweenKeys = (a, b) => Math.round((A.fromKey(b) - A.fromKey(a)) / A.DAY);

  // 83456 ms -> "1:23.456"
  A.time = (ms) => {
    ms = Math.max(0, ms);
    const m = Math.floor(ms / 60000), s = Math.floor((ms % 60000) / 1000), c = Math.floor(ms % 1000);
    return m + ':' + String(s).padStart(2, '0') + '.' + String(c).padStart(3, '0');
  };
  // 83456 ms -> "1:23"
  A.clock = (ms) => {
    ms = Math.max(0, ms);
    const h = Math.floor(ms / 3600000), m = Math.floor((ms % 3600000) / 60000), s = Math.floor((ms % 60000) / 1000);
    return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(s).padStart(2, '0');
  };
  A.signed = (n, dp) => {
    const v = dp ? Number(n.toFixed(dp)) : Math.round(n);
    return (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v);
  };
  A.ago = (ts) => {
    if (!ts) return 'never';
    const d = Math.floor((Date.now() - ts) / A.DAY);
    if (d <= 0) return 'today';
    if (d === 1) return 'yesterday';
    if (d < 14) return d + ' days ago';
    if (d < 60) return Math.round(d / 7) + ' weeks ago';
    return Math.round(d / 30) + ' months ago';
  };
  A.plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');

  // seeded random so the sample data is the same every time
  A.rng = (seed) => {
    let a = seed >>> 0;
    return () => {
      a |= 0; a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  };

  A.icons = {
    logo: '<span class="logo-tile" aria-hidden="true"><svg viewBox="0 0 512 512" width="34" height="34"><rect x="112" y="90" width="288" height="40" rx="8" fill="#F7D6CF"/><rect x="150" y="130" width="212" height="26" rx="6" fill="#F7D6CF" fill-opacity="0.88"/><rect x="176" y="156" width="160" height="236" fill="#F7D6CF"/><path d="M212 168 V386 M256 168 V386 M300 168 V386" stroke="#081A21" stroke-width="10" stroke-linecap="round"/><rect x="112" y="392" width="288" height="40" rx="8" fill="#F7D6CF"/></svg></span>',
    flame: '<svg width="16" height="16" viewBox="0 0 24 24" fill="#FFB020" aria-hidden="true"><path d="M12 2c.5 3.5 5.5 5.5 5.5 11a5.5 5.5 0 0 1-11 0c0-2.2 1-3.8 2.5-5 .2 1.8 1 2.8 2 3C10.5 8 10.5 5 12 2z"/></svg>',
    hourglass: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h12M6 21h12M7 3v4l5 5-5 5v4M17 3v4l-5 5 5 5v4"/></svg>',
    gear: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3h0a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5h0a1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8v0a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>'
  };
})();
