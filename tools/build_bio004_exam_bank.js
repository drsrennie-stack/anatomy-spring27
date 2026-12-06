/* Build exam-bank.js for exam-simulator.html (BIO 004 Human Anatomy).
   Run from the repo root:  node tools/build_bio004_exam_bank.js

   Sources
     bio004-card-bank.js            multiple choice (DOK 2 and 3 only, lecture competencies)
     cards/exam-bio004/*.json       authored true or false, matching, brain dump,
                                    and extra DOK 3 multiple choice
     exam-simulator.html            the competency list (module, topic, lecture or lab)

   Ready-made exams
     Every item that belongs to a ready-made exam carries a "forms" list:
       "m3-2"  Module 3, Practice Exam 2
       "c-4"   Cumulative Exam 4
     Each module gets six exams that share no questions: 20 true or false,
     40 multiple choice (half DOK 2, half DOK 3), one matching set and three
     brain dump prompts on different topics. Each exam walks the module's
     competencies before any competency repeats.
     The six cumulative exams draw 4 true or false and 8 multiple choice
     from each module. Their multiple choice comes from questions no module
     exam uses; their true or false is borrowed from a different module
     exam each time, so no two cumulative exams share a question.

   Never hand edit exam-bank.js. Fix the source and rebuild. */
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');

/* ---------- competency list from the simulator page ---------- */
const html = fs.readFileSync(path.join(root, 'exam-simulator.html'), 'utf8');
const a = html.indexOf('window.COMPETENCIES = {');
const b = html.indexOf('</script>', a);
global.window = {};
eval(html.slice(a, b));
const ANAT = window.COMPETENCIES.disciplines.find(d => d.id === 'anatomy');
const COMP = {};           /* "a-61" -> { id, module, topic, name, lecture } */
ANAT.modules.forEach(m => m.topics.forEach(t => t.c.forEach(r => {
  COMP['a-' + r[0]] = { id: 'a-' + r[0], n: r[0], module: 'm' + m.n, topic: t.t, name: r[1], lecture: r[3] === 1 || r[3] === 3 };
})));
const MODS = ['m1', 'm2', 'm3', 'm4', 'm5'];

/* ---------- helpers ---------- */
function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, r) { const x = arr.slice(); for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [x[i], x[j]] = [x[j], x[i]]; } return x; }
const clean = s => String(s == null ? '' : s).replace(/\s*[\u2014\u2013]\s*/g, ', ').replace(/\s+/g, ' ').trim();
const problems = [];

/* ---------- multiple choice from the card bank ---------- */
require(path.join(root, 'bio004-card-bank.js'));
const mc = [];
window.BIO004_CARD_BANK.modules.forEach(m => {
  if (MODS.indexOf(m.id) < 0) return;
  m.topics.forEach(t => t.cards.forEach(c => {
    const comp = COMP['a-' + c.comp];
    if (!comp || !comp.lecture || comp.module !== m.id) return;
    if (!(c.dok === 2 || c.dok === 3)) return;
    if (!Array.isArray(c.options) || c.options.length !== 4 || typeof c.correctIndex !== 'number') return;
    mc.push({
      id: c.id, module: m.id, competency: comp.id, topic: comp.topic, dok: c.dok,
      stem: clean(c.q), options: c.options.map(clean), answer: c.correctIndex,
      why: clean(c.why || c.explanation || c.a),
      rationales: Array.isArray(c.notes) && c.notes.length === 4 ? c.notes.map(clean) : null
    });
  }));
});
const cardMc = mc.length;

/* ---------- authored items ---------- */
const tf = [], matching = [], braindump = [];
const dir = path.join(root, 'cards/exam-bio004');
const seenIds = {};
fs.readdirSync(dir).filter(f => /\.json$/.test(f)).sort().forEach(f => {
  JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).forEach(it => {
    const comp = COMP[it.competency];
    if (!comp) { problems.push(f + ' ' + it.id + ': unknown competency ' + it.competency); return; }
    if (comp.module !== it.module) problems.push(f + ' ' + it.id + ': competency ' + it.competency + ' is in ' + comp.module);
    if (seenIds[it.id]) { problems.push(f + ' ' + it.id + ': duplicate id'); return; }
    seenIds[it.id] = 1;
    const base = { id: it.id, module: comp.module, competency: comp.id, topic: comp.topic };
    if (it.type === 'tf') {
      const marks = (it.statement.match(/\*\*/g) || []).length;
      if (marks !== 2) problems.push(it.id + ': needs exactly one bold term');
      if (it.dok !== 2 && it.dok !== 3) problems.push(it.id + ': DOK ' + it.dok);
      if (!it.isTrue && !(it.correct || []).length) problems.push(it.id + ': false item with no correction');
      tf.push(Object.assign(base, { dok: it.dok, statement: clean(it.statement), term: clean(it.term), isTrue: !!it.isTrue, correct: (it.correct || []).map(clean), why: clean(it.why) }));
    } else if (it.type === 'mc') {
      if (it.options.length !== 4) problems.push(it.id + ': needs 4 options');
      mc.push(Object.assign(base, { dok: it.dok, stem: clean(it.stem), options: it.options.map(clean), answer: it.answer, why: clean(it.why), rationales: it.rationales ? it.rationales.map(clean) : null }));
    } else if (it.type === 'matching') {
      matching.push(Object.assign(base, { title: clean(it.title), pairs: it.pairs.map(p => ({ left: clean(p.left), right: clean(p.right) })) }));
    } else if (it.type === 'bd') {
      braindump.push(Object.assign(base, { dok: 3, prompt: clean(it.prompt), checklist: it.checklist.map(c => ({ text: clean(c.text), keywords: c.keywords.map(k => String(k).toLowerCase().trim()) })) }));
    } else problems.push(it.id + ': unknown type ' + it.type);
  });
});

