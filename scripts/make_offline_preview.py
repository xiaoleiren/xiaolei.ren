from pathlib import Path
import base64, html, re, subprocess, json, sys
import yaml
from lxml import html as lh

root=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
E=html.escape
def data_uri(file,mime):
    return f"data:{mime};base64,"+base64.b64encode(file.read_bytes()).decode()
photo=data_uri(root/'assets/img/xiaolei-ren.jpg','image/jpeg')
roster=data_uri(root/'assets/img/lab/roster-original.png','image/png')
def read(f):
    m=re.match(r'^---\n(.*?)\n---\n(.*)$',f.read_text(),re.S)
    assert m, f
    return yaml.safe_load(m[1]),m[2].strip()
def md(s):
    return subprocess.run(['pandoc','--from=markdown+markdown_in_html_blocks','--to=html5'],input=s,text=True,check=True,capture_output=True).stdout
def data(n): return yaml.safe_load((root/'_data'/n).read_text())
def rewrite(text, route):
    # Rewrite all site-owned routes to local clickable hash routes. Preserve external links.
    d=lh.fragment_fromstring(text,create_parent='div')
    for e in d.xpath('.//*[@href]'):
        href=e.get('href')
        if href.startswith('/') and not href.startswith('//'):
            e.set('href','#'+href)
    for e in d.xpath('.//*[@id]'):
        old=e.get('id')
        new='anchor-'+re.sub(r'[^a-z0-9]+','-',route.lower()).strip('-')+'-'+old
        e.set('id',new)
        e.set('data-anchor',old)
    return ''.join(lh.tostring(e,encoding='unicode',method='html') for e in d)
def bibs():
    txt=(root/'_bibliography/papers.bib').read_text()
    results=[]
    for m in re.finditer(r'@(\w+)\{([^,]+),\n(.*?)\n\}',txt,re.S):
        fields=dict(re.findall(r'^\s*(\w+)\s*=\s*\{(.*)\},?\s*$',m[3],re.M))
        # Match is greedy but each field is on its own line; strip protective title braces only for rendering.
        fields['id']=m[2]; fields['raw']=m[0]; results.append(fields)
    assert len(results)==10, len(results)
    return results
papers=bibs()
def biblist(rows,groups=False):
    lst=[]; last=None
    for r in rows:
        year=r['year']
        if groups and last!=year: lst.append(f'<h2 class="pub-year" data-year="{year}">{year}</h2>'); last=year
        title=r['title'].replace('{','').replace('}','')
        authors=[]
        for author in r['author'].split(' and '):
            a=author.split(', ',1)
            name=(' '.join([a[1],a[0]]) if len(a)>1 else author)
            authors.append(f'<strong>{E(name)}</strong>' if name=='Xiaolei Ren' else E(name))
        venue=r.get('booktitle',r.get('journal'))
        links=[]
        if r.get('doi'): links += [f'<a class="pub-link" href="https://doi.org/{E(r["doi"],quote=True)}" target="_blank" rel="noopener">DOI</a>']
        elif r.get('html'): links += [f'<a class="pub-link" href="{E(r["html"],quote=True)}" target="_blank" rel="noopener">Article</a>']
        if r.get('code'): links += [f'<a class="pub-link" href="{E(r["code"],quote=True)}" target="_blank" rel="noopener">Code</a>']
        links += [f'<details class="bib"><summary>BibTeX</summary><pre>{E(r["raw"])}</pre></details>']
        award=f'<p class="paper-award">{E(r["award"])}</p>' if r.get('award') else ''
        lst.append(f'<article class="publication" data-year="{year}"><div class="pub-tag">{E(r["abbr"])}<span>{year}</span></div><div class="pub-content"><h3>{E(title)}</h3><p class="authors">{", ".join(authors)}</p><p class="venue">{E(venue)}</p>{award}<div class="pub-links">{"".join(links)}</div></div></article>')
    return '<div class="pub-list">'+''.join(lst)+'</div>'
routes={}
def add(route,content,title):
    assert route not in routes
    routes[route]=(title,rewrite(content,route))
def header(title,subtitle=''):
    return f'<div class="page-title"><h1>{E(title)}</h1>{f"<p>{E(subtitle)}</p>" if subtitle else ""}</div>'
