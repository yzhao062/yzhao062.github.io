// Both mirrors report to the yzhao062.github.io dashboard. Keep the original host and path.
(function () {
    const {protocol, hostname, pathname} = window.location;
    const usc = hostname === "viterbi-web.usc.edu" && pathname.startsWith("/~yzhao010/");
    if (protocol !== "https:" || (!usc && hostname !== "yzhao062.github.io")) return;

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
            fileDownloads: true,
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
                if (event.p && event.p.url) event.p.url = event.p.url.split(/[?#]/)[0];
                return event;
            }
        });
        ready = true;
        pending.splice(0).forEach(([name, id]) => record(name, id));
    };
    document.head.appendChild(script);
})();
