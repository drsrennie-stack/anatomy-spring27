// Decide the page breaks of the semester packet before it is printed, so a title always stays with its box and no box is cut.
// node lab-packets/paginate.js page.html   (rewrites the file: adds class "pb" where a page starts, fills in the contents page numbers)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const f = path.resolve(process.argv[2]), b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 730, height: 960 } });
  await p.goto('file://' + f); await p.emulateMedia({ media: 'print' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const log = await p.evaluate(() => {
    const H = 952, log = []; let page = 1;
    const glue = e => e.matches('h2,.day,h4,.sub') || (e.matches('.n') && !e.matches('.q') && e.nextElementSibling && e.nextElementSibling.matches('.g,.c,.n,.sub,h4'));
    for (const s of document.querySelectorAll('.prac')) {
      page++; const start = page, kids = [...s.children], units = [];
      for (let i = 0; i < kids.length;) { let j = i; while (j < kids.length - 1 && glue(kids[j])) j++; units.push([i, j]); i = j + 1; }
      const top = i => kids[i].getBoundingClientRect().top + scrollY, bot = i => kids[i].getBoundingClientRect().bottom + scrollY;
      let base = top(0);
      for (const [i, j] of units) {
        const last = kids[j], split = last.matches('.qs') || (last.matches('.c') && last.querySelector('table, .dl') && bot(j) - top(j) > (last.matches('.reference') ? 230 : 330)), room = H - (top(i) - base);
        const need = split ? top(j) - top(i) + (last.matches('.muscle') ? 250 : 170) : bot(j) - top(i);
        if (need > room) { kids[i].classList.add('pb'); base = top(i); page++; log.push([page, Math.round(room / 9.6)]); }
        if (split && bot(j) - base > H) {
          // cut a long reference chart or the question list between rows
          const rows = last.matches('.qs') ? null : [...last.querySelectorAll('tbody tr')];
          if (rows && rows.length) {
            for (let r of rows) if (r.getBoundingClientRect().bottom + scrollY - base > H) {
              const own = [...r.parentNode.children], at = own.indexOf(r); // at least 3 rows go to the next page
              if (own.length - at < 3 && own.length - 3 >= 3) r = own[own.length - 3];
              const t = r.closest('table'), n = t.cloneNode(false); n.classList.add('pb');
              const cap = document.createElement('caption'); cap.textContent = t.getAttribute('aria-label') + ', continued'; n.append(cap); n.append(t.tHead.cloneNode(true)); const tb = document.createElement('tbody'); n.append(tb);
              let x = r; while (x) { const y = x.nextElementSibling; tb.append(x); x = y; }
              t.after(n); base = n.getBoundingClientRect().top + scrollY; page++; log.push([page, 'cut']); break;
            }
          } else if (!last.matches('.qs')) { kids[i].classList.add('pb'); base = top(i); page++; log.push([page, 'whole']); }
        }
      }
      const e = document.querySelector(`[data-p="${s.id}"]`); if (e) e.textContent = 'page ' + start;
      const over = Math.max(0, Math.ceil((bot(kids.length - 1) - base) / H) - 1); page += over;
    }
    return log;
  });
  fs.writeFileSync(f, '<!DOCTYPE html>' + await p.evaluate(() => document.documentElement.outerHTML)); await b.close(); console.log(JSON.stringify(log));
})();
