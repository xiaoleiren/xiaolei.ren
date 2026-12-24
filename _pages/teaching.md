---
layout: page
title: Teaching
permalink: /teaching/
nav: true
nav_order: 4
description: Courses in embedded systems, security and software engineering.
---

My teaching emphasizes hands-on systems building, project-based learning, security-aware engineering, and collaborative development.

<div class="ren-course-list">
{% assign ordered_courses = site.teachings | sort: "course_order" %}
{% for course in ordered_courses %}
<a class="ren-course" href="{{ course.url | relative_url }}">
  <div>
    <span class="ren-course-level">{{ course.level }}</span>
    <h3>{{ course.title }}</h3>
    <p>{{ course.description }}</p>
  </div>
  <span class="ren-course-arrow" aria-hidden="true">→</span>
</a>
{% endfor %}
</div>

## Student projects

Selected student projects may be showcased here with participants’ permission.
