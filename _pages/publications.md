---
layout: showcase
title: Publications
kicker: Peer-reviewed research
permalink: /publications/
nav_section: Publications
description: Research spanning molecular dynamics, NMR prediction, protein interactions, computational chemistry, educational models, pharmaceutical delivery, and applications of machine learning across disciplines.
---
{% include publication-metrics.html %}
<p class="publication-legend"><span class="first-author-star" aria-hidden="true">&#9733;</span> First-author publication</p>
<p><a class="action secondary" href="{{ '/files/citations/publications.bib' | relative_url }}" download>Download all citations (BibTeX)</a></p>
<form class="publication-filters" data-publication-filters hidden aria-label="Filter publications">
  <label>Search title or author<input type="search" name="query" autocomplete="off"></label>
  <label>Year<select name="year"><option value="">All years</option>{% assign years = site.publications | sort: 'date' | reverse %}{% assign previous_year = '' %}{% for paper in years %}{% assign year = paper.date | date: '%Y' %}{% if year != previous_year %}<option value="{{ year }}">{{ year }}</option>{% assign previous_year = year %}{% endif %}{% endfor %}</select></label>
  <label>Theme<select name="theme"><option value="">All themes</option>{% assign themes = site.publications | map: 'publication_theme' | uniq | sort %}{% for theme in themes %}<option value="{{ theme | escape }}">{{ theme }}</option>{% endfor %}</select></label>
  <label class="filter-checkbox"><input type="checkbox" name="first"> First author only</label><button type="reset">Clear filters</button>
</form>
<p data-publication-count role="status" aria-live="polite"></p>
<div data-publication-list>
{% assign papers = site.publications | sort: 'date' | reverse %}
{% for paper in papers %}{% include publication-row.html paper=paper %}{% endfor %}

</div>
<p data-publication-empty hidden>No publications match these filters. Try another year, theme, or search term.</p>
