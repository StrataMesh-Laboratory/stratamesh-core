// Typography and colour tokens are taken from the public Casa Spencer-Morais design.
// Scoped to Node HTML only; retain component layouts and all functional/semantic markup.
export const casaStyle=`:root{color-scheme:light dark;--paper:#f6f2e9;--ink:#1e2421;--mute:#514b41;--line:#a1ada9;--wine:#42595f;--bg:var(--paper);--fg:var(--ink);--text:var(--ink);--mut:var(--mute);--muted:var(--mute);--panel:#fffaf0;--card:#fffaf0;--line2:var(--line);--accent:var(--wine);--acc:var(--wine);--ok:#245c3b;--warn:#795300}
@media screen{:root{color-scheme:dark;--paper:#171f22;--ink:#f3f0e9;--mute:#ccd4d1;--line:#617476;--wine:#c5dcd8;--panel:#202b2e;--card:#202b2e;--ok:#8bbd95;--warn:#e0bb70;--silver:linear-gradient(100deg,#667c84 0%,#d1dce0 24%,#f7fafb 42%,#9fb1b8 55%,#dbe6e8 70%,#71878f 100%)}}
body{min-height:100vh;font-family:Palatino,"Palatino Linotype","Book Antiqua",Georgia,serif;background:var(--paper);color:var(--ink);line-height:1.62;-webkit-font-smoothing:antialiased}
@media screen{body{background:radial-gradient(ellipse at 60% 4%,#293639 0,transparent 35rem),linear-gradient(165deg,#1b2529,#171f22 65%)}.rule{background:var(--silver);height:2px;box-shadow:0 1px 3px #101e2140}}
h1,h2,h3{font-family:Palatino,"Palatino Linotype","Book Antiqua",Georgia,serif;font-weight:500;letter-spacing:-.025em;color:var(--ink)}
a{color:var(--wine)}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--wine);outline-offset:3px}a:hover{color:var(--ink)}
.top{background:var(--paper);border-color:var(--line)}.brand,.tag,.badge,.mut,.muted,.sub{color:var(--mute)}
.card,.panel{background:var(--panel);border-color:var(--line)}.btn:not(.primary),button:not(.primary){border-color:var(--line);color:var(--ink)}.btn.primary{background:var(--wine);color:var(--paper);border-color:var(--wine)}
code,pre,.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}.badge.ok{color:var(--ok)}.badge.lab{color:var(--wine)}
@media print{body{background:#fff!important;color:#000!important}.rule{box-shadow:none}}
`;
