/* The side bar on qualis, papers, rounds and the Race sim: what you may use beside a paper, and Claude. It looks like the one in Space (space/windows.js).
   SIDE.show([[attributes, name, icon]]) puts it up with those buttons, Claude and Hide; the page they are on deals with their taps. SIDE.hide() takes it away.
   Hidden with Hide, it is only hidden until you leave the page, so the next quali or paper has it again. The app and the simulator's page both use this. */
(function () {
  const svg = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`, body = document.body;
  const ICON = { sigma: '<path d="M17.500 7V4.500H6.500L13 12l-6.500 7.500h11V17"/>', calc: '<rect x="4" y="2.500" width="16" height="19" rx="3"/><path d="M8 7h8M8 12h.3M12 12h.3M16 12h.3M8 16h.3M12 16h.3M16 16h.3"/>', rough: '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h4"/>', left: '<path d="m14.500 6-6 6 6 6"/>', right: '<path d="m9.500 6 6 6-6 6"/>', claude: '<path fill="currentColor" stroke="none" d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/>' };
  let bar = null, tab = null, note = null, has = '', timer = 0;
  const tuck = (on, from) => { body.classList.toggle('sidehid', on); bar.inert = on; tab.inert = !on; if (from) (on ? tab : bar.querySelector('.sd-hide')).focus({ preventScroll: true }); };
  const quiet = () => { clearTimeout(timer); if (note) note.remove(); note = null; };
  // the app if it is on this device, as in Space. A page can't ask whether it is, so if nothing took over there is a button for the website. Firefox gets the website
  const chat = (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || /Firefox\//.test(navigator.userAgent)) return; e.preventDefault(); quiet();
    const top = window.parent, web = e.currentTarget.href, ends = () => { top.removeEventListener('blur', gone); window.removeEventListener('blur', gone); document.removeEventListener('visibilitychange', gone); }; let went = false; const gone = () => { went = true; };
    top.addEventListener('blur', gone); window.addEventListener('blur', gone); document.addEventListener('visibilitychange', gone); top.location.href = 'claude://claude.ai/new';
    timer = setTimeout(() => {
      ends(); if (went || !bar) return; note = document.createElement('div'); note.className = 'sd-note'; note.setAttribute('role', 'status'); note.innerHTML = `Did the Claude app not open?<a href="${web}" target="_blank" rel="noopener noreferrer">Use the website</a>`;
      body.append(note); note.querySelector('a').onclick = () => setTimeout(quiet); timer = setTimeout(quiet, 9000);
    }, 1800);
  };
  const hide = () => { if (!bar) return; quiet(); bar.remove(); tab.remove(); bar = tab = null; has = ''; body.classList.remove('sided', 'sidehid'); };
  const show = (list) => {
    const html = list.map(([at, name, icon]) => `<button ${at} aria-label="${name}">${svg(ICON[icon])}<span>${name}</span></button>`).join('');
    if (bar && html === has) return; const hid = !!bar && body.classList.contains('sidehid'); if (bar) hide(); has = html;
    bar = document.createElement('nav'); bar.className = 'sd'; bar.setAttribute('aria-label', 'Tools');
    bar.innerHTML = `${html}<a href="https://claude.ai/new" target="_blank" rel="noopener noreferrer" aria-label="Open Claude">${svg(ICON.claude)}<span>Claude</span></a><button class="sd-hide" aria-label="Hide this bar">${svg(ICON.left)}<span>Hide</span></button>`;
    tab = document.createElement('button'); tab.className = 'sd-tab'; tab.setAttribute('aria-label', 'Show the tools'); tab.innerHTML = svg(ICON.right);
    body.append(bar, tab); body.classList.add('sided'); bar.querySelector('a').onclick = chat; bar.querySelector('.sd-hide').onclick = () => tuck(true, true); tab.onclick = () => tuck(false, true); tuck(hid);
  };
  window.SIDE = { show, hide };
})();
