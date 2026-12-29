// Both mirrors report to the yzhao062.github.io dashboard. Keep the original host and path.
(function () {
    const {protocol, hostname, pathname} = window.location;
    const usc = hostname === "viterbi-web.usc.edu" && pathname.startsWith("/~yzhao010/");
    if (protocol !== "https:" || (!usc && hostname !== "yzhao062.github.io")) return;

    // Only rebuild public document identifiers. Never forward an arbitrary query.
    const forums = new Set([
        "0SbD6GdfQZ", "Dz5eZ0Kjjg", "KCd-3Pz8VjM", "caZWUQGPpt", "efJnaeB3vo",
        "ixU7x2HI1q", "pFMULegOTI", "r8IvOsnHchr", "rPgWlvf9X7", "VBjIqgKJ7O"
    ]);
    function destination(name, href) {
        const bare = href.split(/[?#]/)[0];
        if (!href.includes("?") && !href.includes("@")) return bare;
        let link;
        try {
            link = new URL(href);
        } catch {
            return bare;
        }
        if (link.username || link.password) return "";
        if (name !== "Outbound Link: Click" || link.protocol !== "https:") return bare;
        const path = link.origin + link.pathname;
        if (path === "https://openreview.net/forum" || path === "https://openreview.net/pdf") {
            const ids = link.searchParams.getAll("id");
            if (ids.length === 1 && forums.has(ids[0])) return path + "?id=" + ids[0];
        }
        if (path === "https://papers.ssrn.com/sol3/papers.cfm") {
            const ids = link.searchParams.getAll("abstract_id");
            if (ids.length === 1 && ids[0] === "7797978") return path + "?abstract_id=" + ids[0];
        }
        return bare;
    }

    const pending = [];
    let ready = false;
    function record(name, id) {
        if (!ready) {
            pending.push([name, id]);
            return;
        }
        try {
            window.plausible(name, {props: {paper_id: id}});
        } catch {
            // Analytics failures must never change citation or navigation behavior.
        }
    }
    if (pathname.endsWith('/bib-viewer.html')) {
        document.addEventListener('citation-use', ({detail}) => {
            if (detail && ['bibtex_view', 'bibtex_copy'].includes(detail.name)
                && /^[a-z0-9_-]+$/.test(detail.id)) {
                record(detail.name, detail.id);
            }
        });
    }

    const script = document.createElement("script");
    script.async = true;
    script.src = "https://plausible.io/js/pa-AZ5GBk5yeW0PXjp2EI25-.js";
    script.onload = function () {
        window.plausible.init({
            formSubmissions: false,
            outboundLinks: true,
            // SDK v37 replaces its defaults when extensions are specified.
            fileDownloads: {fileExtensions: [
                "pdf", "xlsx", "docx", "txt", "rtf", "csv", "exe", "key", "pps", "ppt", "pptx",
                "7z", "pkg", "rar", "gz", "zip", "avi", "mov", "mp4", "mpeg", "wmv", "midi",
                "mp3", "wav", "wma", "dmg", "bib"
            ]},
            transformRequest(event) {
                const page = new URL(event.u);
                page.hash = "";
                const prefix = usc ? "/~yzhao010/" : "/";
                const path = page.pathname.slice(prefix.length);
                if (path === "index.html") page.pathname = prefix;
                if (path === "lab") page.pathname = prefix + "lab.html";
                for (const key of Array.from(page.searchParams.keys())) {
                    if (!["utm_source", "utm_medium", "utm_campaign", "ref", "source"].includes(key)) {
                        page.searchParams.delete(key);
                    }
                }
                event.u = page.href;
                if (event.r) event.r = event.r.split(/[?#]/)[0];
                if (event.p && event.p.url) event.p.url = destination(event.n, event.p.url);
                return event;
            }
        });
        ready = true;
        pending.splice(0).forEach(([name, id]) => record(name, id));
    };
    document.head.appendChild(script);
})();
