---
layout: page
title: USNCCM19
permalink: /usnccm19/
nav_order: 2
offering: true
code: SC-01
course_title: Foundation Models for Physical Systems
course_date: 2027-07-25
location: Pasadena Convention Center, Pasadena, California
image: /assets/images/usnccm19-sc01.png
course_plan: /assets/usnccm19/course-plan.docx
description: A USNCCM19 short course with Mahindra Rautela on pretraining and adapting foundation models for physical systems.
---

{{ page.title }} · Short course {{ page.code }}
{: .course-label }

# {{ page.course_title }}

## Overview

<a class="course-poster" href="{{ page.image | relative_url }}">
  <img src="{{ page.image | relative_url }}" width="1080" height="1350" alt="">
  View poster
</a>
In this short course, you'll learn how researchers train a foundation model on
many datasets and adapt it to a new problem. We'll compare how MORPH represents
simulated fields and how SensOFormer learns from accelerator sensors, then run
and fine-tune pretrained models in Google Colab.

**Instructor** &nbsp; {{ site.author }}, Los Alamos National Laboratory

## Logistics

Date
: {{ page.course_date | date: "%A, %B %-d, %Y" }}

Location
: {{ page.location }}

Registration
: February 15 to July 12, 2027, through the congress

Fee
: $300, including course materials, lunch, and breaks

[Official USNCCM19 listing for SC-01](https://usnccm19.usacm.org/short-courses)

## Planned sessions

The lecture order is provisional. USNCCM19 has not published session times.
<a href="{{ page.course_plan | relative_url }}" download>Download the course plan (Word)</a>

<table class="sessions" aria-labelledby="planned-sessions">
  <thead>
    <tr>
      <th scope="col">Lecture</th>
      <th scope="col">Slides</th>
      <th scope="col">Colab</th>
      <th scope="col">Readings</th>
    </tr>
  </thead>
  <tbody>
    {% for lecture in site.data.usnccm19_plan %}
    <tr>
      <td>
        <strong>{{ forloop.index }}. {{ lecture.title | escape }}</strong><br>
        {{ lecture.topics | join: " · " | escape }}
      </td>
      <td>{% if lecture.slides %}<a href="{{ lecture.slides | escape }}">Slides</a>{% else %}-{% endif %}</td>
      <td>{% if lecture.colab %}<a href="{{ lecture.colab | escape }}">Colab</a>{% else %}-{% endif %}</td>
      <td>
        {% for paper in lecture.readings %}
        <a href="{{ paper.url | escape }}">{{ paper.label | escape }}</a>{% unless forloop.last %}<br>{% endunless %}
        {% else %}-{% endfor %}
      </td>
    </tr>
    {% endfor %}
  </tbody>
</table>
