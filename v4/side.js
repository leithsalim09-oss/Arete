/* The side bar on qualis, papers, rounds and the Race sim: what you may use beside a paper, and ChatGPT. It looks like the one in Space (space/windows.js).
   SIDE.show([[attributes, name, icon]]) puts it up with those buttons, ChatGPT and Hide; the page they are on deals with their taps. SIDE.hide() takes it away.
   Hidden with Hide, it is only hidden until you leave the page, so the next quali or paper has it again. The app and the simulator's page both use this. */
(function () {
  const svg = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`, body = document.body;
  const ICON = { sigma: '<path d="M17.500 7V4.500H6.500L13 12l-6.500 7.500h11V17"/>', calc: '<rect x="4" y="2.500" width="16" height="19" rx="3"/><path d="M8 7h8M8 12h.3M12 12h.3M16 12h.3M8 16h.3M12 16h.3M16 16h.3"/>', rough: '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h4"/>', left: '<path d="m14.500 6-6 6 6 6"/>', right: '<path d="m9.500 6 6 6-6 6"/>', gpt: '<path fill="currentColor" stroke="none" d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/>' };
  let bar = null, tab = null, note = null, has = '', timer = 0;
  const tuck = (on, from) => { body.classList.toggle('sidehid', on); bar.inert = on; tab.inert = !on; if (from) (on ? tab : bar.querySelector('.sd-hide')).focus({ preventScroll: true }); };
  const quiet = () => { clearTimeout(timer); if (note) note.remove(); note = null; };
  // the app if it is on this device, as in Space. A page can't ask whether it is, so if nothing took over there is a button for the website. Firefox gets the website
  const chat = (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || /Firefox\//.test(navigator.userAgent)) return; e.preventDefault(); quiet();
    const top = window.parent, web = e.currentTarget.href, ends = () => { top.removeEventListener('blur', gone); window.removeEventListener('blur', gone); document.removeEventListener('visibilitychange', gone); }; let went = false; const gone = () => { went = true; };
    top.addEventListener('blur', gone); window.addEventListener('blur', gone); document.addEventListener('visibilitychange', gone); top.location.href = 'chatgpt://chatgpt.com/';
    timer = setTimeout(() => {
      ends(); if (went || !bar) return; note = document.createElement('div'); note.className = 'sd-note'; note.setAttribute('role', 'status'); note.innerHTML = `Did the ChatGPT app not open?<a href="${web}" target="_blank" rel="noopener noreferrer">Use the website</a>`;
      body.append(note); note.querySelector('a').onclick = () => setTimeout(quiet); timer = setTimeout(quiet, 9000);
    }, 1800);
  };
  const hide = () => { if (!bar) return; quiet(); bar.remove(); tab.remove(); bar = tab = null; has = ''; body.classList.remove('sided', 'sidehid'); };
  const show = (list) => {
    const html = list.map(([at, name, icon]) => `<button ${at} aria-label="${name}">${svg(ICON[icon])}<span>${name}</span></button>`).join('');
    if (bar && html === has) return; const hid = !!bar && body.classList.contains('sidehid'); if (bar) hide(); has = html;
    bar = document.createElement('nav'); bar.className = 'sd'; bar.setAttribute('aria-label', 'Tools');
    bar.innerHTML = `${html}<a href="https://chatgpt.com/" target="_blank" rel="noopener noreferrer" aria-label="Open ChatGPT">${svg(ICON.gpt)}<span>ChatGPT</span></a><button class="sd-hide" aria-label="Hide this bar">${svg(ICON.left)}<span>Hide</span></button>`;
    tab = document.createElement('button'); tab.className = 'sd-tab'; tab.setAttribute('aria-label', 'Show the tools'); tab.innerHTML = svg(ICON.right);
    body.append(bar, tab); body.classList.add('sided'); bar.querySelector('a').onclick = chat; bar.querySelector('.sd-hide').onclick = () => tuck(true, true); tab.onclick = () => tuck(false, true); tuck(hid);
  };
  window.SIDE = { show, hide };
})();
