// Offline checks using the same script loading order as a browser.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

function load(file, href) {
    const listeners = {};
    const scripts = [];
    const window = {location: new URL(href)};
    const document = {
        scripts, baseURI: href, getElementById: () => null,
        createElement: () => ({addEventListener(type, fn) { this['on' + type] = fn; }}),
        body: {appendChild() {}}, head: {appendChild(el) { scripts.push(el); }},
        addEventListener(type, fn, options) { listeners[type] = {fn, options}; }
    };
    const source = fs.readFileSync(path.join(__dirname, '../assets/js', file), 'utf8');
    const run = () => vm.runInNewContext(source, {window, document, location: window.location, URL});
    run();
    return {listeners, scripts, window, run};
}

for (const file of ['webstat-tracker.js', 'plausible.js']) {
    for (const url of ['http://localhost/', 'https://preview.example/', 'https://viterbi-web.usc.edu/~other/']) {
        const tracker = load(file, url);
        assert.equal(tracker.scripts.length, file === 'webstat-tracker.js' && !url.includes('localhost') ? 1 : 0);
        assert.equal(tracker.listeners.click, undefined);
    }
}

assert.equal(load('webstat-tracker.js', 'http://viterbi-web.usc.edu/%7Eyzhao010/').window.wts7.page_name, 'USC/home');

for (const base of ['https://yzhao062.github.io/', 'https://viterbi-web.usc.edu/~yzhao010/']) {
    const {window, scripts, listeners, run} = load('webstat-tracker.js', base + 'lab');
    run();
    assert.equal(scripts.length, 1);
    assert.ok(window.wts7.page_name.endsWith('/lab.html'));
    assert.equal(listeners.click.options.passive, true);
    const calls = [];
    const row = {dataset: {publicationId: 'preprint-agent-risk'}};
    const click = (href, material = '') => {
        const a = {
            href, dataset: {material}, getAttribute() { return null; },
            closest(selector) { return selector === '[data-publication-id]' ? row : selector === '.citation-files' && href.includes('files/citations/'); }
        };
        listeners.click.fn({target: {closest: () => a}});
        assert.equal(a.href, href);
    };
    click('mailto:user@example.org');
    window.wtslog7 = (...args) => calls.push(args[3]);
    for (const [url, category, material] of [
        ['mailto:user@example.org', 'contact_click'],
        [base + 'files/ZHAO_YUE_CV.pdf', 'cv_click'],
        ['https://arxiv.org/pdf/2610.16280', 'pdf_click'],
        ['https://arxiv.org/abs/2610.16280', 'paper_click'],
        ['https://github.com/yzhao062/agent-risk?test=private', 'github_click'],
        ['https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7797978', 'paper_click', 'paper'],
        ['files/citations/preprint-agent-risk.bib', 'bibtex_download'],
        ['files/citations/preprint-agent-risk.json', 'citation_json'],
        ['agent-risk.html', 'project_click', 'project']
    ]) {
        click(url, material);
        assert.deepEqual(calls.splice(0), [category + '/' + row.dataset.publicationId]);
    }
    window.wtslog7 = () => { throw new Error('blocked'); };
    click('mailto:user@example.org');

    const viewer = load('plausible.js', base + 'bib-viewer.html?id=private');
    const emit = (name, id) => viewer.listeners['citation-use'].fn({detail: {name, id}});
    emit('bibtex_view', 'preprint-agent-risk');
    let transform;
    viewer.window.plausible = Object.assign((name, options) => calls.push([name, options.props.paper_id]), {
        init(config) { transform = config.transformRequest; }
    });
    viewer.scripts[0].onload();
    emit('bibtex_copy', 'preprint-agent-risk');
    emit('bibtex_copy', 'untrusted?private');
    assert.deepEqual(calls, [['bibtex_view', 'preprint-agent-risk'], ['bibtex_copy', 'preprint-agent-risk']]);
    assert.equal(transform({u: viewer.window.location.href}).u, base + 'bib-viewer.html');
    assert.equal(transform({u: base + 'index.html?utm_source=test#section'}).u, base + '?utm_source=test');
    assert.equal(transform({u: base + 'lab'}).u, base + 'lab.html');
}

async function checkHistoricalViewer() {
    const read = name => fs.readFileSync(path.join(__dirname, '..', name), 'utf8');
    const {aliases} = JSON.parse(read('data/publication-aliases.json'));
    const source = read('bib-viewer.html').split('<script>')[1].split('</script>')[0];
    const viewer = {document: {addEventListener() {}}};
    vm.runInNewContext(source, viewer);
    const old = '@misc{preprint, title={Same Title}, year={2025}}';
    const published = '@article{published, title={Same Title}, year=2026}';
    const duplicate = '@article{another, title={{Same} Title}, year={2026}}';
    assert.equal(viewer.findBibEntryByTitle([old, published], 'Same Title', 2026), published);
    assert.equal(viewer.findBibEntryByTitle([old], 'Same Title', 2026), null);
    assert.equal(viewer.findBibEntryByTitle([published, duplicate], 'Same Title', 2026), null);
    assert.equal(viewer.findBibEntryByTitle([old, published], 'Same Title'), null);
    assert.equal(viewer.findBibEntryByTitle([old], 'Same Title'), old);
    const library = viewer.splitBibEntries(read('files/yue-zhao.bib'));
    for (const record of JSON.parse(read('data/publications.json'))) {
        const file = 'files/citations/' + record.id + '.bib';
        if (fs.existsSync(path.join(__dirname, '..', file))) {
            const actual = viewer.findBibEntryByTitle(library, record.title, record.year);
            assert.equal(actual && actual.trim(), read(file).trim(), record.id);
        }
    }
    assert.ok(aliases['preprint-catchbench']);
    for (const [oldId, current] of Object.entries(aliases)) {
        const elements = {}, events = [], requests = [];
        const document = {
            addEventListener(type, fn) { if (type === 'DOMContentLoaded') fn(); },
            getElementById(id) {
                return elements[id] ??= {style: {}, addEventListener(type, fn) { this[type] = fn; }};
            },
            dispatchEvent(event) { events.push([event.detail.name, event.detail.id]); }
        };
        const fetch = async name => {
            requests.push(name);
            return {ok: true, text: () => read(name), json: () => JSON.parse(read(name))};
        };
        vm.runInNewContext(source, {
            document, fetch, URLSearchParams, window: {location: {search: '?id=' + oldId}},
            CustomEvent: class { constructor(type, options) { this.detail = options.detail; } },
            navigator: {clipboard: {writeText: async () => {}}}
        });
        await new Promise(setImmediate);
        assert.deepEqual(requests.sort(), ['data/publications.json', 'files/yue-zhao.bib']);
        const expected = read('files/citations/' + current + '.bib').trim();
        assert.equal(elements['bib-content'].textContent.trim(), expected, oldId);
        elements['copy-btn'].click();
        await new Promise(setImmediate);
        assert.deepEqual(events, [['bibtex_view', current], ['bibtex_copy', current]], oldId);
    }
}

checkHistoricalViewer().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
