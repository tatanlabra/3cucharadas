---
layout: archive
title: "Site Map"
description: "Browseable index of all pages, territorial explorers, methodological annexes, and English articles published on 3 Cucharadas."
permalink: /sitemap/
lang: en
ref: sitemap
author_profile: false
---

All the posts and pages published on this site.

<h2>Pages</h2>
{% for post in site.pages %}
  {% assign url_tail = post.url | slice: -1 %}
  {% assign lang_noindex = false %}
  {% if post.noindex_langs contains "en" %}{% assign lang_noindex = true %}{% endif %}
  {% if post.title and url_tail == "/" and post.sitemap != false and post.noindex != true and lang_noindex == false %}
    {% include archive-single.html %}
  {% endif %}
{% endfor %}

<h2>Posts</h2>
{% for post in site.posts %}
  {% include archive-single.html %}
{% endfor %}

{% capture written_label %}'None'{% endcapture %}

{% for collection in site.collections %}
{% unless collection.output == false or collection.label == "posts" %}
  {% capture label %}{{ collection.label }}{% endcapture %}
  {% if label != written_label %}
  <h2>{{ label }}</h2>
  {% capture written_label %}{{ label }}{% endcapture %}
  {% endif %}
{% endunless %}
{% for post in collection.docs %}
  {% unless collection.output == false or collection.label == "posts" %}
  {% include archive-single.html %}
  {% endunless %}
{% endfor %}
{% endfor %}
