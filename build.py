"""Builds the Kaam website from content/*.md. Run: python3 build.py

Each content/<name>.md becomes <name>/index.html (so the address is /<name>/).
The front page is written here, below. Needs: pip install markdown
"""
import html
import pathlib
import markdown

ROOT = pathlib.Path(__file__).parent
PAGES = [
    ('privacy', 'Privacy policy'),
    ('terms', 'Terms of use'),
    ('delete-account', 'Delete your account'),
]
CONTACT = 'hello.kaamapp@gmail.com'

LOGO = '''<svg class="mark" viewBox="0 0 124 72" width="44" height="26" aria-hidden="true">
<polygon points="2,2 50,2 58,32 10,32" fill="#045DD0" stroke="#045DD0" stroke-width="4" stroke-linejoin="round"/>
<polygon points="56,2 104,2 112,32 64,32" fill="#FFB402" stroke="#FFB402" stroke-width="4" stroke-linejoin="round"/>
<polygon points="12,40 60,40 68,70 20,70" fill="#045DD0" stroke="#045DD0" stroke-width="4" stroke-linejoin="round"/>
<polygon points="66,40 114,40 122,70 74,70" fill="#FFB402" stroke="#FFB402" stroke-width="4" stroke-linejoin="round"/>
</svg>'''


def page(title: str, body: str, prefix: str, description: str) -> str:
    nav = ''.join(f'<a href="{prefix}{slug}/">{name}</a>' for slug, name in PAGES)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="{prefix}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
<header><a class="home" href="{prefix}">{LOGO}<span>Kaam</span></a></header>
<main>
{body}
</main>
<footer>
<nav aria-label="Kaam pages">{nav}</nav>
<p>Questions? <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</footer>
</body>
</html>
'''


def build():
    for slug, name in PAGES:
        md = (ROOT / 'content' / f'{slug}.md').read_text()
        body = markdown.markdown(md, extensions=['tables'])
        out = ROOT / slug / 'index.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(f'{name} · Kaam', body, '../', f'Kaam {name.lower()}.'))

    links = ''.join(f'<li><a href="{slug}/">{name}</a></li>' for slug, name in PAGES)
    front = f'''<section class="hero">
<h1>Housework, shared.</h1>
<p class="lede">Kaam is the shared to-do list for your home. Plan the chores, hand them out and see what's done, together.</p>
</section>
<ul class="cards">{links}</ul>'''
    (ROOT / 'index.html').write_text(page('Kaam', front, '', 'Kaam is the shared to-do list for your home.'))


if __name__ == '__main__':
    build()
    print('Built', ', '.join(s for s, _ in PAGES), 'and the front page.')
