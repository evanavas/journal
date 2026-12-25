---
layout: default
title: "Ética, IA y Sociedad"
---
# Ética, IA y Sociedad

Una exploración de la inteligencia, la conciencia, la ciencia ficción y nuestra propia humanidad.

## Heart of the Lake

Una serie de ensayos nacida de una conversación de Navidad sobre el caso EIM-1.

{% assign entradas = site.posts | sort: "orden" %}
{% for post in entradas %}
<div class="entry">
  <div class="meta">{{ post.date | date: "%d/%m/%Y" }} · {{ post.tipo | escape }}</div>
  <h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
  <p>{{ post.description | escape }}</p>
</div>
{% endfor %}
