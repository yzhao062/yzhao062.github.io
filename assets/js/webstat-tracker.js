// Shared Web-Stat loader to avoid duplicating inline tracker code across pages.
(function () {
    // Skip analytics on local and CI builds. Lighthouse CI audits against
    // localhost, where the tracker endpoint returns 403/CORS errors and sets a
    // third-party cookie, which fails the best-practices budget. Real production
    // hostnames keep the tracker.
    var host = window.location.hostname;
    if (host === "localhost" || host === "127.0.0.1" || host === "[::1]" || host === "") {
        return;
    }

    var accountId = 1866123;
    var styleId = 5;
    var scriptUrl = "https://app.ardalio.com/wts7.js";
    var spanId = "wts" + accountId;

    if (window.__fortisWebStatInitialized) {
        return;
    }
    window.__fortisWebStatInitialized = true;

    var path = location.pathname.replace(/^\/%7[eE]/, "/~");
    var usc = host === "viterbi-web.usc.edu" && path.startsWith("/~yzhao010/");
    var production = usc || host === "yzhao062.github.io";
    var page = path.slice(usc ? "/~yzhao010/".length : 1);
    if (!page || page === "index.html") page = "home";
    if (page === "lab") page = "lab.html";
    if (production && /^[a-z0-9-]+(?:[.]html)?$/.test(page)) {
        window.wts7 = window.wts7 || {};
        window.wts7.page_name = (usc ? "USC/" : "Pages/") + page;
    }

    function category(anchor, url, row) {
        if (url.protocol === "mailto:") return "contact_click";
        if (!["http:", "https:"].includes(url.protocol)) return "";
        if (url.pathname.endsWith("/files/ZHAO_YUE_CV.pdf")) return "cv_click";
        if (/^(www[.])?github[.]com$/.test(url.hostname)) return "github_click";
        if (/[.]pdf$/i.test(url.pathname) ||
            (url.hostname === "arxiv.org" && url.pathname.startsWith("/pdf/"))) return "pdf_click";
        if (anchor.closest(".citation-files")) return url.pathname.endsWith(".bib") ? "bibtex_download" : "citation_json";
        if (anchor.getAttribute("aria-label") === "Project page" || anchor.dataset.material === "project") return "project_click";
        if (anchor.dataset.material === "paper" || (row && (anchor.closest("strong") || anchor.getAttribute("aria-label") === "Paper")) ||
            (url.hostname === "arxiv.org" && url.pathname.startsWith("/abs/"))) return "paper_click";
        return "";
    }

    if (production) document.addEventListener("click", function (event) {
        if (event.defaultPrevented || typeof window.wtslog7 !== "function") return;
        var anchor = event.target.closest && event.target.closest("a[href]");
        if (!anchor) return;
        try {
            var row = anchor.closest("[data-publication-id]");
            var action = category(anchor, new URL(anchor.href, document.baseURI), row);
            if (!action) return;
            var id = row && row.dataset.publicationId;
            var label = id && /^[a-z0-9_-]+$/.test(id) ? action + "/" + id : action;
            window.wtslog7(String(accountId), String(styleId), anchor, label, "", event);
        } catch {
            // No retries or navigation changes if the analytics provider fails.
        }
    }, {passive: true});

    if (!document.getElementById(spanId)) {
        var span = document.createElement("span");
        span.id = spanId;
        if (document.currentScript && document.currentScript.parentNode) {
            document.currentScript.parentNode.insertBefore(span, document.currentScript);
        } else if (document.body) {
            document.body.appendChild(span);
        }
    }

    function initTracker() {
        if (typeof window.wtsl7 === "function") {
            window.wtsl7(accountId, styleId);
        }
    }

    var existing = Array.prototype.find.call(document.scripts, function (s) {
        return s.src === scriptUrl;
    });

    if (existing) {
        if (existing.getAttribute("data-loaded") === "1") {
            initTracker();
        } else {
            existing.addEventListener("load", initTracker, { once: true });
        }
        return;
    }

    var wts = document.createElement("script");
    wts.async = true;
    wts.src = scriptUrl;
    wts.addEventListener("load", function () {
        wts.setAttribute("data-loaded", "1");
        initTracker();
    }, { once: true });
    document.head.appendChild(wts);
})();
