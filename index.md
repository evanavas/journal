---
layout: default
title: "Ética, IA y Sociedad"
---

# Ética, IA y Sociedad

Investigación documental, análisis técnico y ensayos sobre inteligencia artificial, filosofía, ética y sociedad. A través de estudios de caso y conexiones con la ciencia, la tecnología, la literatura y la ciencia ficción, exploramos la alineación de la IA, la autonomía y la conciencia para comprender nuestra relación con la tecnología y la condición humana.

{% assign entradas = site.posts | sort: "orden" %}
{% for post in entradas %}
<div class="entry{% if post.image %} entry-with-image{% endif %}">

  <div class="entry-heading">
    <div class="meta">{{ post.tipo | escape }}, {{ post.date | date: "%d/%m/%Y" }}</div>
    <h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
  </div>

  {% if post.image %}
  <a class="entry-image" tabindex="-1" aria-hidden="true" href="{{ post.url | relative_url }}">
    <img class="thumbnail"
         src="{{ post.image | relative_url }}"
         alt=""
         width="1200" height="900"
         loading="lazy">
  </a>
  {% endif %}

  <p class="entry-description">{{ post.description | escape }}</p>

</div>
{% endfor %}
