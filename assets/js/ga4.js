// The USC host is shared with other sites. Scope both the tag and cookies to this homepage.
(function () {
    const usc = location.hostname === "viterbi-web.usc.edu";
    const path = usc ? "/~yzhao010/" : "/";
    if (location.protocol !== "https:" || !location.pathname.startsWith(path)) return;
    if (!usc && location.hostname !== "yzhao062.github.io") return;
    if (document.getElementById("research-analytics")) return;

    const id = "G-YQ8DFQD0YB";
    const choice = "yzhao062_analytics";
    const cookieScope = "; Path=" + path + "; Secure; SameSite=Lax";
    function currentChoice() {
        const cookies = document.cookie.split("; ");
        // A broader cookie on the shared host must never override a refusal.
        if (cookies.includes(choice + "=no")) return "no";
        if (cookies.includes(choice + "=yes")) return "yes";
        return null;
    }
    const lifetime = 180 * 86400;
    let started = false;

    function startAnalytics() {
        if (started || currentChoice() !== "yes") return;
        started = true;
        // A visitor can withdraw consent in another tab while this one stays open.
        Object.defineProperty(window, "ga-disable-" + id, {
            get: () => currentChoice() !== "yes"
        });
        window.dataLayer = window.dataLayer || [];
        function gtag() { window.dataLayer.push(arguments); }
        gtag("consent", "default", {
            analytics_storage: "granted",
            ad_storage: "denied",
            ad_user_data: "denied",
            ad_personalization: "denied"
        });
        // The Google tag can set cookies during initialization, before the config command.
        gtag("set", {
            allow_google_signals: false,
            allow_ad_personalization_signals: false,
            cookie_domain: "none",
            cookie_path: path,
            cookie_prefix: "yzhao062",
            cookie_flags: "SameSite=Lax;Secure",
            cookie_expires: lifetime,
            cookie_update: false
        });
        gtag("js", new Date());
        gtag("config", id);
        const tag = document.createElement("script");
        tag.async = true;
        tag.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
        document.head.appendChild(tag);
    }

    const bar = document.createElement("section");
    bar.id = "research-analytics";
    bar.setAttribute("aria-label", "Website analytics");
    bar.innerHTML = `
        <button type="button" class="ga-settings" hidden>Privacy &amp; analytics</button>
        <div class="ga-choice">
            <div>
                Allow Google Analytics cookies to measure visits, outbound clicks and downloads?
                <details>
                    <summary>Privacy details</summary>
                    <p>If you agree, Google receives page addresses, referral sources, device information
                    and interactions to help us understand which research people read.
                    <a href="https://policies.google.com/technologies/partner-sites">How Google uses data</a>.</p>
                    <p>We remember your choice on this site for up to 180 days. Change it at the bottom of any
                    tracked page. <a href="https://www.web-stat.com/help_privacy_policy.htm">Web-Stat</a>
                    separately records visits, including IP addresses, and may set cookies regardless of this choice.</p>
                </details>
            </div>
            <div class="ga-actions">
                <button type="button" value="no">Decline</button>
                <button type="button" value="yes">Allow</button>
            </div>
        </div>`;
    document.body.appendChild(bar);
    const settings = bar.querySelector(".ga-settings");
    const panel = bar.querySelector(".ga-choice");
    let reopened = false;
    function showPanel(open) {
        settings.hidden = open;
        panel.hidden = !open;
    }
    settings.onclick = function () {
        reopened = true;
        showPanel(true);
        panel.querySelector("button").focus();
    };
    for (const button of panel.querySelectorAll("button")) {
        button.onclick = function () {
            document.cookie = choice + "=" + button.value + "; Max-Age=" + lifetime + cookieScope;
            showPanel(false);
            if (reopened) settings.focus({preventScroll: true});
            if (button.value === "yes") {
                startAnalytics();
            } else {
                for (const cookie of document.cookie.split("; ")) {
                    const name = cookie.split("=")[0];
                    if (name.startsWith("yzhao062_ga")) document.cookie = name + "=; Max-Age=0" + cookieScope;
                }
                // Unload the tag and its queue, including any recent scroll events.
                if (started) location.reload();
            }
        };
    }
    showPanel(currentChoice() === null);
    startAnalytics();
})();
