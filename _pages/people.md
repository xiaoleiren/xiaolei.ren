---
layout: page
title: People
permalink: /people/
nav: true
nav_order: 3
---

<div class="ren-labheader">
  <div class="ren-labmark" role="img" aria-label="Program Analysis and Trustworthy Systems Laboratory logo"></div>
  <div>
    <h2>{{ site.data.people.lab_name }}</h2>
    <p class="ren-chinese" lang="zh">{{ site.data.people.lab_name_zh }}</p>
    <p>{{ site.data.people.center }}<br><span class="ren-chinese" lang="zh">{{ site.data.people.center_zh }}</span><br>{{ site.data.people.institution }}</p>
  </div>
</div>

<h2 class="ren-section-head">Principal investigator</h2>
<section class="ren-pi">
  <img src="{{ '/assets/img/xiaolei-ren.jpg' | relative_url }}" alt="Xiaolei Ren" width="110" height="145" loading="lazy">
  <div>
    <h3><a href="{{ '/' | relative_url }}">Xiaolei Ren</a></h3>
    <p>Assistant Professor · School of Computer Science and Engineering, MUST</p>
    <p><a href="{{ '/research/' | relative_url }}">Research</a> · <a href="mailto:xlren@must.edu.mo">Email</a></p>
  </div>
</section>

<h2 class="ren-section-head">Current students</h2>
{% for group in site.data.people.groups %}
<h3 class="ren-student-group">{{ group.title }}</h3>
<div class="ren-people-grid">
  {% for person in group.members %}
  <article class="ren-person">
    <div class="ren-portrait ren-portrait-{{ person.photo }}" role="img" aria-label="Portrait of {{ person.name | escape }}"></div>
    <div class="ren-person-text">
      <h3>{{ person.name }}</h3>
      <p class="ren-role">{{ person.role }} · MUST</p>
      {% for degree in person.prior %}
      <p class="ren-education">{{ degree }}</p>
      {% endfor %}
    </div>
  </article>
  {% endfor %}
</div>
{% endfor %}

<h2 class="ren-section-head" id="alumni">Alumni</h2>
{% for cohort in site.data.people.alumni %}
<h3 class="ren-student-group">{{ cohort.title }}</h3>
<ul class="ren-alumni-list">
  {% for person in cohort.members %}
  <li>
    <strong class="ren-alumni-name">{{ person.name | escape }}</strong>
    <span class="ren-alumni-destination">Master’s student, {{ person.destination | escape }}</span>
  </li>
  {% endfor %}
</ul>
{% endfor %}

<div class="ren-opportunity" markdown="1">
**Join our laboratory.** We welcome motivated students interested in software security, program analysis and trustworthy AI. [Research opportunities](/join/).
</div>
