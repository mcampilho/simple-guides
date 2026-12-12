"""HTML output: a reader page for each guide and language, and the portal listing the guides.

The pages are plain, self-contained HTML (inline SVG, a little CSS and JavaScript, no
external files), so they work from a folder, from a web server or from GitHub Pages.
Texts of the interface go through the same translation layers as the guides.
"""
import html
import re

from .i18n import T, LANGUAGES

REPO_URL = "https://github.com/mcampilho/simple-guides"

CSS = """
:root { --ink:#0f172a; --muted:#64748b; --line:#e2e8f0; --bg:#f1f5f9; --bar:#0f172a; --accent:#6366f1; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; font:16px/1.5 Inter, system-ui, -apple-system, "Segoe UI", sans-serif; color:var(--ink); background:var(--bg); }
a { color:inherit; }
.bar { position:sticky; top:0; z-index:10; display:flex; flex-wrap:wrap; align-items:center; gap:.5rem 1rem;
       padding:.6rem 1rem; background:var(--bar); color:#fff; }
.bar a { text-decoration:none; }
.bar .back { font-weight:600; opacity:.85; }
.bar .back:hover { opacity:1; }
.bar h1 { margin:0; font-size:1rem; font-weight:700; flex:1 1 16rem; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.bar .tools { display:flex; align-items:center; flex-wrap:wrap; gap:.4rem; }
.bar select, .bar button, .bar .pill { font:inherit; font-size:.875rem; color:#fff; background:#1e293b; border:1px solid #334155;
       border-radius:.5rem; padding:.3rem .65rem; cursor:pointer; text-decoration:none; }
.bar button:hover, .bar select:hover, .bar .pill:hover { background:#334155; }
.bar .count { font-size:.875rem; opacity:.75; min-width:3.5rem; text-align:center; }
.langs { display:flex; gap:.25rem; }
.langs a { padding:.2rem .55rem; border-radius:.5rem; font-size:.8125rem; font-weight:600; border:1px solid #334155; opacity:.8; }
.langs a[aria-current] { background:var(--accent); border-color:var(--accent); opacity:1; }
main { max-width:1500px; margin:0 auto; padding:1.25rem 1rem 3rem; }
section.page { margin:0 auto 1.5rem; scroll-margin-top:4.5rem; max-width:1500px; }
section.page svg { display:block; width:100%; height:auto; background:#fff; border-radius:.75rem;
       box-shadow:0 1px 3px rgba(15,23,42,.12), 0 8px 24px rgba(15,23,42,.08); }
section.page h2 { margin:0 0 .4rem .25rem; font-size:.8125rem; font-weight:600; color:var(--muted); }
body.fit { scroll-snap-type:y proximity; }
body.fit section.page { scroll-snap-align:start; }
body.fit section.page svg { width:auto; max-width:100%; max-height:calc(100vh - 6.5rem); margin:0 auto; }
body.fit section.page h2 { text-align:center; }
footer { text-align:center; color:var(--muted); font-size:.8125rem; padding:1rem; }
.hero { max-width:1200px; margin:0 auto; padding:2.5rem 1rem 1rem; }
.hero h1 { margin:0; font-size:2rem; line-height:1.2; }
.hero p { margin:.5rem 0 0; color:var(--muted); }
.grid { max-width:1200px; margin:0 auto; padding:1rem 1rem 3rem; display:grid; gap:1.25rem; grid-template-columns:repeat(auto-fill, minmax(18rem, 1fr)); }
.card { display:flex; flex-direction:column; background:#fff; border:1px solid var(--line); border-radius:1rem; overflow:hidden;
        box-shadow:0 1px 3px rgba(15,23,42,.08); transition:box-shadow .15s, transform .15s; }
.card:hover { box-shadow:0 8px 24px rgba(15,23,42,.14); transform:translateY(-2px); }
.card img { display:block; width:100%; aspect-ratio:16/9; object-fit:cover; background:#e2e8f0; }
.card .body { padding:1rem 1.1rem 1.1rem; display:flex; flex-direction:column; gap:.5rem; flex:1; }
.card h2 { margin:0; font-size:1.05rem; line-height:1.3; }
.card p { margin:0; color:var(--muted); font-size:.875rem; flex:1; }
.card .meta { display:flex; align-items:center; gap:.5rem; margin-top:.25rem; }
.btn { display:inline-block; padding:.4rem .9rem; border-radius:.6rem; background:var(--accent); color:#fff; font-weight:600;
       font-size:.875rem; text-decoration:none; }
.btn:hover { filter:brightness(1.1); }
.btn.ghost { background:transparent; color:var(--ink); border:1px solid var(--line); }
.muted { color:var(--muted); font-size:.8125rem; }
.hero .langs a { border-color:var(--line); color:var(--ink); }
.hero .langs a[aria-current] { color:#fff; }
.hero .langs { margin-top:1rem; }
@media print { .bar { display:none; } body { background:#fff; } section.page svg { box-shadow:none; break-inside:avoid; } }
"""