/* ---------- ready-made exams ---------- */
const FORMS = 6, TF_N = 20, MC_DOK = { 3: 20, 2: 20 }, BD_N = 3;
function tag(it, key) { (it.forms = it.forms || []).push(key); }
const report = {};

/* Deal items to the forms: each form walks the competency list from its own
   starting point, one item per competency, before any competency repeats.
   The forms take turns so they share the best spread evenly. */
function deal(items, perForm, keys, r, owned) {
  const quota = f => Array.isArray(perForm) ? perForm[f] : perForm;
  const byComp = {};
  shuffle(items, r).forEach(it => { if (!owned[it.id]) (byComp[it.competency] = byComp[it.competency] || []).push(it); });
  const comps = Object.keys(byComp).sort((x, y) => COMP[x].n - COMP[y].n);
  const got = keys.map(() => []);
  const ptr = keys.map((_, f) => Math.floor(f * comps.length / keys.length));
  let progress = comps.length > 0;
  while (progress) {
    progress = false;
    for (let f = 0; f < keys.length; f++) {
      if (got[f].length >= quota(f)) continue;
      for (let step = 0; step < comps.length; step++) {
        const c = comps[ptr[f] % comps.length]; ptr[f]++;
        if (!byComp[c].length) continue;
        const it = byComp[c].shift();
        owned[it.id] = 1; got[f].push(it); tag(it, keys[f]); progress = true;
        break;
      }
    }
  }
  return got;
}

const owned = {};
MODS.forEach((m, mi) => {
  const r = rng(4040 + mi);
  const keys = Array.from({ length: FORMS }, (_, f) => m + '-' + (f + 1));
  const lect = it => it.module === m;
  const tfGot = deal(tf.filter(lect), TF_N, keys, r, owned);
  const d3 = deal(mc.filter(it => lect(it) && it.dok === 3), MC_DOK[3], keys, r, owned);
  /* any form short of DOK 3 takes extra DOK 2 so every exam has 40 */
  const d2 = deal(mc.filter(it => lect(it) && it.dok === 2), keys.map((_, f) => 40 - d3[f].length), keys, r, owned);
  /* matching: one set per form */
  const sets = shuffle(matching.filter(lect), r);
  if (sets.length < FORMS) problems.push(m + ': only ' + sets.length + ' matching sets for ' + FORMS + ' exams');
  const matchOf = keys.map((k, f) => { const s = sets[f]; if (s) tag(s, k); return s; });
  /* brain dump: three per form, different topics, none on the matching set's competency */
  const bds = shuffle(braindump.filter(lect), r);
  const usedBd = {};
  const bdOf = keys.map(() => []);
  for (let round = 0; round < BD_N; round++) {
    keys.forEach((k, f) => {
      const topics = bdOf[f].map(x => x.topic);
      const avoid = matchOf[f] ? matchOf[f].competency : null;
      let pick = bds.find(x => !usedBd[x.id] && topics.indexOf(x.topic) < 0 && x.competency !== avoid)
              || bds.find(x => !usedBd[x.id] && x.competency !== avoid);
      if (pick) { usedBd[pick.id] = 1; bdOf[f].push(pick); tag(pick, k); }
    });
  }
  report[m] = keys.map((k, f) => ({ key: k, tf: tfGot[f].length, mc3: d3[f].length, mc2: d2[f].length, match: matchOf[f] ? 1 : 0, bd: bdOf[f].length }));
});