# Home comprises actual about copy, source picture, then data-driven selected publications and news.
meta,body=read(root/'_pages/about.md')
home=f'''<div class="home-hero"><div class="home-title"><h1>Xiaolei Ren</h1><p class="home-subtitle">{meta['subtitle']}</p>
<div class="home-contact"><a href="mailto:xlren@must.edu.mo">Email</a><a href="https://scholar.google.com/citations?user=E4KRUtoAAAAJ&amp;hl=en" target="_blank" rel="noopener">Google Scholar</a><a href="https://github.com/xiaoleiren" target="_blank" rel="noopener">GitHub</a></div>
</div><figure class="home-photo"><img src="{photo}" alt="Xiaolei Ren"><figcaption>School of Computer Science<br>and Engineering, MUST</figcaption></figure></div>'''
home+=md(body)
home+='''<section class="home-section"><h2>News</h2>'''
for n in sorted((root/'_news').glob('*.md'),reverse=True):
    nm,nb=read(n)
    home+=f'<div class="news-item"><time datetime="{E(str(nm["date"]))}">{E(str(nm["date"]))}</time><div>{md(nb)}</div></div>'
home+='</section><section class="home-section"><div class="section-title"><h2>Selected publications</h2><a href="/publications/">All publications →</a></div>'+biblist([p for p in papers if p.get('selected')=='true'])+'</section>'
add('/',home,'Home')
# Research, service and join plain source content
for n in ['research','service','join']:
    meta,body=read(root/f'_pages/{n}.md')
    add(meta['permalink'],header(meta['title'],meta.get('description',''))+md(body),meta['title'])
# Publication records and search
meta,body=read(root/'_pages/publications.md')
intro=body.split('{%')[0]
add('/publications/',header('Publications',meta['description'])+md(intro)+'<div class="pub-search"><label for="publication-search">Search publications</label><input type="search" id="publication-search" placeholder="Search by title, author, venue or year" autocomplete="off"><span id="pub-count" role="status"></span></div>'+biblist(papers,True),'Publications')
# People: the production page and offline preview use the same data and CSS.
team=data('people.yml')
people=header('People')+f'''<div class="ren-labheader"><div class="ren-labmark" role="img" aria-label="Laboratory logo"></div><div><h2>{E(team['lab_name'])}</h2><p class="ren-chinese" lang="zh">{E(team['lab_name_zh'])}</p><p>{E(team['center'])}<br><span class="ren-chinese" lang="zh">{E(team['center_zh'])}</span><br>{E(team['institution'])}</p></div></div>
<h2 class="ren-section-head">Principal investigator</h2><section class="ren-pi"><img src="{photo}" alt="Xiaolei Ren" width="110" height="145"><div><h3><a href="/">Xiaolei Ren</a></h3><p>Assistant Professor · School of Computer Science and Engineering, MUST</p><p><a href="/research/">Research</a> · <a href="mailto:xlren@must.edu.mo">Email</a></p></div></section>'''
people+='<h2 class="ren-section-head">Current students</h2>'
for group in team['groups']:
    people+=f'<h3 class="ren-student-group">{E(group["title"])}</h3><div class="ren-people-grid">'
    for p in group['members']:
        education=''.join(f'<p class="ren-education">{E(d)}</p>' for d in p['prior'])
        people+=f'<article class="ren-person"><div class="ren-portrait ren-portrait-{E(p["photo"])}" role="img" aria-label="Portrait of {E(p["name"])}"></div><div class="ren-person-text"><h3>{E(p["name"])}</h3><p class="ren-role">{E(p["role"])} · MUST</p>{education}</div></article>'
    people+='</div>'
people+='<div class="ren-opportunity"><strong>Join our laboratory.</strong> We welcome motivated students interested in software security, program analysis and trustworthy AI. <a href="/join/">Research opportunities</a>.</div>'
add('/people/',people,'People')
# Courses, real course pages, meaningful links; no fictitious syllabi.
meta,body=read(root/'_pages/teaching.md')
teaching=header('Teaching',meta['description'])+md(body.split('<div')[0])
courses=[]
for f in (root/'_teachings').glob('*.md'):
    m,b=read(f)
    courses.append((m,b))