READER_JS = """
(function () {
  var pages = Array.prototype.slice.call(document.querySelectorAll('section.page'));
  var select = document.getElementById('jump');
  var count = document.getElementById('count');
  var fit = document.getElementById('fit');
  var current = 0;
  function show(i) {
    current = Math.max(0, Math.min(pages.length - 1, i));
    select.value = String(current);
    count.textContent = (current + 1) + ' / ' + pages.length;
  }
  function go(i, instant) {
    i = Math.max(0, Math.min(pages.length - 1, i));
    pages[i].scrollIntoView({ block: 'start', behavior: instant ? 'instant' : 'smooth' });
    show(i);
  }
  select.addEventListener('change', function () { go(parseInt(select.value, 10)); });
  document.getElementById('prev').addEventListener('click', function () { go(current - 1); });
  document.getElementById('next').addEventListener('click', function () { go(current + 1); });
  function setFit(on) {
    document.body.classList.toggle('fit', on);
    fit.textContent = on ? fit.dataset.width : fit.dataset.screen;
    var keep = current;
    requestAnimationFrame(function () { go(keep, true); });
  }
  fit.addEventListener('click', function () { setFit(!document.body.classList.contains('fit')); });
  document.addEventListener('keydown', function (e) {
    if (e.target.tagName === 'SELECT' || e.ctrlKey || e.metaKey || e.altKey) { return; }
    if (e.key === 'ArrowRight' || e.key === 'j') { go(current + 1); e.preventDefault(); }
    else if (e.key === 'ArrowLeft' || e.key === 'k') { go(current - 1); e.preventDefault(); }
    else if (e.key === 'f') { setFit(!document.body.classList.contains('fit')); }
  });
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { show(pages.indexOf(en.target)); } });
    }, { rootMargin: '-45% 0px -45% 0px' });
    pages.forEach(function (p) { seen.observe(p); });
  }
  var m = /^#p(\\d+)$/.exec(location.hash);
  show(m ? parseInt(m[1], 10) : 0);
  if (m) { go(parseInt(m[1], 10), true); }
})();
"""


def inline_svg(text, label):
    """Prepare an SVG file for inlining: drop the fixed size (CSS scales it) and add a label."""
    text = text[text.index("<svg"):]
    head_end = text.index(">")
    head = text[:head_end]
    head = re.sub(r'\s(?:width|height)="[^"]*"', "", head)
    head += f' role="img" aria-label="{html.escape(label, quote=True)}"'
    return head + text[head_end:]


def lang_links(current, hrefs):
    """The language switcher. hrefs: {code: url}."""
    items = []
    for code, url in hrefs.items():
        cur = ' aria-current="true"' if code == current else ""
        items.append(f'<a href="{html.escape(url, quote=True)}" hreflang="{code}" lang="{code}" '
                     f'title="{html.escape(LANGUAGES[code])}"{cur}>{code.upper()}</a>')
    return f'<nav class="langs" aria-label="{html.escape(T("Language"))}">' + "".join(items) + "</nav>"


def reader_page(lang, name, pages, hrefs, home_href, pdf_href=None):
    """One guide in one language.

    pages: [(label, title, svg_text)]; hrefs: {lang: url of the same guide in that language}.
    """
    e = html.escape
    options = "".join(f'<option value="{i}">{e(label)}</option>' for i, (label, _, _) in enumerate(pages))
    sections = "".join(
        f'<section class="page" id="p{i}"><h2>{e(title)}</h2>{inline_svg(svg, title)}</section>\n'
        for i, (_, title, svg) in enumerate(pages))
    pdf = f'<a class="pill" href="{e(pdf_href, quote=True)}" download>{e(T("Download PDF"))}</a>' if pdf_href else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(name)}</title>
<style>{CSS}</style>
</head>
<body>
<header class="bar">
<a class="back" href="{e(home_href, quote=True)}">&larr; {e(T("All guides"))}</a>
<h1>{e(name)}</h1>
<div class="tools">
<select id="jump" aria-label="{e(T("Jump to page"))}">{options}</select>
<button id="prev" type="button" title="{e(T("Previous page"))}" aria-label="{e(T("Previous page"))}">&lsaquo;</button>
<span class="count" id="count">1 / {len(pages)}</span>
<button id="next" type="button" title="{e(T("Next page"))}" aria-label="{e(T("Next page"))}">&rsaquo;</button>
<button id="fit" type="button" data-screen="{e(T("Fit to screen"), quote=True)}" data-width="{e(T("Fit to width"), quote=True)}">{e(T("Fit to screen"))}</button>
{pdf}
{lang_links(lang, hrefs)}
</div>
</header>
<main>
{sections}</main>
<footer><a href="{REPO_URL}">{e(T("Made with simple-guides"))}</a></footer>
<script>{READER_JS}</script>
</body>
</html>
"""


def portal_page(lang, entries, hrefs):
    """The list of guides in one language.

    entries: [{"name", "description", "href", "cover", "pages", "pdf"}]; hrefs: {lang: portal url}.
    """
    e = html.escape
    cards = []
    for g in entries:
        pdf = (f'<a class="btn ghost" href="{e(g["pdf"], quote=True)}" download>{e(T("Download PDF"))}</a>'
               if g.get("pdf") else "")
        desc = f'<p>{e(g["description"])}</p>' if g.get("description") else "<p></p>"
        cards.append(f"""<article class="card">
<a href="{e(g["href"], quote=True)}"><img src="{e(g["cover"], quote=True)}" alt="" loading="lazy"></a>
<div class="body">
<h2><a href="{e(g["href"], quote=True)}" style="text-decoration:none">{e(g["name"])}</a></h2>
{desc}
<div class="meta"><a class="btn" href="{e(g["href"], quote=True)}">{e(T("Open guide"))}</a>{pdf}
<span class="muted">{e(T("{n} pages").format(n=g["pages"]))}</span></div>
</div>
</article>""")
    title = T("Illustrated guides")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<style>{CSS}</style>
</head>
<body>
<div class="hero">
<h1>{e(title)}</h1>
<p>{e(T("Pick a guide to read it here in the browser."))}</p>
{lang_links(lang, hrefs)}
</div>
<div class="grid">
{chr(10).join(cards)}
</div>
<footer><a href="{REPO_URL}">{e(T("Made with simple-guides"))}</a></footer>
</body>
</html>
"""
