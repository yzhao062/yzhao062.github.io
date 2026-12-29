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
        init(config) {
            transform = config.transformRequest;
            for (const ext of ['bib', 'pdf', 'zip', 'pptx']) assert.ok(config.fileDownloads.fileExtensions.includes(ext));
        }
    });
    viewer.scripts[0].onload();
    emit('bibtex_copy', 'preprint-agent-risk');
    emit('bibtex_copy', 'untrusted?private');
    assert.deepEqual(calls, [['bibtex_view', 'preprint-agent-risk'], ['bibtex_copy', 'preprint-agent-risk']]);
    assert.equal(transform({u: viewer.window.location.href}).u, base + 'bib-viewer.html');
    assert.equal(transform({u: base + 'index.html?utm_source=test#section'}).u, base + '?utm_source=test');
    assert.equal(transform({u: base + 'lab'}).u, base + 'lab.html');
    const track = (url, n = 'Outbound Link: Click') => transform({n, u: base, p: {url}}).p.url;
    const forum = 'https://openreview.net/forum';
    const ssrn = 'https://papers.ssrn.com/sol3/papers.cfm';
    const catalog = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/publications.json'), 'utf8'));
    for (const p of catalog) {
        for (const {type, url} of [{type: 'paper', url: p.paper_url}, ...p.links || []]) {
            if (url && ['paper', 'pdf', 'doi', 'arxiv'].includes(type) && url.includes('?')) {
                assert.equal(track(url + '&token=private#secret'), url, p.id);
            }
        }
    }
    assert.equal(track(forum + '?ref=secret&id=VBjIqgKJ7O'), forum + '?id=VBjIqgKJ7O');
    assert.equal(track('https://openreview.net/pdf?id=%44z5eZ0Kjjg#private'), 'https://openreview.net/pdf?id=Dz5eZ0Kjjg');
    for (const url of [
        forum + '?id=private', forum + '?id=Dz5eZ0Kjjg&id=', forum + '/?id=Dz5eZ0Kjjg',
        ssrn + '?abstract_id=1234', ssrn + '?abstract_id=7797978&abstract_id=7797978',
        'https://openreview.net.example/forum?id=Dz5eZ0Kjjg', 'http://openreview.net/forum?id=Dz5eZ0Kjjg',
        'https://openreview.net:8080/forum?id=Dz5eZ0Kjjg', 'invalid?token=private'
    ]) assert.equal(track(url), url.split('?')[0]);
    assert.equal(track('https://user:secret@openreview.net/forum?id=Dz5eZ0Kjjg'), '');
    assert.equal(track(forum + '?id=Dz5eZ0Kjjg', 'File Download'), forum);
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
        const actual = viewer.findBibEntryByTitle(library, record.title, record.year);
        assert.ok(actual, record.id);
        if (fs.existsSync(path.join(__dirname, '..', file))) {
            assert.equal(actual.trim(), read(file).trim(), record.id);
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
