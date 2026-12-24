// Opens the card page with chosen card files, for check.js
const {chromium} = require('playwright'), path = require('path'), fs = require('fs'), os = require('os');
const DIR = path.join(__dirname, '../../play');
const cardFiles = () => fs.readdirSync(DIR).filter(f => /^cards-.*\.js$/.test(f)).sort();
const tags = files => files.map(f => `<script src="${f}"></script>`).join('\n');
async function open(files, errs = [], opt = {}) {
  const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8').replace('<script src="kinds.js"></script>', (m) => tags((files && files.length ? files : cardFiles()).map(f => path.isAbsolute(f) ? 'file://' + f : f)) + m + "<script>window.CARDTEST = PK;</script>").replace('<head>', `<head><base href="file://${DIR}/">`);
  const tmp = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'cards-')), 'index.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch(), p = await b.newPage(opt);
  p.on('pageerror', e => errs.push('page: ' + e.message + ' ' + ((e.stack || '').match(/cards-[\w-]+\.js:\d+/) || [''])[0])); p.on('console', m => m.type() === 'error' && errs.push('console: ' + m.text()));
  await p.goto('file://' + tmp); return {b, p};
}
module.exports = {open, cardFiles, tags};
