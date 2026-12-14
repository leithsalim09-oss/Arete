/* Keep the original editor usable if the richer workspace fails to load. */
(function () {
  const A = window.A, classic = A.routes.brain;
  let loading;
  const useClassic = q => q.classic === '1' || loading === 'failed';
  A.routes.brain = {
    render(q, args) {
      if (useClassic(q)) return classic.render(q, args);
      if (A.vaultView) return A.vaultView.render(q, args);
      if (!loading) {
        loading = 'pending';
        const script = document.createElement('script');
        script.src = 'vault/workspace.js';
        for (const name of ['style', 'neural', 'katex.min']) {
          const link = document.createElement('link');
          link.rel = 'stylesheet'; link.href = (name === 'katex.min' ? 'vendor/katex/' : 'vault/') + name + '.css';
          document.head.append(link);
        }
        script.onload = script.onerror = () => {
          if (!A.vaultView) loading = 'failed';
          if (A.parseRoute().key === 'brain') A.render();
        };
        document.head.append(script);
      }
      return '<p class="note" role="status">Opening Brain…</p>';
    },
    mount(q, args) {
      if (useClassic(q)) return classic.mount(q, args);
      if (A.vaultView) A.vaultView.mount(q, args);
    }
  };
})();