order={'Undergraduate':0,'Master’s':1,'Doctoral':2}
courses.sort(key=lambda x:x[0]['course_order'])
teaching+='<div class="ren-course-list">'
for m,b in courses:
    teaching+=f'<a class="ren-course" href="{E(m["permalink"])}"><div><span class="ren-course-level">{E(m["level"])}</span><h3>{E(m["title"])}</h3><p>{E(m["description"])}</p></div><span class="ren-course-arrow" aria-hidden="true">→</span></a>'
    add(m['permalink'],f'<a class="back-link" href="/teaching/">← All courses</a>'+header(m['title'],m['description'])+md(b),m['title'])
teaching+='</div>'+md(body.split('</div>')[-1])
add('/teaching/',teaching,'Teaching')
assert len(routes)==12,len(routes)
# One copy of the original poster embedded in CSS, without re-encoding pixels.
css=(root/'assets/css/ren.css').read_text().replace('url("../img/lab/roster-original.png")','var(--roster-image)')
css+='\n:root{--roster-image:url("'+roster+'")}\n'
nav=[('/','Home'),('/research/','Research'),('/publications/','Publications'),('/people/','People'),('/teaching/','Teaching'),('/service/','Service'),('/join/','Join Us')]
navhtml=''.join(f'<a href="#{path}" data-nav="{path}">{name}</a>' for path,name in nav)
sections=''.join(f'<section class="site-page" data-route="{E(route,quote=True)}" data-title="{E(title,quote=True)}"{"" if route=="/" else " hidden"}>{content}</section>' for route,(title,content) in routes.items())
extra_css="""
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:76px}body{margin:0;background:var(--global-bg-color);color:var(--global-text-color);font-size:16px}
button,input{font:inherit}a{color:var(--ren-link);text-decoration:none}a:hover{text-decoration:underline}p{margin:0 0 1.05rem}ul{padding-left:1.25rem;margin:0 0 1.2rem}li{margin:.23rem 0}h1{font-size:2.5rem;line-height:1.17;margin:0 0 .5rem}h2{font-size:1.42rem;line-height:1.3;margin:1.8rem 0 .8rem}h3{font-size:1.05rem;line-height:1.45;margin:.5rem 0 .25rem}.top{border-bottom:1px solid var(--ren-border);background:var(--global-bg-color);position:sticky;top:0;z-index:5}.top-inner{max-width:1120px;padding:15px 26px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:20px}.brand{font-size:1.05rem;font-weight:600;color:var(--ren-heading);letter-spacing:-.03em;white-space:nowrap}.nav{display:flex;align-items:center;gap:15px;flex-wrap:wrap;font-size:.86rem}.nav a{color:var(--ren-muted);font-weight:500;white-space:nowrap;text-decoration:none;padding:4px 0;border-bottom:2px solid transparent}.nav a[aria-current=page]{color:var(--ren-link);border-color:var(--ren-accent);font-weight:650}.mode{margin-left:2px;border:1px solid var(--ren-border);border-radius:5px;background:transparent;padding:3px 8px;color:var(--ren-muted);cursor:pointer;font-size:.8rem;white-space:nowrap}main{max-width:1000px;padding:47px 30px 60px;min-height:80vh;margin:auto}.site-page[hidden],article[hidden],h2[hidden]{display:none!important}.page-title{margin-bottom:2rem}.page-title p{color:var(--ren-muted);font-size:1rem;max-width:680px}.home-hero{display:grid;grid-template-columns:1fr 168px;gap:38px;align-items:start;margin-bottom:1rem}.home-title{padding-top:17px} .home-title h1{font-size:3rem;font-weight:500;letter-spacing:-.035em;line-height:1.08}.home-subtitle{font-size:1.03rem;color:var(--ren-muted);max-width:600px;margin-top:.9rem}.home-contact{display:flex;gap:1.2rem;flex-wrap:wrap;font-size:.92rem;margin-top:1.35rem}.home-photo{margin:0;align-self:start}.home-photo img{width:100%;height:auto;max-height:220px;object-fit:cover;border-radius:5px;border:1px solid var(--ren-border);display:block}.home-photo figcaption{font-size:.77rem;color:var(--ren-muted);line-height:1.5;margin-top:8px;text-align:center}.home-section{margin:2.3rem 0 0}.home-section>h2,.section-title{border-bottom:1px solid var(--ren-border);padding-bottom:.5rem}.section-title{display:flex;align-items:baseline;justify-content:space-between;gap:1rem}.section-title h2{margin:0}.section-title>a{font-size:.88rem;white-space:nowrap}.news-item{display:grid;grid-template-columns:108px 1fr;gap:.8rem;align-items:start;font-size:.92rem}.news-item time{font-size:.83rem;color:var(--ren-muted)}.news-item p{margin:0}.pub-year{font-size:1.12rem;color:var(--ren-muted);margin:1.9rem 0 .1rem}.publication{display:grid;grid-template-columns:84px 1fr;gap:1rem;border-bottom:1px solid var(--ren-border);padding:1.35rem 0}.pub-tag{font-size:.78rem;font-weight:700;color:var(--ren-link);line-height:1.4;padding-top:.22rem}.pub-tag span{display:block;color:var(--ren-muted);font-weight:400;margin-top:.25rem}.pub-content{min-width:0}.pub-content h3{font-size:1rem;margin:0 0 .38rem;color:var(--ren-heading);line-height:1.5}.authors,.venue,.paper-award{font-size:.88rem;line-height:1.55;margin:.25rem 0;color:var(--ren-muted)}.authors strong{color:var(--ren-heading);font-weight:650}.venue{font-style:italic}.paper-award{color:var(--ren-award-text);border-left:3px solid var(--ren-accent);padding:.2rem .55rem;font-weight:600;background:var(--ren-award-bg)}.pub-links{display:flex;align-items:start;gap:.45rem;flex-wrap:wrap;margin-top:.8rem}.pub-link,.bib summary{font-size:.76rem;font-weight:500;border:1px solid var(--ren-border);border-radius:4px;display:inline-flex;align-items:center;cursor:pointer;line-height:1.4;padding:4px 9px;color:var(--ren-link);text-decoration:none}.bib{min-width:0}.bib[open]{flex-basis:100%}.bib pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.75rem;background:var(--ren-panel);padding:12px;border-radius:5px;line-height:1.5;max-width:100%}.pub-search{display:grid;grid-template-columns:1fr auto;gap:.45rem;align-items:center;margin:1.3rem 0 1.6rem}.pub-search label{font-size:.86rem;color:var(--ren-muted);grid-column:1/-1}.pub-search input{width:100%;min-width:0;background:var(--global-bg-color);border:1px solid var(--ren-border);padding:.62rem .75rem;border-radius:5px;color:var(--global-text-color);font-size:.91rem}.pub-search span{font-size:.78rem;color:var(--ren-muted);white-space:nowrap}.cv-summary{border-left:3px solid var(--ren-link);padding-left:1rem}.cv-entry{display:grid;grid-template-columns:142px 1fr;gap:1.05rem;padding:.95rem 0;border-bottom:1px solid var(--ren-border)}.cv-date{color:var(--ren-muted);font-size:.85rem;line-height:1.45;padding-top:.2rem}.cv-entry h3{margin:0}.cv-entry p{font-size:.89rem;color:var(--ren-muted);margin:0 0 .3rem}.cv-entry ul{margin:.35rem 0}.back-link{font-size:.86rem;display:inline-block;margin-bottom:1.4rem}.foot{border-top:1px solid var(--ren-border);color:var(--ren-muted);padding:19px 30px 24px;max-width:1000px;margin:auto;font-size:.79rem;display:flex;justify-content:space-between;gap:1rem}.foot p{margin:0}.preview-label{color:var(--ren-muted)}.skip-link{position:absolute;left:-9999px}.skip-link:focus{position:fixed;top:8px;left:8px;background:var(--global-bg-color);padding:10px;z-index:20}button:focus-visible,input:focus-visible{outline:2px solid var(--ren-link);outline-offset:3px}
@media(max-width:900px){.top-inner{flex-wrap:wrap;gap:8px}.nav{gap:12px}}
@media(max-width:690px){.top-inner{padding:13px 20px;align-items:flex-start}.nav{gap:8px 13px}.nav a{font-size:.82rem}.top{position:static}main{padding:31px 20px 42px}.home-hero{grid-template-columns:1fr 106px;gap:14px}.home-title{padding-top:5px}.home-title h1{font-size:2.1rem}.home-subtitle{font-size:.9rem}.home-contact{gap:.65rem;font-size:.8rem;margin-top:.65rem}.home-photo figcaption{font-size:.65rem}.page-title h1{font-size:2rem}h2{font-size:1.28rem}.pub-tag{font-size:.72rem}.publication{grid-template-columns:55px 1fr;gap:.65rem;padding:1.1rem 0}.news-item{grid-template-columns:80px 1fr;gap:.45rem}.cv-entry{grid-template-columns:95px 1fr;gap:.65rem}.foot{flex-direction:column;padding:17px 20px}.section-title a{white-space:normal}}
@media(max-width:360px){.home-hero{grid-template-columns:1fr}.home-photo{max-width:120px}.home-photo figcaption{text-align:left}}
"""
script="""
(()=>{const pages=[...document.querySelectorAll('.site-page')], nav=[...document.querySelectorAll('[data-nav]')], button=document.getElementById('theme-toggle');
function setTheme(theme){document.documentElement.dataset.theme=theme;button.textContent=theme==='dark'?'Light mode':'Dark mode';button.setAttribute('aria-pressed',String(theme==='dark'))}
setTheme('light');button.addEventListener('click',()=>setTheme(document.documentElement.dataset.theme==='dark'?'light':'dark'));
function show(){let raw=location.hash.slice(1)||'/', [route,anchor]=raw.split('#');if(!route)route='/';let page=pages.find(p=>p.dataset.route===route)||pages.find(p=>p.dataset.route==='/');pages.forEach(p=>p.hidden=p!==page);nav.forEach(a=>{let match=a.dataset.nav===page.dataset.route||(a.dataset.nav==='/teaching/'&&page.dataset.route.startsWith('/teaching/'));if(match)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});document.title=(page.dataset.title==='Home'?'Xiaolei Ren':page.dataset.title+' | Xiaolei Ren')+' · Offline preview';if(anchor){requestAnimationFrame(()=>{const el=[...page.querySelectorAll('[data-anchor]')].find(x=>x.dataset.anchor===anchor);if(el)el.scrollIntoView();else window.scrollTo(0,0)})}else window.scrollTo(0,0)}
window.addEventListener('hashchange',show);show();
document.querySelector('.skip-link').addEventListener('click',e=>{e.preventDefault();document.getElementById('content').focus();document.getElementById('content').scrollIntoView()});
const search=document.getElementById('publication-search');const pubPage=pages.find(p=>p.dataset.route==='/publications/');const articles=[...pubPage.querySelectorAll('.publication')], yearHeaders=[...pubPage.querySelectorAll('.pub-year')];function filter(){const q=search.value.trim().toLowerCase();let count=0;articles.forEach(a=>{const matched=a.textContent.toLowerCase().includes(q);a.hidden=!matched;if(matched)count++});yearHeaders.forEach(h=>h.hidden=!articles.some(a=>!a.hidden&&a.dataset.year===h.dataset.year));document.getElementById('pub-count').textContent=count+' of '+articles.length}
search.addEventListener('input',filter);filter();
})()
"""
# rewrite() prefixes user-facing IDs; restore those used by the preview-only JS and label.
sections=sections.replace('id="anchor-publications-publication-search"','id="publication-search"').replace('id="anchor-publications-pub-count"','id="pub-count"')
doc='<!doctype html>\n<html lang="en" data-theme="light" data-ren-palette="must"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Xiaolei Ren · Offline preview</title><style>'+css+extra_css+'</style></head><body><a class="skip-link" href="#content">Skip to content</a><header class="top"><div class="top-inner"><a href="#/" class="brand">Xiaolei Ren</a><nav class="nav" aria-label="Main navigation">'+navhtml+'<button class="mode" id="theme-toggle" aria-pressed="false">Dark mode</button></nav></div></header><main id="content" tabindex="-1">'+sections+'</main><footer class="foot"><p>© Xiaolei Ren · <a href="https://github.com/alshedivat/al-folio">al-folio</a> · Netlify</p><p class="preview-label">Offline design preview · Not the deployed website</p></footer><script>'+script+'</script></body></html>'
out.write_text(doc)
print('Saved',out, 'routes:',', '.join(routes),'bytes:',out.stat().st_size)
