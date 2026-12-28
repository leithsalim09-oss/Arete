/* Space: the notebook and its three books. It is a page of its own (space/index.html) kept alive under this one, so your place is still there
   when you come back. The two talk by message: grades, finished papers and lessons go in, page counts come out. Its pages are kept on
   this device (IndexedDB, 'arete-notebook') and sync by themselves (space/cloud.js). */
(function () {
  const A = window.A, V = A.v4, HOME = location.origin;
  let frame = null, ready = false, want = {}, post = [];
  const kept = (k, d) => { try { return JSON.parse(localStorage.getItem('arete-space-' + k)) || d; } catch (e) { return d; } }, keep = (k, v) => { try { localStorage.setItem('arete-space-' + k, JSON.stringify(v)); } catch (e) { /* blocked */ } };
  let by = kept('pages', {}), held = new Set(kept('sets', [])), told = {}; // pages on each topic, papers in Space, and each lesson as Space last had it
  V.pagesOn = (id) => by[id] || 0;
  V.pagesTotal = () => { const n = Object.values(by).reduce((a, b) => a + b, 0); return n ? V.plural(n, 'page') : 'Your pages, papers and lessons'; };
  V.inSpace = (id) => held.has(id);
  // what Space says about one topic: marks you gave its loose pages, and the Qualifying papers with it in
  let scored = kept('marks', {}); V.spaceMarks = (id) => ({ marks: (scored.marks || []).filter((x) => x.tid === id), laps: (scored.laps || []).filter((x) => x.tids.includes(id)) });
  V.inSpaceKind = (sid) => /^(maths|cs|econ)$/.test(sid); // the subjects that have a symbol and a book
  const grades = () => { const o = {}; A.state.subjects.forEach((s) => s.topics.forEach((t) => { const g = A.topicGrade(t.id); if (g) o[t.id] = { g: g.g, at: A.topicLevel(g) }; })); return o; };
  const say = (m) => { if (ready) frame.contentWindow.postMessage({ arete: 1, ...m }, HOME); };
  const build = () => { if (frame && had !== names()) { frame.remove(); frame = null; ready = false; } if (!frame) { had = names(); frame = document.createElement('iframe'); frame.id = 'space'; frame.title = 'Space'; frame.allow = 'clipboard-read; clipboard-write; autoplay; fullscreen; encrypted-media; picture-in-picture'; frame.src = 'space/index.html'; document.body.append(frame); } };
  // Space reads the topics once, as it loads, so it starts again if they have changed since
  let had = ''; const names = () => A.state.subjects.map((s) => s.topics.map((t) => t.id + t.name).join()).join(';');
  const on = () => !!frame && frame.classList.contains('on');
  // something was written in Space in the last ten seconds. Areté's own sync waits for a longer gap: reading everything back in the middle of a stroke makes the pen stick
  A.penDown = () => { try { const f = frame.contentWindow; return on() && (f.NB.ink.quiet < 10000 || f.WINS.writing); } catch (e) { return false; } };
  const lessons = () => V.lessonsForSpace(told).then((m) => say({ is: 'lessons', ...m })).catch((e) => console.warn('The lessons did not reach Space.', e));
  const open = async () => {
    const w = want, isLesson = /^l/.test(w.paper || ''); want = {};
    if (isLesson) await lessons(); else if (w.paper) await V.unsent(); // it has to be there before it can be opened
    say({ is: 'open', grades: grades(), ...w }); if (!isLesson) lessons();
  };
  window.addEventListener('message', (e) => {
    const m = e.data; if (!frame || e.source !== frame.contentWindow || e.origin !== HOME || !m || !m.space) return;
    if (m.is === 'ready') { ready = true; post.splice(0).forEach((z) => say({ is: 'paper', set: z })); if (on()) open(); else say({ is: 'away' }); }
    if (m.is === 'pages') { by = m.by; held = new Set([...m.sets, ...post.map((z) => z.id)]); told = m.lessons || {}; keep('pages', by); keep('sets', [...held]); if (m.scored) { scored = m.scored; keep('marks', scored); } }
    if (m.is === 'kept') V.arrived(m.id); // it is on the device, so the copy waiting to go can be dropped (keep.js)
    if (m.is === 'home') location.hash = '#/';
    if (m.is === 'topic' && A.topic(m.id)) location.hash = '#/wheel?t=' + encodeURIComponent(m.id);
    if (m.is === 'lesson') { const l = A.taught.byId(m.id); if (!l) return; if (m.part >= 0) { const me = A.taught.me(l); me.part = m.part; if (m.q >= 0) me.q[m.part] = m.q; } location.hash = '#/lesson?id=' + encodeURIComponent(l.id); }
  });
  // a finished paper goes over even if Space has not been opened yet: it is loaded out of sight to take it
  V.toSpace = (z) => { if (!V.inSpaceKind(z.sid)) return; held.add(z.id); keep('sets', [...held]); if (ready) say({ is: 'paper', set: z }); else { post.push(z); build(); } };
  V.pages.space = 'space';
  A.routes.space = {
    render(q) { const w = q.paper ? { paper: q.paper } : q.page ? { page: q.page } : q.t && A.topic(q.t) ? (q.new ? { fresh: q.t } : { topic: q.t }) : {}; if (!on() || Object.keys(w).length) want = w; return '<div class="bg"></div>'; },
    mount() {
      const w = Object.keys(want).length, was = on(); if (location.hash !== '#/space') history.replaceState(history.state, '', '#/space'); // a link into Space is used once: Areté drawing itself again, a reload or Back mustn't swap the page you are writing on for a new one
      if (was && (!w || !ready)) return; build(); frame.classList.add('on'); if (ready) open(); frame.focus();
    }
  };
  const shell = A.shell;
  A.shell = (name, inner) => { if (on() && A.parseRoute().key !== 'space') { frame.classList.remove('on'); say({ is: 'away' }); } return shell(name, inner); };
})();
