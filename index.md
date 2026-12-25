
---
layout: default
title: "Ética, IA y Sociedad"
---

# Ética, IA y Sociedad

Una exploración de la inteligencia, la conciencia, la ciencia ficción y nuestra propia humanidad.

## El corazón del lago

Una serie de ensayos nacida de una conversación de Navidad sobre el caso EIM-1.

{% assign entradas = site.posts | sort: "orden" %}
{% for post in entradas %}
<div class="entry{% if post.image %} entry-with-image{% endif %}">
  {% if post.image %}
  <a href="{{ post.url | relative_url }}">
    <img class="thumbnail"
         src="{{ post.image | relative_url }}"
         alt="{{ post.title | escape }}"
         loading="lazy">
  </a>
  {% endif %}
  <div class="entry-text">
    <div class="meta">{{ post.date | date: "%d/%m/%Y" }} · {{ post.tipo | escape }}</div>
    <h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
    <p>{{ post.description | escape }}</p>
  </div>
</div>
{% endfor %}
