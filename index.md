---
layout: default
title: "Ética, IA y Sociedad"
---

# Ética, IA y Sociedad

Un espacio personal de reflexión sobre la inteligencia artificial, la filosofía, la ética y la sociedad. Ensayos, experimentos mentales y conexiones con la ciencia ficción para explorar nuestra relación con la tecnología y comprender qué significa ser humano.

{% assign entradas = site.posts | sort: "orden" %}
{% for post in entradas %}
<div class="entry{% if post.image %} entry-with-image{% endif %}">

  <div class="entry-heading">
    <div class="meta">{{ post.date | date: "%d/%m/%Y" }} · {{ post.tipo | escape }}</div>
    <h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
  </div>

  {% if post.image %}
  <a class="entry-image" href="{{ post.url | relative_url }}">
    <img class="thumbnail"
         src="{{ post.image | relative_url }}"
         alt="{{ post.title | escape }}"
         loading="lazy">
  </a>
  {% endif %}

  <p class="entry-description">{{ post.description | escape }}</p>

</div>
{% endfor %}
