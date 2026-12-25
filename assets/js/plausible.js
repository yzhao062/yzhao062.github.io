// Both mirrors report to the yzhao062.github.io dashboard. Keep the original host and path.
(function () {
    const {protocol, hostname, pathname} = window.location;
    const usc = hostname === "viterbi-web.usc.edu" && pathname.startsWith("/~yzhao010/");
    if (protocol !== "https:" || (!usc && hostname !== "yzhao062.github.io")) return;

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
    };
    document.head.appendChild(script);
})();
