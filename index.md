---
layout: home
title: Home
permalink: /
nav_order: 1
---

# {{ site.title }}

<img src="{{ '/assets/images/flow.png' | relative_url }}" alt="Streamlines around a cylinder and the alternating vortices in its wake" width="1080" height="420">

Can a model trained on fluid flows predict how a crack grows in a solid?
This course explores what foundation models learn from simulations and sensor data,
how to adapt them to new physical systems, and where that transfer breaks down.

## Course offerings

{% assign offerings = site.pages | where: "offering", true | sort: "nav_order" %}
{% for course in offerings %}
<article class="offering">
  <h3 class="no_anchor"><a href="{{ course.url | relative_url }}">{{ course.title }}</a> · {{ course.code }}</h3>
  <p>{{ course.course_title }}</p>
  <p>{{ course.course_date | date: "%B %-d, %Y" }} · {{ course.location }}</p>
</article>
{% endfor %}
