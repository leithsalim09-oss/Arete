/* Which topic is a pasted question on? It learns from the questions already in Areté's bank: how much more often each word, and each
   pair of words, turns up in one topic than in the rest. The rules in question.js nudge it, and stand alone if there is no bank to read.
   Q.ranked(text): [{ id, s }], best first. Q.guess(text): a topic's id, or null when two topics are too close to call. */
(function () {
  const Q = window.Q, SURE = 1, CLEAR = 1.5; // how strong the best one must be, and how far ahead of the next
  const SKIP = new Set('the a an of to in is and for that this be it are with on by as at mark marks question you your must show all stages working solution solutions relying entirely calculator technology not acceptable total hence find given where'.split(' '));
  const SIGNS = [[/∫/g, ' int '], [/√/g, ' sqrt '], [/∑/g, ' sum '], [/π/g, ' pi '], [/θ/g, ' theta '], [/α/g, ' alpha '], [/σ/g, ' sigma '], [/μ/g, ' mu ']];
  // the bank writes x^2 and dy/dx, ChatGPT writes LaTeX: both come out as the same words
  const words = (src) => {
    let s = String(src).toLowerCase().replace(/\\(?:left|right|displaystyle|mathrm|text|operatorname|,|;|!|quad|qquad|big[lr]?)/g, ' ');
    SIGNS.forEach(([a, b]) => { s = s.replace(a, b); });
    s = s.replace(/\\d?frac\s*\{\s*d\s*[a-z]?\s*\}\s*\{\s*d\s*[a-z]\s*\}/g, ' dydx ').replace(/\bd[a-z]\s*\/\s*d[a-z]\b/g, ' dydx ').replace(/\\d?frac/g, ' / ').replace(/\\([a-z]+)/g, ' $1 ')
      .replace(/\be\s*\^/g, ' epow ').replace(/\^\s*\{?\(?\s*(-?\d+)\s*[)}]?/g, ' pow$1 ').replace(/_\s*\{?\(?(\w)/g, ' sub$1 ');
    const l = (s.match(/[a-z][a-z0-9]*|~/g) || []).filter((w) => !SKIP.has(w)).map((w) => w.replace(/(ies|es|s|ing|ed|ation|ate)$/, (m, _, at) => (at > 3 ? '' : m))), out = new Set(l);
    for (let i = 1; i < l.length; i++) out.add(l[i - 1] + '_' + l[i]);
    return [...out];
  };

  const byTopic = new Map(), seen = new Map(); let all = 0, left = null;
  const read = (n) => { // the next n questions of the bank
    if (!left) {
      let bank = []; try { bank = window.parent !== window && window.parent.A.state.questions || []; } catch (_) { /* opened by itself */ }
      left = bank.filter((q) => Q.topic(q.topicId));
    }
    left.splice(0, n).forEach((q) => {
      let t = byTopic.get(q.topicId); if (!t) byTopic.set(q.topicId, t = { n: 0, w: new Map() }); t.n++; all++;
      words([q.q, ...(q.parts || []).map((p) => p.q)].join('\n')).forEach((w) => { t.w.set(w, (t.w.get(w) || 0) + 1); seen.set(w, (seen.get(w) || 0) + 1); });
    });
    return left.length;
  };
  const later = () => { if (read(250)) setTimeout(later, 40); }; setTimeout(later, 2500); // a little at a time, so nothing stutters

  Q.ranked = (src) => {
    read(Infinity); const rules = Q.rules(src); if (all < 200) return rules.map((r) => ({ id: r.id, s: r.n * SURE }));
    const l = words(src).filter((w) => (seen.get(w) || 0) > 1); if (!l.length) return [];
    return [...byTopic].map(([id, t]) => {
      let s = 0, clue = 0; l.forEach((w) => { const share = seen.get(w) / all, here = ((t.w.get(w) || 0) + 1.2 * share) / (t.n + 1.2), v = Math.log(here / share); if (v > 1.5 && !w.includes('_')) clue++; s += Math.max(-1.2, v) * (w.includes('_') ? 0.6 : 1); });
      const rule = rules.some((r) => r.id === id); return { id, clue: clue + (rule ? 2 : 0), s: s / Math.sqrt(l.length + 3) + 0.08 * Math.log(t.n) + (rule ? 0.7 : 0) };
    }).sort((a, b) => b.s - a.s);
  };
  Q.guess = (src) => { const [a, b] = Q.ranked(src); return a && a.s >= SURE && !(a.clue < 2) && (!b || a.s - b.s >= CLEAR) ? a.id : null; };
})();
