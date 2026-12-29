// The frame owns the calculator's keyboard handling and never writes to Areté's store.
(function (A) {
  const icon =
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="3"/><path d="M8 7h8M8 12h.3M12 12h.3M16 12h.3M8 16h.3M12 16h.3M16 16h.3"/></svg>';
  const panels = new Map();
  let current;

  A.calculatorButton = (place = 'home', label = place === 'paper' ? 'Need a calculator?' : 'Calculator') => {
    return `<button type="button" class="cg-launch" data-act="toggleCalculator" data-place="${place}"
      aria-label="${label}" title="${label}" aria-expanded="${current?.place === place}">${icon}<span>${label}</span></button>`;
  };

  function panelFor(place) {
    if (panels.has(place)) return panels.get(place);
    const paper = place === 'paper';
    const panel = document.createElement('dialog');
    panel.className = 'cg-panel ' + (paper ? 'cg-side' : 'cg-practice');
    panel.setAttribute('aria-label', 'fx-CG100 calculator');
    panel.innerHTML = `<div class="cg-head">${icon}<strong>fx-CG100</strong>
      <span>Calculator</span>
      <button type="button" aria-label="Close calculator">×</button></div>
      <iframe title="fx-CG100" src="cg100-new/index.html${paper ? '#paper' : '#free'}"></iframe>`;
    panel.querySelector('button').onclick = close;
    if (paper) {
      const expand = document.createElement('button');
      expand.className = 'cg-expand';
      expand.textContent = 'Expand';
      expand.onclick = () => {
        expand.textContent = panel.classList.toggle('cg-full') ? 'Split' : 'Expand';
      };
      panel.querySelector('.cg-head span').after(expand);
    }
    panel.addEventListener('cancel', (event) => {
      event.preventDefault();
      close();
    });
    panel.addEventListener('click', (event) => {
      if (event.target === panel) close();
    });
    document.body.append(panel);
    panels.set(place, panel);
    return panel;
  }

  // Keep the question currently at the top in view as the paper changes width.
  function resizePaper(open) {
    const anchor = Array.from(document.querySelectorAll('.ppr-q, [data-leaf]')).find(
      (q) => q.getBoundingClientRect().bottom > 80,
    );
    const before = anchor?.getBoundingClientRect().top;
    document.body.classList.toggle('cg-split', open);
    if (anchor) window.scrollBy(0, anchor.getBoundingClientRect().top - before);
  }

  function close() {
    if (!current) return;
    const { panel, place } = current;
    current = null;
    panel.close();
    panel.classList.remove('cg-full');
    if (place === 'paper') panel.querySelector('.cg-expand').textContent = 'Expand';
    if (place === 'paper') resizePaper(false);
    const trigger = document.querySelector(`[data-act=toggleCalculator][data-place="${place}"]`);
    trigger?.setAttribute('aria-expanded', 'false');
    trigger?.focus({ preventScroll: true });
  }

  A.acts.toggleCalculator = (button) => {
    if (current) return close();
    const place = button.dataset.place;
    const panel = panelFor(place);
    current = { panel, place };
    button.setAttribute('aria-expanded', 'true');
    if (place === 'paper') {
      resizePaper(true);
      panel.show();
    } else {
      panel.showModal();
    }
    panel.querySelector('iframe').focus({ preventScroll: true });
  };

  window.addEventListener('message', (event) => {
    if (
      current &&
      event.origin === location.origin &&
      event.data === 'arete:close-calculator' &&
      event.source === current.panel.querySelector('iframe').contentWindow
    )
      close();
  });
  window.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && current) close();
  });
  window.addEventListener('hashchange', () => {
    close();
    // A new paper gets a clean calculator. Minimise/reopen within one paper keeps the entry.
    // Graphs outlive both: cg100-new/remember.js saves them.
    const side = panels.get('paper');
    if (side) {
      side.remove();
      panels.delete('paper');
    }
  });
})(window.A);