/* cumulative: TF borrowed from module exam ((c + module) mod 6), MC from leftovers */
const cumReport = [];
for (let c = 1; c <= FORMS; c++) {
  const key = 'c-' + c, r = rng(9090 + c);
  let nTf = 0, n3 = 0, n2 = 0;
  MODS.forEach((m, mi) => {
    const src = m + '-' + (((c - 1 + mi) % FORMS) + 1);
    const pool = shuffle(tf.filter(it => it.forms && it.forms.indexOf(src) >= 0), r);
    const seenComp = {};
    pool.filter(it => { if (seenComp[it.competency]) return false; seenComp[it.competency] = 1; return true; })
      .concat(pool).filter((it, i, arr) => arr.indexOf(it) === i).slice(0, 4).forEach(it => { tag(it, key); nTf++; });
  });
  /* multiple choice: 8 per module from questions no module exam uses,
     DOK 3 spread round robin across modules until half the 40 are DOK 3 */
  const left = {};
  MODS.forEach(m => { left[m] = { 3: shuffle(mc.filter(it => it.module === m && it.dok === 3 && !owned[it.id]), r), 2: shuffle(mc.filter(it => it.module === m && it.dok === 2 && !owned[it.id]), r), took: [] }; });
  let want3 = 20, moved = true;
  while (want3 > 0 && moved) {
    moved = false;
    MODS.forEach(m => { if (want3 > 0 && left[m].took.length < 8 && left[m][3].length) { left[m].took.push(left[m][3].shift()); want3--; n3++; moved = true; } });
  }
  MODS.forEach(m => { while (left[m].took.length < 8 && left[m][2].length) { left[m].took.push(left[m][2].shift()); n2++; } left[m].took.forEach(it => { tag(it, key); owned[it.id] = 1; }); });
  /* matching and brain dumps: one set from module c (wrapping), prompts from three other modules */
  const mm = MODS[(c - 1) % MODS.length];
  const setsM = matching.filter(s => s.module === mm);
  const s = setsM[Math.floor((c - 1) / MODS.length) % setsM.length];
  if (s) tag(s, key);
  const bdMods = [1, 2, 3].map(k => MODS[(c - 1 + k) % MODS.length]);
  let nBd = 0;
  bdMods.forEach((bm, k) => {
    const list = braindump.filter(x => x.module === bm && x.competency !== (s && s.competency));
    const pick = list[(c * 3 + k) % list.length];
    if (pick) { tag(pick, key); nBd++; }
  });
  cumReport.push({ key, tf: nTf, mc3: n3, mc2: n2, match: s ? 1 : 0, bd: nBd });
}

/* ---------- checks ---------- */
const all = [].concat(tf, mc, matching, braindump);
const byForm = {};
all.forEach(it => (it.forms || []).forEach(k => (byForm[k] = byForm[k] || []).push(it)));
MODS.forEach(m => {
  const seen = {};
  for (let f = 1; f <= FORMS; f++) (byForm[m + '-' + f] || []).forEach(it => { if (seen[it.id]) problems.push(m + ': ' + it.id + ' in two module exams'); seen[it.id] = 1; });
});
const cseen = {};
for (let c = 1; c <= FORMS; c++) (byForm['c-' + c] || []).filter(it => it.statement || it.stem).forEach(it => { if (cseen[it.id]) problems.push('cumulative: ' + it.id + ' in two cumulative exams'); cseen[it.id] = 1; });
all.forEach(it => { if (it.forms) it.forms = it.forms.filter((k, i, arr) => arr.indexOf(k) === i); });

/* ---------- write ---------- */
const count = (list) => { const o = {}; list.forEach(i => o[i.module] = (o[i.module] || 0) + 1); return JSON.stringify(o); };
const header = `/* =====================================================================
   exam-bank.js
   BIO 004 Human Anatomy, Solano College. Question bank for
   exam-simulator.html, which loads this file automatically when it
   sits beside it.

   GENERATED by tools/build_bio004_exam_bank.js. Do not hand edit.
   Sources: bio004-card-bank.js (multiple choice, DOK 2 and 3, lecture
   competencies) and cards/exam-bio004/*.json (authored items).

   Coverage: MODULES 1 TO 5.
   tf ${tf.length} ${count(tf)}
   mc ${mc.length} (${cardMc} from cards) ${count(mc)}
   matching ${matching.length} ${count(matching)}
   braindump ${braindump.length} ${count(braindump)}
   Ready-made exams: Practice Exams 1 to 6 for each module, Cumulative 1 to 6.
   Built ${new Date().toISOString().slice(0, 10)}.
   ===================================================================== */
`;
const bank = {
  meta: { course: 'BIO 004 Human Anatomy', institution: 'Solano College', discipline: 'anatomy', updated: new Date().toISOString().slice(0, 10),
    forms: { modules: MODS, perModule: FORMS, cumulative: FORMS },
    note: 'Modules 1 to 5. Items in a ready-made exam carry a forms list: m3-2 is Module 3 Practice Exam 2, c-4 is Cumulative Exam 4.' },
  tf, mc, matching, braindump, cards: []
};
fs.writeFileSync(path.join(root, 'exam-bank.js'), header + 'window.EXAM_BANK = ' + JSON.stringify(bank) + ';\n');

console.log('tf', tf.length, count(tf));
console.log('mc', mc.length, '(cards ' + cardMc + ')', count(mc));
console.log('matching', matching.length, count(matching), 'braindump', braindump.length, count(braindump));
Object.keys(report).forEach(m => console.log(m, report[m].map(x => `${x.key}: tf ${x.tf} mc ${x.mc3}+${x.mc2} match ${x.match} bd ${x.bd}`).join(' | ')));
console.log(cumReport.map(x => `${x.key}: tf ${x.tf} mc ${x.mc3}+${x.mc2} match ${x.match} bd ${x.bd}`).join(' | '));
if (problems.length) { console.log('\nPROBLEMS (' + problems.length + ')'); problems.slice(0, 80).forEach(p => console.log(' ', p)); process.exitCode = 1; }
