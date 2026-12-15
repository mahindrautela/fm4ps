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

The session order and suggested readings are provisional. USNCCM19 has not published session times.

| Session | Slides | Colab | Readings |
|:--------|:------:|:-----:|:---------|
| **Model fundamentals**<br>Transformers, diffusion models, and flow matching for scientific machine learning. | - | - | - |
| **MORPH and SensOFormer**<br>Architectures for partial differential equations and accelerator sensor data. | - | - | [MORPH][morph]<br>[SensOFormer][sensoformer] |
| **Pretraining and adaptation**<br>Distributed training, parallelism, supervised and physics-informed fine-tuning, reinforcement learning, and low-rank adaptation (LoRA). | - | - | [Inverse estimation][inverse]<br>[Model transfer][transfer] |
| **Hands-on demonstrations**<br>Run and fine-tune models on data from fluid dynamics, fracture mechanics, and particle accelerators. | - | - | [Flow control][control] |
{: .sessions }

## Related publications

1. M. Rautela et al. [MORPH: PDE Foundation Models with Arbitrary Data Modality][morph]. *TMLR*, 2026.
2. M. Rautela and A. Scheinker. [SensOFormer: Foundation Models for Particle Accelerators][sensoformer]. *NeurIPS*, 2026.
3. M. Rautela et al. [Physics Foundation Models for Efficient Control of Fluid Flows][control]. *ML4PS*, 2026.
4. M. Rautela et al. [PDE foundation model-accelerated inverse estimation of system parameters in inertial confinement fusion][inverse]. *IEEE IPDPS*, 2026.
5. M. Rautela et al. [Out-of-distribution transfer of PDE foundation models to material dynamics under extreme loading][transfer]. *ICLR AI&PDE Workshop*, 2026.

[morph]: https://arxiv.org/abs/2509.21670v4
[sensoformer]: https://arxiv.org/abs/2611.02031
[control]: https://arxiv.org/abs/2610.15173
[inverse]: https://arxiv.org/abs/2603.04606
[transfer]: https://arxiv.org/abs/2603.04354
