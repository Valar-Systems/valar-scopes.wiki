"""Rebuild the wiki's Assembly page from the support page's DIY Kit guide.

The words come from the "Building a DIY Kit" section of valar-scopes'
proxy/pages/support.html (the support page), converted to Markdown, so the wiki and
the support page say the same thing. The step pictures and the printable PDF are
copied into this wiki repo (images/build-guide-v5/, files/) so the page does not
depend on valar-scopes' main branch.

  py -3 _tools/build_assembly_page.py <path to a valar-scopes checkout>

Then review the diff, commit and push the wiki.
"""
import html, pathlib, re, shutil, sys

WIKI = pathlib.Path(__file__).resolve().parents[1]
RAW = 'https://raw.githubusercontent.com/wiki/Valar-Systems/valar-scopes/'
MAIN_IMG = 'https://raw.githubusercontent.com/Valar-Systems/valar-scopes/main/docs/images/build-guide-v5/'
SUPPORT = 'https://scopes.valarsystems.com/blipscope/support'

HEAD = '''# Assembly

<p align="center"><img src="https://raw.githubusercontent.com/Valar-Systems/valar-scopes/main/docs/images/blipscope-front.jpg" alt="An assembled Blipscope" width="420"></p>

> **For DIY Kits with the current case (V5).** This is the step-by-step build, with a picture for every step. The [support page](%s#kit) will carry the same guide soon.
>
> 🖨️ **[Printable build guide (PDF)](%sfiles/Blipscope-Build-Guide.pdf)**: the same steps and pictures on US Letter paper.

''' % (SUPPORT, RAW)

TAIL = '''
## What it looks like finished

| | | |
|:-:|:-:|:-:|
| <img src="https://raw.githubusercontent.com/Valar-Systems/valar-scopes/main/docs/images/blipscope-three-quarter.jpg" alt="Three-quarter view" width="240"> | <img src="https://raw.githubusercontent.com/Valar-Systems/valar-scopes/main/docs/images/blipscope-profile.jpg" alt="Profile, showing the angled body and weighted base" width="240"> | <img src="https://raw.githubusercontent.com/Valar-Systems/valar-scopes/main/docs/images/blipscope-rear.jpg" alt="Rear, with the USB-C port in the back plate" width="240"> |

## Related

- **[[Network and Setup]]** — first boot and Wi-Fi
- **[[Home]]** — feature overview
'''


def inline(s):
    s = re.sub(r'\s*\n\s*', ' ', s).strip()
    s = s.replace('<br>', '\n\n')
    s = re.sub(r'<b>(.*?)</b>', r'**\1**', s, flags=re.S)
    s = re.sub(r'<a href="mailto:([^"]+)">[^<]*</a>', r'\1', s)
    s = re.sub(r'<a href="#setup">(.*?)</a>', r'[\1](Network-and-Setup)', s)
    s = re.sub(r'<a href="([^"]+)">(.*?)</a>', r'[\2](\1)', s, flags=re.S)
    if re.search(r'<(?!/?(?:b|a)\b)[a-z]', s):
        raise SystemExit('unconverted tag in: ' + s[:80])
    return html.unescape(s)


def figure(fig, pad='   '):
    src = re.search(r'src="([^"]+)"', fig).group(1)
    alt = html.unescape(re.search(r'alt="([^"]*)"', fig, re.S).group(1))
    cap = html.unescape(re.search(r'<figcaption>(.*?)</figcaption>', fig, re.S).group(1))
    name = src.rsplit('/', 1)[1]
    return '<img src="%simages/build-guide-v5/%s" alt="%s" width="640">\n\n%s*%s*' % (RAW, name, alt.replace('"', '&quot;'), pad, cap)


def convert(sec):
    out = []
    sec = re.sub(r'<h2[^>]*>.*?</h2>', '', sec, flags=re.S)
    sec = re.sub(r'\s*<p>Would rather build from paper\?.*?</p>', '', sec, flags=re.S)   # the PDF link is in the header
    for m in re.finditer(r'<h3>(.*?)</h3>|<p>(.*?)</p>|<ul>(.*?)</ul>|<ol>(.*?)</ol>|<div class="note">(.*?)</div>', sec, re.S):
        h3, p, ul, ol, note = m.groups()
        if h3 is not None:
            out.append('## ' + inline(h3))
        elif p is not None:
            out.append(inline(p))
        elif ul is not None:
            out.append('\n'.join('- ' + inline(li) for li in re.findall(r'<li>(.*?)</li>', ul, re.S)))
        elif ol is not None:
            items = []
            for i, li in enumerate(re.findall(r'<li>(.*?)</li>', ol, re.S), 1):
                figs = re.findall(r'<figure class="step">.*?</figure>', li, re.S)
                text = inline(re.sub(r'<figure class="step">.*?</figure>', '', li, flags=re.S))
                pad = ' ' * len('%d. ' % i)   # an item's paragraphs indent to its text: 3 spaces for 1-9, 4 from 10
                text = text.replace('\n\n', '\n\n' + pad)
                items.append('%d. %s' % (i, text) + ''.join('\n\n' + pad + figure(f, pad) for f in figs))
            out.append('\n\n'.join(items))
        else:
            out.append('\n'.join('> ' + inline(p) for p in re.findall(r'<p>(.*?)</p>', note, re.S)))
    return '\n\n'.join(out) + '\n'


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    repo = pathlib.Path(sys.argv[1])
    page = (repo / 'proxy' / 'pages' / 'support.html').read_text(encoding='utf-8')
    sec = re.search(r'<section class="blk">\s*<h2 id="kit">.*?</section>', page, re.S).group(0)
    names = re.findall(re.escape(MAIN_IMG) + r'([\w.-]+)', sec)
    img_dir = WIKI / 'images' / 'build-guide-v5'
    img_dir.mkdir(parents=True, exist_ok=True)
    for old in img_dir.glob('*.png'):
        if old.name not in names:
            old.unlink()
    for n in names:
        shutil.copyfile(repo / 'docs' / 'images' / 'build-guide-v5' / n, img_dir / n)
    (WIKI / 'files').mkdir(exist_ok=True)
    shutil.copyfile(repo / 'docs' / 'Blipscope-Build-Guide.pdf', WIKI / 'files' / 'Blipscope-Build-Guide.pdf')
    md = HEAD + convert(sec) + TAIL
    # the support page's setup section follows its kit section; on the wiki it is its own page
    assert md.count('carry on with setup below') == 1
    md = md.replace('carry on with setup below', 'carry on with [[Network and Setup]]')
    (WIKI / 'Assembly.md').write_text(md, encoding='utf-8')
    print('Assembly.md: %d steps, %d pictures; PDF copied' % (md.count('/build-guide-v5/'), len(names)))


if __name__ == '__main__':
    main()
