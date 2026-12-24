"""Post-build gate for Netlify deploy previews and production builds."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import sys

root = Path("_site")
required = [
    "index.html", "research/index.html", "publications/index.html",
    "people/index.html", "teaching/index.html", "service/index.html",
    "join/index.html", "news/index.html",
    "teaching/embedded-systems-design/index.html",
    "teaching/computer-network-security/index.html",
    "teaching/software-project-management/index.html",
    "teaching/advanced-it/index.html", "teaching/cybersecurity/index.html",
    "assets/img/xiaolei-ren.jpg", "assets/img/lab/roster-original.png", "assets/css/ren.css", "apple-touch-icon.png",
]
errors = []
for path in required:
    if not (root / path).is_file() or (root / path).stat().st_size == 0:
        errors.append("Missing or empty built file: " + path)
if not errors:
    people = (root / "people/index.html").read_text(encoding="utf-8")
    for word in ["Ketang Chen", "Junxi Chen", "Binsheng Feng", "Wenjie Cao", "Liangchen Chen", "Program Analysis and Trustworthy Systems Laboratory", "Software Security and Reliability Research Center", "Current students", "PhD students", "Undergraduate students"]:
        if word not in people:
            errors.append("Missing team content: " + word)
    # Verify the alumni cohort and each name/destination pair, not just isolated text.
    if 'id="alumni"' not in people or "Graduated July 2026" not in people or "Undergraduate thesis supervision" not in people:
        errors.append("Missing alumni cohort details")
    import re
    for name, destination in [
        ("Zimo Pi", "National University of Singapore (NUS)"),
        ("Jiahao Zhu", "Nanyang Technological University, Singapore (NTU)"),
        ("Zhenshi Zhou", "University of Southern California (USC)"),
    ]:
        pattern = r'<li>\s*<strong class="ren-alumni-name">' + re.escape(name) + r'</strong>\s*<span class="ren-alumni-destination">Master’s student, ' + re.escape(destination) + r'</span>\s*</li>'
        if not re.search(pattern, people):
            errors.append("Missing or incorrect alumni entry: " + name)
    for path in required:
        if not path.endswith(".html"):
            continue
        html = (root / path).read_text(encoding="utf-8")
        if "assets/css/ren.css" not in html:
            errors.append("Missing site styles: " + path)
    # Check explicit site-owned links and local image paths; upstream plugin/CDN links are external.
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.paths = []
            self.ids = set()
            self.palette = None
            self.home_flag = None
        def handle_starttag(self, tag, attrs):
            for k,v in attrs:
                if k == "id":
                    self.ids.add(v)
                if tag == "html" and k == "data-ren-palette":
                    self.palette = v
                if tag == "html" and k == "data-ren-home":
                    self.home_flag = v
                if k in ("href","src") and v and v.startswith("/") and not v.startswith("//"):
                    self.paths.append(v)
    for path in required:
        if not path.endswith(".html"):
            continue
        parser=Links()
        parser.feed((root/path).read_text(encoding="utf-8"))
        for href in parser.paths:
            route=unquote(urlsplit(href).path).lstrip("/")
            if route.startswith(("assets/img/lab/","assets/img/xiaolei-ren.jpg","assets/css/ren.css","teaching/")) or route.rstrip("/") in ("research","people","publications","service","join","teaching","news","cv"):
                dest=root/route
                if not (dest.is_file() or (dest/"index.html").is_file()):
                    errors.append(f"Broken site-owned link in {path}: {href}")
    service = (root / "service/index.html").read_text(encoding="utf-8")
    for word in ["Making Reinforcement Learning Practical for Manipulation", "Advancing Policy Learning for Robotic Manipulation", "International Symposium on Software Reliability Engineering", "International Conference on Intelligent Robots and Systems", "Conference on Computer and Communications Security", "Macao community volunteer", "15th National Games", "12th National Games for Persons with Disabilities", "Star Volunteer Commendation Scheme", "Silver Award"]:
        if word not in service:
            errors.append("Missing conference details: " + word)
    research = (root / "research/index.html").read_text(encoding="utf-8")
    for word in ["Compiler Optimization and Binary Code Security", "Runtime Efficiency and Code Security", "Systematic Concurrency Verification and Repair for Rust-Based Critical Software (PI, 2026–2029)", "Science and Technology Development Fund"]:
        if word not in research:
            errors.append("Missing research funding detail: " + word)
    if 'data-ren-research="true"' not in research:
        errors.append("Missing Research page-specific styling flag")
    for word in ["0011/2025/ITP1", "0134/2024/RIB2"]:
        if word in research:
            errors.append("Unwanted funding reference: " + word)
    if "Einstein" in (root/"publications/index.html").read_text(encoding="utf-8"):
        errors.append("Demo bibliography was not removed")
    if (root / "cv/index.html").is_file():
        errors.append("CV page should not be published")
    home = (root / "index.html").read_text(encoding="utf-8")
    home_parser = Links()
    home_parser.feed(home)
    if "experience" not in home_parser.ids:
        errors.append("Missing legacy experience anchor on home")
    if home_parser.palette != "must" or home_parser.home_flag != "true":
        errors.append("Missing homepage identity styling attributes")
if errors:
    print("\n".join(errors),file=sys.stderr)
    sys.exit(1)
print("Built-site verification passed: required pages, team roster, stylesheet and site-owned links.")
