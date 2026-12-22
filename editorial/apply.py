"""Apply shared presentation to a fresh extraction before prepare_pages.py."""
from pathlib import Path
import re
import shutil
import sys

root = Path(sys.argv[1])
here = Path(__file__).parent
shutil.copytree(here / 'assets', root / 'assets', dirs_exist_ok=True)
for article in here.glob('*.html'):
    shutil.copy(article, root)
styles = '<style>' + (here / 'navigation.css').read_text() + '</style>'
links = dict(home='Home', work='Selected Work', lab='GTM Lab', about='About',
             insights='Insights', services='Services', contact='Contact')
descriptions = {
    'release-intelligence': 'Review AI-generated outreach against source evidence and replay controlled factuality tests before a simulated release.',
    'signal-intelligence': 'Explore public account signals, duplicate detection and qualification decisions across 20 researched companies.',
    'evidence-qa': 'Evaluate synthetic outbound claims against source evidence and review a simulated handoff in the browser.'
}
for path in root.rglob('*.html'):
    html = path.read_text()
    prefix = '../' if path.parent != root else ''
    base = '' if path.name == 'index.html' else prefix + 'index.html'
    items = ''.join(f'<a href="{base}#{key}">{label}</a>' for key,label in links.items())
    bar = f'''<div id="folio" role="navigation" aria-label="Portfolio">
<div><a class="signature" href="{prefix}index.html#home">Sumedha Mahalle</a>
<button type="button" aria-controls="portfolio-links" aria-expanded="false">Menu</button>
<div id="portfolio-links">{items}</div></div></div>
<script>
(() => {{
  const bar = document.getElementById('folio');
  const toggle = bar.querySelector('button');
  const set = open => toggle.setAttribute('aria-expanded', String(open));
  toggle.onclick = () => set(toggle.getAttribute('aria-expanded') !== 'true');
  bar.querySelector('#portfolio-links').onclick = () => set(false);
  bar.addEventListener('keydown', e => {{
    if (e.key === 'Escape') {{ set(false); toggle.focus(); }}
  }});
}})();
</script>'''
    if '<!-- navigation -->' in html:
        html = html.replace('<!-- navigation -->',bar)
    elif '<header class="site-header">' in html:
        html = re.sub('<header class="site-header">.*?</header>',lambda _:bar,html,count=1,flags=re.S)
    else:
        html = html.replace('<header',bar+'<header',1)
        html = html.replace('href="https://msumedha.github.io/"','href="index.html"')
    if path.name == 'signal-intelligence.html':
        # The view controls are toggle buttons, not a tablist.
        html = html.replace('aria-selected', 'aria-pressed')
        html = html.replace('href="https://msumedha.github.io/cases/', 'href="cases/')
    if path.name == 'workbench.html':
        # Put the global navigation before the local project links.
        html = html.replace(bar, '').replace('<nav class="portfolio-bar"', bar + '<nav class="portfolio-bar"', 1)
    if path.name == 'outbound-recovery.html':
        html = re.sub(r'<p>A three-week campaign recovery project.*?</p>',
                      '<p>In three weeks, a CRM software team cut hard bounces from 7.5% to 1.6% and booked six qualified demos. I helped repair the sending setup and clean the prospect list.</p>', html)
        html = html.replace('The sprint aligned SPF','We paused outreach to investigate the increase in bounces. The sprint aligned SPF').replace('The handoff included','We removed 2,580 invalid or high-risk contacts and ran a controlled test before increasing volume. The handoff included')
    if 'name="description"' not in html:
        html = html.replace('</head>',f'<meta name="description" content="{descriptions[path.stem]}">\n</head>')
    if 'name="twitter:card"' not in html:
        html = html.replace("</head>", '<meta name="twitter:card" content="summary_large_image">\n</head>')
    desc = re.search('name="description" content="([^"]+)',html)[1]
    for key in ('og:description','twitter:description','twitter:title','og:title'):
        if f'"{key}"' not in html:
            attr = 'property' if key.startswith('og') else 'name'
            value = desc if key.endswith('description') else re.search('<title>(.*?)</title>',html)[1]
            html = html.replace('</head>',f'<meta {attr}="{key}" content="{value}">\n</head>')
    html = html.replace('</head>',styles+'\n</head>').replace('href="./"', 'href="index.html"')
    path.write_text(html)
