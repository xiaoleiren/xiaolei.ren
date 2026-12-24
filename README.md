# Xiaolei Ren | Academic Website

Academic website for Xiaolei Ren, Macau University of Science and Technology.
Built on the official MIT-licensed **al-folio v1.x** starter (upstream main snapshot, commit 9763441, downloaded 2026-12-25).
Original site: https://github.com/xiaoleiren/xiaolei.ren
Hosting: GitHub + Netlify; production domain: https://xiaolei.ren

## Content workflow

- Home: `_pages/about.md`
- Research & service: `_pages/research.md`, `_pages/service.md`
- Publications: `_bibliography/papers.bib` (BibTeX, select homepage entries with `selected={true}`)
- Team: `_data/people.yml` + `_pages/people.md` (grouped by degree; actual member names and education).
- Teaching: `_teachings/*.md`; each is a separate course with its own permalink. Add official `schedule` rows and materials when ready.
- Short academic background: `_pages/about.md` (no separate CV page).
- Theme refinements: `assets/css/ren.css`; `_plugins/ren_style.rb` includes the stylesheet after upstream styles without overriding the gem.
- Original user-provided team photo artwork resides at `assets/img/lab/roster-original.png`. The portraits and lab mark are displayed using CSS sprite positioning; no AI retouching or fabricated imagery.

## Local build

Install Ruby 3.3.5, Node 22, Python 3 and Bundler 4.0.6; from the repository root:

```sh
gem install bundler -v 4.0.6
bundle install
bash scripts/build.sh
bundle exec jekyll serve
```

See [DEPLOYMENT.md](DEPLOYMENT.md) before changing the production branch.

## License

The upstream al-folio MIT license is retained in LICENSE.
The original Hugo project license is retained in LICENSE-HUGO.md.
The professor's own portrait, laboratory artwork, and academic content remain subject to their respective rights; do not reuse team photos without permission.

For a Chinese deployment guide, see [docs/DEPLOYMENT_ZH.md](docs/DEPLOYMENT_ZH.md). The independent offline preview is a demonstration of the site’s content and proposed layout; actual al-folio build output may differ.

## Optional offline design preview

The separately supplied single HTML file can be opened in a standard browser without installation. To regenerate it after content updates, install Pandoc and Python packages PyYAML and lxml, then run:

```sh
python3 scripts/make_offline_preview.py . /tmp/xiaolei_ren_preview.html
```

This optional tool is not part of the Jekyll/Netlify build. It renders a proposed layout using the same data and custom styles; it is not a replacement for Jekyll or the required live Deploy Preview.

## Color theme

The final visual identity uses blue #145BBB unchanged from V3 and bright yellow #FFDD00 inspired by the lab room. It is not an official university color specification. Yellow is used for accents, not small text on white. The comparison palette controls have been removed from the V4 preview.
