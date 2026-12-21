/* Week view chooser for BIO 004 Spring 2027.
   Two pages show the same weeks: course-map.html ("Day by day") and
   course-sequence.html ("Colored boxes"). On a student's first visit a dialog
   shows both and lets them pick. The choice is saved in this browser
   (localStorage key bio004-weekview). A "Week view" switch at the top of both
   pages changes it any time.
   Use: <script src="js/view-choice.js" data-view="map" defer></script>
        (data-view="seq" on course-sequence.html). */
(function () {
  var me = document.currentScript;
  var cur = me && me.getAttribute('data-view');
  if (!cur) return;
  var KEY = 'bio004-weekview';
  var V = {
    map: { url: 'course-map.html', name: 'Day by day', img: 'img/view-choice/day-by-day.jpg',
           alt: 'Preview of the day by day view: each class day written out in full, with its links listed under Before class and In class.',
           what: 'Each class day written out in full, with every link showing.' },
    seq: { url: 'course-sequence.html', name: 'Colored boxes', img: 'img/view-choice/colored-boxes.jpg',
           alt: 'Preview of the colored boxes view: each class day is a short row of colored boxes, pre-work, lecture and lab. One box is open below the row.',
           what: 'Each class day as a short row of colored boxes. Select a box to see what to do.' }
  };
  var other = cur === 'map' ? 'seq' : 'map';
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  if (/[?&]choose\b/.test(location.search)) saved = null; // ?choose shows the chooser again
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function go(v) { save(v); if (v !== cur) location.href = V[v].url + location.hash; }

  // Saved choice is the other view: open that page instead.
  if (saved === other) { location.replace(V[other].url + location.hash); return; }

  var css = document.createElement('style');
  css.textContent =
    '#vc-bar{display:flex;justify-content:flex-start;align-items:center;gap:10px;flex-wrap:wrap;padding:8px 14px;font:14px/1.3 "Atkinson Hyperlegible",Verdana,system-ui,sans-serif;color:#4A4A4F}' +
    '#vc-bar .vc-l{font-weight:700;color:#1B1B1D}' +
    '#vc-bar [role=group]{display:inline-flex;border:1px solid #1B1B1D}' +
    '#vc-bar button{font:inherit;font-weight:700;min-height:40px;padding:6px 14px;border:0;background:#fff;color:#1B1B1D;cursor:pointer}' +
    '#vc-bar [role=group] button+button{border-left:1px solid #1B1B1D}' +
    '#vc-bar .vc-cmp{background:none;border:0;text-decoration:underline;color:#8B3A2E;font-weight:400;padding:6px 4px}' +
    '#vc-bar button[aria-pressed=true]{background:#1B1B1D;color:#fff}' +
    '#vc-bar button:hover:not([aria-pressed=true]){background:#F4F4F5}' +
    '#vc-bar button:focus-visible,#vc-dlg button:focus-visible{outline:3px solid #8B3A2E;outline-offset:3px}' +
    '#vc-dlg{max-width:920px;width:calc(100% - 32px);border:1px solid #1B1B1D;padding:28px;color:#1B1B1D;background:#fff;font:16px/1.5 "Atkinson Hyperlegible",Verdana,system-ui,sans-serif}' +
    '#vc-dlg::backdrop{background:rgba(27,27,29,.55)}' +
    '#vc-dlg h2{font:700 26px/1.2 "Plus Jakarta Sans",system-ui,sans-serif;margin:0 0 6px}' +
    '#vc-dlg .vc-sub{margin:0 0 20px;color:#4A4A4F}' +
    '#vc-dlg .vc-two{display:grid;grid-template-columns:1fr 1fr;gap:24px}' +
    '#vc-dlg figure{margin:0;display:flex;flex-direction:column;gap:10px}' +
    '#vc-dlg figure img{width:100%;height:220px;object-fit:cover;object-position:top left;border:1px solid #E5E5E7}' +
    '#vc-dlg h3{font:700 18px/1.25 "Plus Jakarta Sans",system-ui,sans-serif;margin:4px 0 0}' +
    '#vc-dlg figcaption p{margin:2px 0 0;font-size:15px;color:#4A4A4F}' +
    '#vc-dlg .vc-pick{margin-top:auto;min-height:44px;padding:10px 16px;border:1px solid #8B3A2E;background:#8B3A2E;color:#fff;font:700 15px/1 "Atkinson Hyperlegible",Verdana,sans-serif;cursor:pointer}' +
    '#vc-dlg .vc-pick:hover{background:#6F2D23}' +
    '#vc-dlg .vc-how{margin:22px 0 0;padding-top:14px;border-top:1px solid #E5E5E7;font-size:15px}' +
    '#vc-dlg .vc-later{margin-top:12px;min-height:44px;padding:8px 14px;border:1px solid #1B1B1D;background:#fff;color:#1B1B1D;font:700 14px/1 "Atkinson Hyperlegible",Verdana,sans-serif;cursor:pointer}' +
    '@media (max-width:700px){#vc-dlg{padding:18px}#vc-dlg .vc-two{grid-template-columns:1fr}#vc-dlg figure img{height:160px}}' +
    '@media print{#vc-bar{display:none}}';
  document.head.appendChild(css);

  function bar() {
    var b = document.createElement('div');
    b.id = 'vc-bar';
    b.innerHTML = '<span class="vc-l" id="vc-lab">Week view</span><div role="group" aria-labelledby="vc-lab">' +
      ['map', 'seq'].map(function (v) {
        return '<button type="button" data-v="' + v + '" aria-pressed="' + (v === cur) + '">' + V[v].name + '</button>';
      }).join('') + '</div><button type="button" class="vc-cmp">Compare the two</button>';
    b.addEventListener('click', function (e) {
      if (e.target.closest('.vc-cmp')) { dialog(); return; }
      var t = e.target.closest('button[data-v]');
      if (t) go(t.getAttribute('data-v'));
    });
    var calm = document.getElementById('ls-calm-bar');
    if (calm) { calm.style.justifyContent = 'space-between'; calm.insertBefore(b, calm.firstChild); b.style.padding = '0'; }
    else document.body.insertBefore(b, document.body.firstChild.nextSibling);
  }

  function dialog() {
    if (typeof HTMLDialogElement !== 'function') { save(cur); return; }
    var old = document.getElementById('vc-dlg');
    if (old) { old.showModal(); var f = old.querySelector('.vc-pick'); if (f) f.focus(); return; }
    var d = document.createElement('dialog');
    d.id = 'vc-dlg';
    d.setAttribute('aria-labelledby', 'vc-h');
    d.innerHTML = '<h2 id="vc-h">How do you want to see your week?</h2>' +
      '<p class="vc-sub">Both views show the same classes, dates and links. Pick the one that is easier for you to read.</p>' +
      '<div class="vc-two">' + ['map', 'seq'].map(function (v) {
        return '<figure><img src="' + V[v].img + '" alt="' + V[v].alt + '"><figcaption><h3>' + V[v].name + '</h3><p>' + V[v].what + '</p></figcaption>' +
          '<button type="button" class="vc-pick" data-v="' + v + '">Use ' + V[v].name.toLowerCase() + '</button></figure>';
      }).join('') + '</div>' +
      '<p class="vc-how"><b>Changed your mind later?</b> Use the <b>Week view</b> switch at the top of the page. Your choice is saved on this device.</p>' +
      '<button type="button" class="vc-later">Keep this view for now</button>';
    document.body.appendChild(d);
    d.addEventListener('click', function (e) {
      var t = e.target.closest('button');
      if (!t) return;
      if (t.classList.contains('vc-later')) { save(cur); d.close(); return; }
      var v = t.getAttribute('data-v');
      d.close();
      go(v);
    });
    d.addEventListener('cancel', function () { save(cur); }); // Escape keeps this view
    d.showModal();
    var first = d.querySelector('.vc-pick');
    if (first) first.focus();
  }

  function start() { bar(); if (!saved) dialog(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
