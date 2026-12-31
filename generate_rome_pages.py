#!/usr/bin/env python3
"""
generate_rome_pages.py
Generates the 3 shareable Rome wedding invitation tier pages designed directly
from the original physical invitation stationery suite (April 16–18, 2027).

Design principles:
- Pure bespoke letterpress stationery aesthetic (no pills/bubbles, no outlined
  text boxes, no gold square buttons, no AI checklist widgets)
- Clean cinematic hero (no top RSVP button)
- Formal invitation letterhead with understated typographic Day 1 / 2 / 3 links
- Strictly ONE stationery card per day (Nuptial Mass & Villa Aurelia
  Celebration unified into a single Saturday card & single RSVP link)
- Compact closing footer (no progress counter, no "Rome · April 2027")

Tiers generated (written to both `<slug>.html` and `<slug>/index.html`):
  1. /rome-weekend     -> Day 1 (Fri) + Day 2 (Sat unified) + Day 3 (Sun)
  2. /rome-celebration -> Day 1 (Sat unified) + Day 2 (Sun)
  3. /rome-wedding     -> The Wedding Day (Sat unified)
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FORMS = {
    'friday': 'https://docs.google.com/forms/d/e/1FAIpQLScnAxqPl-v2UsJpcwrP4KI8pA-K7yuB2IQ0kiaNYPgmIiKkzw/viewform',
    'saturday': 'https://docs.google.com/forms/d/e/1FAIpQLSc5mbpl4BF0HgIGPjJ4qNi5yNwmpW8wFzU7R-s-q0V5IOvZ6w/viewform',
    'sunday': 'https://docs.google.com/forms/d/e/1FAIpQLScNGrd-BhRLHgsv7MqSiZGULdjoRHnBxldXs8Otg7kPqasauQ/viewform',
}

TIERS = [
    {
        'slug': 'rome-weekend',
        'title': 'Elia & Daniel | Rome · 16–18 April 2027',
        'og_title': 'Elia & Daniel | Rome Wedding · 16–18 April 2027',
        'og_desc': (
            "Join us in Rome from 16 to 18 April 2027 — Terrazza Ciampini, "
            "St Peter's Basilica, Villa Aurelia & Hotel Hassler Roma. "
            "Kindly reply by 31 January 2027."
        ),
        'hero_dates': '16 · 17 · 18 APRIL 2027',
        'has_friday': True,
        'has_sunday': True,
    },
    {
        'slug': 'rome-celebration',
        'title': 'Elia & Daniel | Rome · 17–18 April 2027',
        'og_title': 'Elia & Daniel | Rome Wedding · 17–18 April 2027',
        'og_desc': (
            "Join us in Rome on 17 & 18 April 2027 — St Peter's Basilica, "
            "Villa Aurelia & Hotel Hassler Roma. Kindly reply by 31 January 2027."
        ),
        'hero_dates': '17 · 18 APRIL 2027',
        'has_friday': False,
        'has_sunday': True,
    },
    {
        'slug': 'rome-wedding',
        'title': 'Elia & Daniel | Rome · 17 April 2027',
        'og_title': 'Elia & Daniel | Rome Wedding · 17 April 2027',
        'og_desc': (
            "The marriage of Elia Mercedes Innamorati & Daniel Alexander Meister "
            "on Saturday, 17 April 2027 at St Peter's Basilica & Villa Aurelia, Rome. "
            "Kindly reply by 31 January 2027."
        ),
        'hero_dates': 'SATURDAY, 17 APRIL 2027',
        'has_friday': False,
        'has_sunday': False,
    },
]


def img_tag(path_from_root: str, rel: str, alt: str, css_class: str = '', version: str = '5') -> str:
    cls = f' class="{css_class}"' if css_class else ''
    web_src = f'/{path_from_root}?v={version}'
    local_src = f'{rel}{path_from_root}?v={version}'
    return (
        f'<img src="{web_src}" '
        f'onerror="this.onerror=null;this.src=\'{local_src}\';" '
        f'alt="{alt}"{cls}>'
    )


def get_day_plan(has_friday: bool, has_sunday: bool) -> list[dict]:
    """Return ordered list of days for the tier with exact Day 1 / Day 2 / Day 3 labels."""
    days = []
    idx = 1
    if has_friday:
        days.append({
            'key': 'friday',
            'anchor': 'friday',
            'day_label': f'Day {idx}',
            'short_date': '16 April',
            'full_date': 'Friday, 16 April 2027',
        })
        idx += 1

    is_multi = has_friday or has_sunday
    days.append({
        'key': 'saturday',
        'anchor': 'saturday',
        'day_label': f'Day {idx}' if is_multi else 'The Wedding Day',
        'short_date': '17 April',
        'full_date': 'Saturday, 17 April 2027',
    })
    idx += 1

    if has_sunday:
        days.append({
            'key': 'sunday',
            'anchor': 'sunday',
            'day_label': f'Day {idx}',
            'short_date': '18 April',
            'full_date': 'Sunday, 18 April 2027',
        })
    return days


def render_sticky_nav_links(days: list[dict]) -> str:
    if len(days) == 1:
        return (
            '      <a href="#saturday" class="sticky-nav-link">Wedding Day</a>\n'
            '      <a href="#saturday-rsvp" class="sticky-nav-link">RSVP</a>'
        )
    links = []
    for d in days:
        links.append(
            f'      <a href="#{d["anchor"]}" class="sticky-nav-link" data-nav-section="{d["anchor"]}">'
            f'{d["day_label"]}</a>'
        )
    return '\n'.join(links)


def render_intro_day_bar(days: list[dict]) -> str:
    if len(days) == 1:
        return """          <div class="intro-rsvp-note">
            <p class="intro-note-text">
              Kindly reply by <strong>31 January 2027</strong> using the RSVP link below.
            </p>
          </div>"""

    links = []
    for idx, d in enumerate(days):
        sep = '              <span class="intro-link-sep" aria-hidden="true">/</span>\n' if idx > 0 else ''
        links.append(
            f'{sep}              <a href="#{d["anchor"]}" class="intro-day-link">'
            f'<span class="intro-day-num">{d["day_label"]}</span> '
            f'<span class="intro-day-date">&middot; {d["short_date"]}</span>'
            f'</a>'
        )
    links_html = '\n'.join(links)
    return f"""          <div class="intro-rsvp-note">
            <p class="intro-note-text">
              Please RSVP for each day below by <strong>31 January 2027</strong> &mdash; one short form per day.
            </p>
            <div class="intro-day-links">
{links_html}
            </div>
          </div>"""


def render_friday_card(rel: str, day_info: dict, band_class: str) -> str:
    top_arch = img_tag('assets/images/invitation/botanical_friday_top.png', rel, '', 'botanical-arch-img')
    crest = img_tag('assets/images/invitation/ed_crest_gold_blue.png', rel, 'E &amp; D Monogram Crest', 'ed-crest-img ed-crest-desktop')
    crest_mobile = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'ed-monogram-mobile')
    bot_arch = img_tag('assets/images/invitation/botanical_friday_bottom.png', rel, '', 'botanical-arch-img')

    return f"""    <!-- DAY 1 · FRIDAY, 16 APRIL 2027: COCKTAIL RECEPTION -->
    <section class="stationery-band {band_class}" id="friday">
      <article class="stationery-card reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {top_arch}
        </div>

        <div class="card-inner">
          <div class="card-crest-wrap crest-in-arch">
            {crest}
            {crest_mobile}
          </div>

          <div class="day-header">
            <span class="day-num">{day_info['day_label']}</span>
            <span class="day-sep" aria-hidden="true">&middot;</span>
            <span class="day-date">{day_info['full_date']}</span>
          </div>

          <h2 class="card-script-title">Cocktail Reception</h2>
          <p class="card-readable-lead">
            An evening in Rome on the eve of our wedding.
          </p>

          <div class="event-details-flow">
            <div class="event-time">6:00 PM</div>
            <div class="event-venue">Terrazza Ciampini</div>
            <div class="event-address">Piazza della Trinit&agrave; dei Monti, 2, Roma</div>
            <div class="venue-map-link">
              <a href="https://maps.google.com/?q=Terrazza+Ciampini+Piazza+della+Trinita+dei+Monti+2+Roma" target="_blank" rel="noopener" class="editorial-text-link">View on Google Maps</a>
            </div>

            <div class="editorial-note">
              <div class="editorial-kicker">Dress Code</div>
              <p class="editorial-text">Elegant Cocktail Attire</p>
            </div>
          </div>

          <div class="card-actions">
            <a href="{FORMS['friday']}" target="_blank" rel="noopener" class="editorial-rsvp-link">
              <span>RSVP for {day_info['day_label']}</span>
              <span class="link-arrow" aria-hidden="true">&rarr;</span>
            </a>
          </div>
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {bot_arch}
        </div>
      </article>
    </section>
"""


def render_saturday_card(slug: str, rel: str, day_info: dict, band_class: str, is_multi: bool) -> str:
    local_guide = f"{rel}vatican-entrance.html?from={slug}"
    web_guide = f"/vatican-entrance.html?from={slug}"

    vat_top = img_tag('assets/images/invitation/botanical_vatican_top.png', rel, '', 'botanical-arch-img')
    vat_bot = img_tag('assets/images/invitation/botanical_vatican_bottom.png', rel, '', 'botanical-arch-img')
    cross_img = img_tag('assets/images/invitation/vatican_cross_gold.png', rel, '', 'vatican-cross-img')
    st_peters_sketch = img_tag(
        'assets/images/st_peters_illustration.png',
        rel,
        "Architectural illustration of St Peter's Basilica, Vatican City",
        'venue-sketch-img',
        version='1'
    )
    villa_sketch = img_tag(
        'assets/images/villa_aurelia_illustration.png',
        rel,
        'Architectural illustration of Villa Aurelia, Rome',
        'venue-sketch-img',
        version='2'
    )
    ed_gold = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'ed-monogram-img')

    rsvp_cta_label = f"RSVP for {day_info['day_label']}" if is_multi else "RSVP for Saturday"

    return f"""    <!-- {day_info['day_label'].upper()} · SATURDAY, 17 APRIL 2027: UNIFIED CEREMONY & CELEBRATION CARD -->
    <section class="stationery-band {band_class}" id="saturday">
      <article class="stationery-card reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {vat_top}
        </div>

        <div class="card-inner saturday-ceremony-inner">
          <div class="card-cross-wrap" aria-hidden="true">
            {cross_img}
          </div>

          <div class="day-header">
            <span class="day-num">{day_info['day_label']}</span>
            <span class="day-sep" aria-hidden="true">&middot;</span>
            <span class="day-date">{day_info['full_date']}</span>
          </div>

          <h2 class="card-script-title card-script-title-spacious">The Wedding Day</h2>

          <!-- PART 1: THE NUPTIAL MASS -->
          <div class="wedding-part">
            <div class="part-time-kicker">The Ceremony</div>
            <h3 class="part-heading">The Nuptial Mass</h3>
            <p class="part-subline">
              Celebrated by His Eminence Cardinal Fernando V&eacute;rgez Alzaga
            </p>

            <div class="event-details-flow">
              <div class="event-time">3:30 PM</div>
              <div class="event-venue">Cappella del Coro (Choir Chapel)</div>
              <div class="event-address">St Peter's Basilica, Vatican City</div>
              <div class="venue-map-link">
                <a href="{web_guide}" onclick="this.href=location.protocol==='file:'?'{local_guide}':'{web_guide}'" class="editorial-text-link">Vatican Arrival Information &amp; Map &rarr;</a>
              </div>

              <div class="editorial-note">
                <div class="editorial-kicker">Dress Code</div>
                <p class="editorial-text">
                  <strong>Formal Attire</strong><br>
                  Ladies: Elegant formal dresses with shoulders and knees covered (Vatican dress code).<br>
                  Gentlemen: Dark suits.
                </p>
              </div>
            </div>

            <figure class="venue-sketch-vignette">
              {st_peters_sketch}
            </figure>
          </div>
        </div>

        <!-- PART 2: THE WEDDING CELEBRATION (Villa Aurelia on White Cotton) -->
        <div class="villa-band">
          <div class="card-gold-hairline" aria-hidden="true"></div>

          <div class="villa-band-inner">
            <div class="villa-monogram-wrap">
              {ed_gold}
            </div>

            <div class="part-time-kicker">Dinner &amp; Dancing</div>
            <h3 class="part-heading">The Wedding Celebration</h3>
            <p class="part-subline">
              An evening of celebration, dinner and dancing.
            </p>

            <div class="event-details-flow">
              <div class="event-time">5:30 PM</div>
              <div class="event-venue">Villa Aurelia</div>
              <div class="event-address">Largo di Porta San Pancrazio, 1, Roma</div>

              <div class="editorial-note">
                <div class="editorial-kicker">Transport</div>
                <p class="editorial-text">
                  Private transportation will be provided directly from the Vatican following the ceremony.
                </p>
              </div>
            </div>

            <div class="secondary-links">
              <a href="https://maps.google.com/?q=Villa+Aurelia+Largo+di+Porta+San+Pancrazio+1+Roma" target="_blank" rel="noopener" class="editorial-text-link">View Villa Aurelia on Maps</a>
            </div>

            <figure class="venue-sketch-vignette">
              {villa_sketch}
            </figure>
          </div>

          <div class="card-gold-hairline" aria-hidden="true"></div>
        </div>

        <!-- SINGLE UNIFIED RSVP FOR SATURDAY -->
        <div class="card-inner saturday-rsvp-inner" id="saturday-rsvp">
          <p class="rsvp-helper-note">
            One short form covers both the Ceremony and Villa Aurelia Dinner (including your meal choice: Meat, Fish, or Vegetarian).
          </p>
          <div class="card-actions card-actions-tight">
            <a href="{FORMS['saturday']}" target="_blank" rel="noopener" class="editorial-rsvp-link">
              <span>{rsvp_cta_label}</span>
              <span class="link-arrow" aria-hidden="true">&rarr;</span>
            </a>
          </div>
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {vat_bot}
        </div>
      </article>
    </section>
"""


def render_sunday_card(rel: str, day_info: dict, band_class: str) -> str:
    top_arch = img_tag('assets/images/invitation/botanical_hassler_top.png', rel, '', 'botanical-arch-img')
    crest = img_tag('assets/images/invitation/ed_crest_gold_blue.png', rel, 'E &amp; D Monogram Crest', 'ed-crest-img ed-crest-desktop')
    crest_mobile = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'ed-monogram-mobile')
    steps = img_tag(
        'assets/images/spanish_steps_illustration.png',
        rel,
        'Architectural illustration of the Spanish Steps and Trinit&agrave; dei Monti, Rome',
        'spanish-steps-img'
    )

    return f"""    <!-- {day_info['day_label'].upper()} · SUNDAY, 18 APRIL 2027: A ROMAN FAREWELL -->
    <section class="stationery-band {band_class}" id="sunday">
      <article class="stationery-card reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {top_arch}
        </div>

        <div class="card-inner">
          <div class="card-crest-wrap crest-in-arch">
            {crest}
            {crest_mobile}
          </div>

          <div class="day-header">
            <span class="day-num">{day_info['day_label']}</span>
            <span class="day-sep" aria-hidden="true">&middot;</span>
            <span class="day-date">{day_info['full_date']}</span>
          </div>

          <h2 class="card-script-title">A Roman Farewell</h2>
          <p class="card-readable-lead">
            A farewell lunch as we bring our wedding celebrations to a close.
          </p>

          <div class="event-details-flow">
            <div class="event-time">12:30 PM</div>
            <div class="event-venue">Hotel Hassler Roma</div>
            <div class="event-address">
              Panoramic Terrace, Seventh Floor<br>
              Piazza della Trinit&agrave; dei Monti, 6, Roma
            </div>
            <div class="venue-map-link">
              <a href="https://maps.google.com/?q=Hotel+Hassler+Roma+Piazza+della+Trinita+dei+Monti+6" target="_blank" rel="noopener" class="editorial-text-link">View on Google Maps</a>
            </div>

            <div class="editorial-note">
              <div class="editorial-kicker">Dress Code</div>
              <p class="editorial-text">
                Elegant Daytime Attire<br>
                Jackets requested for gentlemen.
              </p>
            </div>
          </div>

          <div class="card-actions">
            <a href="{FORMS['sunday']}" target="_blank" rel="noopener" class="editorial-rsvp-link">
              <span>RSVP for {day_info['day_label']}</span>
              <span class="link-arrow" aria-hidden="true">&rarr;</span>
            </a>
          </div>

          <figure class="spanish-steps-vignette">
            {steps}
          </figure>
        </div>
      </article>
    </section>
"""


def render_page(tier: dict, is_subfolder: bool) -> str:
    rel = '../' if is_subfolder else ''
    slug = tier['slug']
    has_friday = tier['has_friday']
    has_sunday = tier['has_sunday']

    days = get_day_plan(has_friday, has_sunday)
    is_multi = len(days) > 1

    ed_gold_preloader = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')
    ed_gold_nav = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')
    ed_gold_footer = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')

    letterhead_top = img_tag('assets/images/invitation/botanical_vatican_top.png', rel, '', 'botanical-arch-img')
    letterhead_bot = img_tag('assets/images/invitation/botanical_vatican_bottom.png', rel, '', 'botanical-arch-img')
    letterhead_cross = img_tag('assets/images/invitation/vatican_cross_gold.png', rel, '', 'vatican-cross-img')

    sticky_links_html = render_sticky_nav_links(days)
    intro_day_bar_html = render_intro_day_bar(days)

    events_sections = ''
    for idx, d in enumerate(days):
        band_class = 'band-powder-mist' if idx % 2 == 0 else 'band-parchment'
        if d['key'] == 'friday':
            events_sections += render_friday_card(rel, d, band_class)
        elif d['key'] == 'saturday':
            events_sections += render_saturday_card(slug, rel, d, band_class, is_multi)
        elif d['key'] == 'sunday':
            events_sections += render_sunday_card(rel, d, band_class)

    footer_band_class = 'footer-parchment' if len(days) % 2 == 1 else 'footer-mist'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
  <meta http-equiv="Pragma" content="no-cache">
  <meta http-equiv="Expires" content="0">
  <title>{tier['title']}</title>

  <!-- Link Preview Meta Tags (WhatsApp / iMessage / Email) -->
  <meta property="og:title" content="{tier['og_title']}">
  <meta property="og:description" content="{tier['og_desc']}">
  <meta property="og:image" content="https://innamorati-meister.com/JPGS/03.jpg">
  <meta property="og:url" content="https://innamorati-meister.com/{slug}">
  <meta property="og:type" content="website">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{tier['og_title']}">
  <meta name="twitter:description" content="{tier['og_desc']}">
  <meta name="twitter:image" content="https://innamorati-meister.com/JPGS/03.jpg">

  <link rel="icon" type="image/svg+xml" href="/heart.svg" onerror="this.href='{rel}heart.svg'">
  <link rel="alternate icon" type="image/svg+xml" href="{rel}heart.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Great+Vibes&display=swap" rel="stylesheet">

  <style>
    @font-face {{
      font-family: 'Mozart Script Thin';
      src: url('/assets/fonts/MozartScript-Thin.ttf') format('truetype'),
           url('{rel}assets/fonts/MozartScript-Thin.ttf') format('truetype');
      font-weight: normal;
      font-style: normal;
      font-display: swap;
    }}

    :root {{
      --font-inscription: 'Cinzel', 'Cormorant Garamond', Georgia, serif;
      --font-serif: 'Cormorant Garamond', Georgia, serif;
      --font-script: 'Mozart Script Thin', 'Great Vibes', cursive;

      /* Cohesive all-gold engraved ink palette matching the physical invitation PDF */
      --color-cotton: #FFFFFF;
      --color-parchment: #F6F4EF;
      --color-ivory: #FAF8F4;
      --color-gold: #AD976E;
      --color-gold-deep: #8A7248;
      --color-slate: #A58F67;
      --color-charcoal: #967F55;
      --color-ink: #8A7248;
      --color-hairline: rgba(173, 151, 110, 0.35);
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html {{
      scroll-behavior: smooth;
      overflow-x: hidden;
      max-width: 100%;
    }}

    body {{
      background-color: var(--color-parchment);
      color: var(--color-charcoal);
      font-family: var(--font-serif);
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
      max-width: 100%;
    }}

    /* Calligraphy safety: prevent ligature glitches & ascender/descender clipping */
    .h1-mega,
    .script-couple-name,
    .card-script-title {{
      font-family: var(--font-script);
      font-weight: normal;
      font-variant-ligatures: none;
      font-feature-settings: "liga" 0, "dlig" 0;
      overflow: visible;
    }}

    /* =========================================
       LUXURY ORIGINAL ED MONOGRAM PRELOADER
       ========================================= */
    .site-preloader {{
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      height: 100svh;
      background-color: var(--color-parchment);
      z-index: 99999;
      display: flex;
      align-items: center;
      justify-content: center;
      opacity: 1;
      visibility: visible;
      transition: opacity 0.75s cubic-bezier(0.16, 1, 0.3, 1),
                  transform 0.75s cubic-bezier(0.16, 1, 0.3, 1),
                  visibility 0.75s ease;
    }}

    .site-preloader.loaded {{
      opacity: 0;
      transform: scale(1.04);
      visibility: hidden;
      pointer-events: none;
    }}

    .preloader-monogram-box {{
      width: 92px;
      height: 92px;
      display: flex;
      align-items: center;
      justify-content: center;
      animation: monogramEntrance 0.9s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}

    .monogram-img {{
      width: 100%;
      height: 100%;
      object-fit: contain;
      display: block;
    }}

    @keyframes monogramEntrance {{
      0% {{ opacity: 0; transform: scale(0.84); filter: blur(6px); }}
      100% {{ opacity: 1; transform: scale(1); filter: blur(0); }}
    }}

    /* =========================================
       SUBTLE EDITORIAL STICKY NAVIGATION (No Bubbles)
       ========================================= */
    .sticky-nav {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      z-index: 500;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      padding: 0.72rem 2rem;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid rgba(173, 151, 110, 0.18);
      transform: translateY(-100%);
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
      transition: transform 0.35s ease, opacity 0.35s ease, visibility 0.35s ease;
    }}

    .sticky-nav.visible {{
      transform: translateY(0);
      opacity: 1;
      visibility: visible;
      pointer-events: auto;
    }}

    .sticky-brand {{
      display: inline-flex;
      align-items: center;
      gap: 0.65rem;
      text-decoration: none;
      color: var(--color-ink);
      flex-shrink: 0;
    }}

    .sticky-brand-monogram {{
      width: 34px;
      height: 30px;
      display: inline-flex;
    }}

    .sticky-brand-text {{
      font-family: var(--font-inscription);
      font-size: 0.88rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-ink);
    }}

    .sticky-day-links {{
      display: inline-flex;
      align-items: center;
      gap: 1.5rem;
    }}

    .sticky-nav-link {{
      text-decoration: none;
      font-family: var(--font-inscription);
      font-size: 0.76rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-slate);
      padding-bottom: 0.18rem;
      border-bottom: 1px solid transparent;
      white-space: nowrap;
      transition: color 0.2s ease, border-color 0.2s ease;
    }}

    .sticky-nav-link:hover,
    .sticky-nav-link.is-active {{
      color: var(--color-ink);
      border-bottom-color: var(--color-gold);
    }}

    /* =========================================
       CLEAN CINEMATIC FULLSCREEN VIDEO HERO
       ========================================= */
    .hero {{
      position: relative;
      width: 100%;
      height: 100vh;
      height: 100svh;
      min-height: 600px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      color: #FFFFFF;
      overflow: hidden;
      background-color: #24211D;
    }}

    .hero-bg-video {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      z-index: 1;
      animation: heroBgZoom 3.2s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}

    @keyframes heroBgZoom {{
      0% {{ transform: scale(1.08); filter: brightness(0.84); }}
      100% {{ transform: scale(1); filter: brightness(1); }}
    }}

    .hero-overlay {{
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at center, rgba(16, 15, 13, 0.24) 0%, rgba(16, 15, 13, 0.62) 100%);
      z-index: 2;
    }}

    .hero-top-label {{
      position: absolute;
      top: 2.2rem;
      left: 0;
      right: 0;
      z-index: 10;
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.34em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.88);
    }}

    .hero-content {{
      position: relative;
      z-index: 10;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 0 1.5rem;
      max-width: 920px;
    }}

    .h1-mega {{
      font-size: clamp(3.2rem, 9.2vw, 7.2rem);
      line-height: 1.35;
      padding: 0.28em 1rem 0.22em;
      margin: 0 0 0.75rem;
      color: #FFFFFF;
      text-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
      opacity: 0;
      animation: luxuryFadeUp 1.6s cubic-bezier(0.16, 1, 0.3, 1) 0.25s forwards;
    }}

    .hero-dates-line {{
      font-family: var(--font-inscription);
      font-size: 0.92rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.94);
      text-shadow: 0 2px 12px rgba(0, 0, 0, 0.5);
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 0.6s forwards;
    }}

    .scroll-down {{
      position: absolute;
      bottom: 2.1rem;
      left: 0;
      right: 0;
      margin: 0 auto;
      width: max-content;
      z-index: 10;
      color: rgba(255, 255, 255, 0.86);
      font-family: var(--font-inscription);
      font-size: 0.72rem;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      text-decoration: none;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.45rem;
      font-weight: 400;
      transition: color 0.3s ease;
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 0.95s forwards;
    }}

    .scroll-down:hover {{
      color: #FFFFFF;
    }}

    .scroll-down svg {{
      animation: subtlePulseArrow 2.2s ease-in-out 2.2s infinite;
    }}

    @keyframes luxuryFadeUp {{
      0% {{ opacity: 0; transform: translateY(24px); filter: blur(4px); }}
      100% {{ opacity: 1; transform: translateY(0); filter: blur(0); }}
    }}

    @keyframes subtlePulseArrow {{
      0%, 100% {{ transform: translateY(0); }}
      50% {{ transform: translateY(4px); }}
    }}

    /* =========================================
       PURE PRINTED STATIONERY CARDS (Zero Outlines)
       ========================================= */
    .page-body {{
      position: relative;
      z-index: 20;
    }}

    .stationery-band {{
      padding: 3.4rem 1.5rem;
      position: relative;
      scroll-margin-top: 3.6rem;
    }}

    .band-parchment {{
      background-color: var(--color-parchment);
    }}

    .band-powder-mist {{
      background-color: var(--color-ivory);
    }}

    .stationery-card {{
      position: relative;
      max-width: 780px;
      width: 100%;
      margin: 0 auto;
      text-align: center;
      background-color: var(--color-cotton);
      box-shadow: 0 20px 55px rgba(34, 32, 28, 0.055), 0 2px 10px rgba(34, 32, 28, 0.02);
      overflow: hidden;
    }}

    /* Original PDF Botanical Arches */
    .card-botanical-top {{
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 660px;
      margin: 0 auto;
      padding: 1.5rem 1.4rem 0;
      pointer-events: none;
    }}

    .card-botanical-bottom {{
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 660px;
      margin: 0 auto;
      padding: 0 1.4rem 1.5rem;
      pointer-events: none;
    }}

    .botanical-arch-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .card-inner {{
      position: relative;
      z-index: 4;
      padding: 0.35rem 3.2rem 2rem;
      max-width: 660px;
      margin: 0 auto;
    }}

    .card-cross-wrap {{
      width: 24px;
      margin: -8.6rem auto 1.05rem;
    }}

    .vatican-cross-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .card-crest-wrap {{
      width: 184px;
      max-width: 50%;
      margin: 0 auto 1.25rem;
    }}

    .crest-in-arch {{
      margin-top: -5.9rem;
    }}

    .ed-crest-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .ed-monogram-mobile {{
      display: none;
    }}

    /* =========================================
       UNBOXED DAY 1 / DAY 2 / DAY 3 TYPOGRAPHY
       ========================================= */
    .day-header {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.55rem;
      flex-wrap: wrap;
      margin-bottom: 1.4rem;
    }}

    .day-num {{
      font-family: var(--font-inscription);
      font-size: 0.9rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 600;
    }}

    .day-sep {{
      color: var(--color-gold);
      font-size: 0.95rem;
    }}

    .day-date {{
      font-family: var(--font-inscription);
      font-size: 0.86rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 400;
    }}

    /* =========================================
       FORMAL LETTERHEAD
       ========================================= */
    .blessing-line {{
      font-family: var(--font-inscription);
      font-size: 0.82rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      margin-bottom: 1.45rem;
    }}

    .parents-block {{
      font-family: var(--font-inscription);
      font-size: 0.96rem;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      line-height: 1.85;
      margin-bottom: 1.35rem;
    }}

    .parents-conjunction {{
      display: block;
      font-family: var(--font-serif);
      font-style: italic;
      text-transform: none;
      letter-spacing: 0.04em;
      font-size: 1.02rem;
      color: var(--color-slate);
      margin: 0.15rem 0;
    }}

    .honour-line {{
      font-family: var(--font-serif);
      font-size: 1.18rem;
      color: var(--color-slate);
      line-height: 1.7;
      margin-bottom: 0;
    }}

    .couple-names-block {{
      margin: 2.35rem 0 2.55rem;
    }}

    .script-couple-name {{
      font-size: clamp(1.12rem, 5.1vw, 2.35rem);
      line-height: 1.65;
      color: var(--color-gold);
      padding: 0.35em 0.35rem 0.25em;
      white-space: nowrap;
      display: block;
    }}

    .couple-and {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.12rem;
      letter-spacing: 0.05em;
      color: var(--color-slate);
      display: block;
      margin: 1.05rem 0 1.15rem;
    }}

    .blessing-closing {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.15rem;
      line-height: 1.75;
      color: var(--color-slate);
      max-width: 480px;
      margin: 0 auto;
    }}

    .card-gold-hairline {{
      width: 56px;
      height: 1px;
      background: var(--color-gold);
      opacity: 0.45;
      margin: 2rem auto;
    }}

    .intro-rsvp-note {{
      max-width: 520px;
      margin: 0 auto;
    }}

    .intro-note-text {{
      font-family: var(--font-serif);
      font-size: 1.14rem;
      color: var(--color-charcoal);
      line-height: 1.6;
      margin-bottom: 1.1rem;
    }}

    .intro-note-text strong {{
      color: var(--color-ink);
      font-weight: 600;
    }}

    .intro-day-links {{
      display: flex;
      align-items: center;
      justify-content: center;
      flex-wrap: wrap;
      gap: 0.55rem 0.85rem;
    }}

    .intro-day-link {{
      text-decoration: none;
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      padding-bottom: 0.16rem;
      border-bottom: 1px solid transparent;
      transition: color 0.2s ease, border-color 0.2s ease;
    }}

    .intro-day-link:hover {{
      color: var(--color-ink);
      border-bottom-color: var(--color-gold);
    }}

    .intro-day-num {{
      font-weight: 600;
      color: var(--color-ink);
    }}

    .intro-day-date {{
      color: var(--color-slate);
    }}

    .intro-link-sep {{
      color: rgba(173, 151, 110, 0.55);
      font-size: 0.78rem;
    }}

    /* =========================================
       UNBOXED EDITORIAL EVENT DETAILS
       ========================================= */
    .card-script-title {{
      font-size: clamp(1.38rem, 6.1vw, 2.68rem);
      line-height: 1.56;
      color: var(--color-gold);
      padding: 0.34em 0.35rem 0.24em;
      white-space: nowrap;
      margin: 0.15rem auto 1.25rem;
    }}

    .card-script-title-spacious {{
      margin: 0.15rem auto 1.9rem;
    }}

    .card-readable-lead {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.24rem;
      color: var(--color-slate);
      line-height: 1.62;
      max-width: 480px;
      margin: 0 auto 1.85rem;
    }}

    .event-details-flow {{
      max-width: 500px;
      margin: 0 auto;
    }}

    .event-time {{
      font-family: var(--font-inscription);
      font-size: 1.02rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 500;
      margin-bottom: 0.55rem;
    }}

    .event-venue {{
      font-family: var(--font-serif);
      font-size: 1.55rem;
      font-weight: 500;
      color: var(--color-ink);
      line-height: 1.3;
      margin-bottom: 0.3rem;
    }}

    .event-address {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      color: var(--color-slate);
      line-height: 1.6;
    }}

    .venue-map-link {{
      margin-top: 0.5rem;
    }}

    .editorial-note {{
      margin-top: 1.55rem;
    }}

    .editorial-kicker {{
      font-family: var(--font-inscription);
      font-size: 0.72rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 500;
      margin-bottom: 0.38rem;
    }}

    .editorial-text {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      color: var(--color-charcoal);
      line-height: 1.65;
      max-width: 460px;
      margin: 0 auto;
    }}

    .editorial-text strong {{
      color: var(--color-ink);
      font-weight: 600;
    }}

    .gold-star {{
      color: var(--color-gold-deep);
    }}

    /* =========================================
       UNIFIED SATURDAY CARD (CEREMONY + VILLA BAND)
       ========================================= */
    .wedding-part {{
      margin-top: 0.2rem;
    }}

    .part-time-kicker {{
      font-family: var(--font-inscription);
      font-size: 0.72rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-slate);
      font-weight: 500;
      margin-bottom: 0.4rem;
    }}

    .part-heading {{
      font-family: var(--font-serif);
      font-size: clamp(1.45rem, 2.7vw, 1.72rem);
      font-weight: 500;
      letter-spacing: 0.03em;
      color: var(--color-gold);
      line-height: 1.3;
      margin-bottom: 0.4rem;
    }}

    .part-subline {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.15rem;
      color: var(--color-slate);
      margin-bottom: 1.5rem;
      line-height: 1.55;
    }}

    /* Borderless Vatican Map (Printed directly onto paper) */
    .vatican-map-wrap {{
      width: 100%;
      max-width: 560px;
      margin: 2rem auto 1.1rem;
    }}

    .vatican-map-img {{
      width: 100%;
      height: auto;
      display: block;
      mix-blend-mode: multiply;
    }}

    /* Villa Aurelia Celebration Section (Pure White Cotton inside Day 2) */
    .villa-band {{
      background-color: var(--color-cotton);
      width: 100%;
      padding: 0 2.2rem;
      margin: 0.25rem 0 0;
    }}

    .villa-band-inner {{
      max-width: 560px;
      margin: 0 auto;
    }}

    .villa-monogram-wrap {{
      width: 54px;
      margin: 0 auto 1.2rem;
    }}

    .ed-monogram-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .saturday-rsvp-inner {{
      padding-top: 0.35rem;
      padding-bottom: 1.5rem;
      scroll-margin-top: 5rem;
    }}

    .rsvp-helper-note {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.12rem;
      color: var(--color-slate);
      max-width: 470px;
      margin: 0 auto 1.35rem;
      line-height: 1.6;
    }}

    /* =========================================
       COUTURE UNDERLINED EDITORIAL LINKS (Zero Bubbles)
       ========================================= */
    .card-actions {{
      margin-top: 2.2rem;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.95rem;
    }}

    .card-actions-tight {{
      margin-top: 0;
    }}

    .editorial-rsvp-link {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.65rem;
      text-decoration: none;
      font-family: var(--font-inscription);
      font-size: 0.98rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      font-weight: 600;
      color: #786037;
      background-color: rgba(173, 151, 110, 0.12);
      padding: 0.85rem 2.25rem;
      border-top: 1px solid rgba(138, 114, 72, 0.52);
      border-bottom: 1.5px solid #8A7248;
      transition: background-color 0.25s ease, color 0.25s ease, border-color 0.25s ease;
    }}

    .editorial-rsvp-link:hover {{
      color: #654E2A;
      background-color: rgba(173, 151, 110, 0.21);
      border-top-color: #786037;
      border-bottom-color: #654E2A;
    }}

    .editorial-rsvp-link .link-arrow {{
      font-size: 1.05em;
      transition: transform 0.25s ease;
    }}

    .editorial-rsvp-link:hover .link-arrow {{
      transform: translateX(5px);
    }}

    .secondary-links {{
      display: flex;
      align-items: center;
      justify-content: center;
      flex-wrap: wrap;
      gap: 0.45rem 0.75rem;
      margin-top: 1.25rem;
    }}

    .card-actions .secondary-links {{
      margin-top: 0;
    }}

    .secondary-links-inline {{
      margin-top: 0.75rem;
    }}

    .editorial-text-link {{
      display: inline-block;
      text-decoration: none;
      font-family: var(--font-serif);
      font-size: 1.04rem;
      letter-spacing: 0.03em;
      color: var(--color-slate);
      padding-bottom: 0.1rem;
      border-bottom: 1px solid rgba(173, 151, 110, 0.45);
      transition: color 0.2s ease, border-color 0.2s ease;
    }}

    .editorial-text-link:hover {{
      color: var(--color-ink);
      border-bottom-color: var(--color-ink);
    }}

    .link-dot {{
      color: var(--color-gold);
    }}

    /* Architectural Copperplate Venue Sketches (St Peter's, Villa Aurelia, Spanish Steps) */
    .venue-sketch-vignette,
    .spanish-steps-vignette {{
      width: 100%;
      max-width: 420px;
      margin: 2.2rem auto 0.25rem;
    }}

    .venue-sketch-img,
    .spanish-steps-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
      transform-origin: center center;
      will-change: transform, opacity;
    }}

    /* =========================================
       SERENE CLOSING FOOTER (No Counters, No Bubbles)
       ========================================= */
    .site-footer {{
      padding: 3.4rem 1.5rem 3.8rem;
      text-align: center;
    }}

    .footer-parchment {{
      background: var(--color-parchment);
    }}

    .footer-mist {{
      background: var(--color-ivory);
    }}

    .footer-rsvp-note {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      color: var(--color-charcoal);
      line-height: 1.75;
      max-width: 460px;
      margin: 0 auto 2.1rem;
    }}

    .rsvp-email-link {{
      color: var(--color-ink);
      font-weight: 600;
      text-decoration: none;
      border-bottom: 1px solid var(--color-gold);
      padding-bottom: 0.08rem;
    }}

    .rsvp-email-link:hover {{
      border-bottom-color: var(--color-ink);
    }}

    .footer-monogram {{
      width: 58px;
      height: 50px;
      margin: 0 auto 0.9rem;
    }}

    .footer-names {{
      font-family: var(--font-inscription);
      font-size: 0.88rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-charcoal);
    }}

    /* =========================================
       SCROLL REVEALS
       ========================================= */
    .reveal-item {{
      opacity: 0;
      transform: translateY(20px);
      transition: opacity 0.85s cubic-bezier(0.16, 1, 0.3, 1),
                  transform 0.85s cubic-bezier(0.16, 1, 0.3, 1);
      transition-delay: var(--delay, 0s);
    }}

    .reveal-item.is-visible {{
      opacity: 1;
      transform: translateY(0);
    }}

    /* =========================================
       RESPONSIVE MOBILE POLISH
       ========================================= */
    @media (max-width: 768px) {{
      .sticky-nav {{
        padding: 0.65rem 1.15rem;
      }}
      .sticky-brand-text {{
        font-size: 0.78rem;
      }}
      .sticky-day-links {{
        gap: 1.05rem;
      }}
      .sticky-nav-link {{
        font-size: 0.7rem;
      }}
      .stationery-band {{
        padding: 1.75rem 0.75rem;
      }}
      .card-botanical-top,
      .card-botanical-bottom {{
        display: none;
      }}
      .card-inner {{
        padding: 2.6rem 1.2rem 2.6rem;
      }}
      .saturday-ceremony-inner {{
        padding-bottom: 1.4rem;
      }}
      .card-cross-wrap {{
        width: 22px;
        margin: 0 auto 1.3rem;
      }}
      .card-crest-wrap {{
        width: auto;
        max-width: none;
        margin: 0 auto 1.3rem;
      }}
      .crest-in-arch {{
        margin-top: 0;
      }}
      .ed-crest-desktop {{
        display: none;
      }}
      .ed-monogram-mobile {{
        display: block;
        width: 56px;
        height: auto;
        margin: 0 auto;
      }}
      .blessing-line {{
        font-size: 0.76rem;
        letter-spacing: 0.18em;
        margin-bottom: 1.5rem;
      }}
      .parents-block {{
        font-size: 0.84rem;
        letter-spacing: 0.12em;
        line-height: 1.9;
        margin-bottom: 1.45rem;
      }}
      .honour-line {{
        font-size: 1.12rem;
        line-height: 1.75;
      }}
      .couple-names-block {{
        margin: 2.05rem 0 2.2rem;
      }}
      .script-couple-name {{
        font-size: clamp(1.12rem, 5.1vw, 2.05rem);
        line-height: 1.65;
        padding: 0.34em 0.15rem 0.24em;
      }}
      .couple-and {{
        font-size: 1.08rem;
        margin: 0.9rem 0 1rem;
      }}
      .day-header {{
        margin-bottom: 1.25rem;
      }}
      .card-script-title {{
        line-height: 1.62;
        padding: 0.34em 0.15rem 0.26em;
        margin: 0.15rem auto 1.3rem;
      }}
      .card-script-title-spacious {{
        margin: 0.15rem auto 1.85rem;
      }}
      .villa-band {{
        padding: 0 1.2rem;
      }}
      .saturday-rsvp-inner {{
        padding: 0.35rem 1.2rem 2.6rem;
      }}
      .editorial-rsvp-link {{
        font-size: 0.9rem;
        letter-spacing: 0.16em;
        padding: 0.82rem 1.85rem;
      }}
      .venue-sketch-vignette,
      .spanish-steps-vignette {{
        max-width: 310px;
        margin-top: 1.85rem;
      }}
    }}

    @media (max-width: 560px) {{
      .intro-link-sep,
      .link-dot {{
        display: none;
      }}
      .intro-day-links {{
        gap: 0.65rem 1.35rem;
      }}
      .secondary-links-inline {{
        flex-direction: column;
        gap: 0.65rem;
      }}
    }}

    @media (max-width: 480px) {{
      .sticky-brand-text {{
        display: none;
      }}
      .h1-mega {{
        font-size: clamp(2.7rem, 11vw, 3.5rem);
      }}
    }}
  </style>
</head>
<body>

  <!-- Luxury Original ED Monogram Preloader -->
  <div id="sitePreloader" class="site-preloader" aria-hidden="true">
    <div class="preloader-monogram-box">
      {ed_gold_preloader}
    </div>
  </div>

  <!-- Subtle Editorial Top Day Navigation -->
  <nav id="stickyNav" class="sticky-nav" aria-label="Wedding days navigation">
    <a href="#top" class="sticky-brand">
      <span class="sticky-brand-monogram">{ed_gold_nav}</span>
      <span class="sticky-brand-text">Elia &amp; Daniel</span>
    </a>
    <div class="sticky-day-links">
{sticky_links_html}
    </div>
  </nav>

  <!-- Clean Fullscreen Cinematic Hero -->
  <header class="hero" id="top">
    <video autoplay loop muted playsinline preload="auto" class="hero-bg-video">
      <source src="/Elia%20wedding.mp4" type="video/mp4">
      <source src="{rel}Elia%20wedding.mp4" type="video/mp4">
    </video>
    <div class="hero-overlay"></div>

    <div class="hero-top-label">Rome, Italy</div>

    <div class="hero-content">
      <h1 class="h1-mega">Elia &amp; Daniel</h1>
      <div class="hero-dates-line">{tier['hero_dates']}</div>
    </div>

    <a href="#invitation" class="scroll-down">
      <span>Scroll to Invitation</span>
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 13l5 5 5-5M7 6l5 5 5-5"/></svg>
    </a>
  </header>

  <!-- Main Stationery Suite Content -->
  <main class="page-body">

    <!-- FORMAL INVITATION LETTERHEAD -->
    <section class="stationery-band band-parchment" id="invitation">
      <article class="stationery-card reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {letterhead_top}
        </div>

        <div class="card-inner">
          <div class="card-cross-wrap" aria-hidden="true">
            {letterhead_cross}
          </div>

          <p class="blessing-line">With the blessing of God</p>

          <div class="parents-block">
            Fausto and Maria Innamorati
            <span class="parents-conjunction">together with</span>
            Stefan and Rosita Meister
          </div>

          <p class="honour-line">
            request the honour of your presence<br>
            at the marriage of their children
          </p>

          <div class="couple-names-block">
            <span class="script-couple-name">Elia Mercedes Innamorati</span>
            <span class="couple-and">and</span>
            <span class="script-couple-name">Daniel Alexander Meister</span>
          </div>

          <p class="blessing-closing">
            Your presence and prayers will be a cherished blessing as they begin their married life together.
          </p>

          <div class="card-gold-hairline" aria-hidden="true"></div>

{intro_day_bar_html}
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {letterhead_bot}
        </div>
      </article>
    </section>

{events_sections}  </main>

  <!-- Serene Closing Footer -->
  <footer class="site-footer {footer_band_class}">
    <p class="footer-rsvp-note">
      Kindly reply by <strong>31 January 2027</strong>.<br>
      Questions or prefer to reply by email? Write to
      <a href="mailto:wedding@innamorati.ch?subject=Rome%20Wedding%20RSVP" class="rsvp-email-link">wedding@innamorati.ch</a>
    </p>
    <div class="footer-monogram">{ed_gold_footer}</div>
    <div class="footer-names">Elia Mercedes Innamorati &amp; Daniel Alexander Meister</div>
  </footer>

  <script>
    function initStickyNav() {{
      const nav = document.getElementById('stickyNav');
      const hero = document.querySelector('.hero');
      if (!nav || !hero) return;

      const navLinks = Array.from(document.querySelectorAll('[data-nav-section]'));
      const sections = navLinks
        .map(link => ({{
          link,
          el: document.getElementById(link.getAttribute('data-nav-section'))
        }}))
        .filter(item => item.el);

      const onScroll = () => {{
        const threshold = hero.offsetHeight * 0.72;
        nav.classList.toggle('visible', window.scrollY > threshold);

        if (sections.length) {{
          const triggerY = window.innerHeight * 0.35;
          let activeId = null;
          sections.forEach(item => {{
            if (item.el.getBoundingClientRect().top <= triggerY) {{
              activeId = item.el.id;
            }}
          }});
          sections.forEach(item => {{
            item.link.classList.toggle('is-active', item.el.id === activeId);
          }});
        }}
      }};

      window.addEventListener('scroll', onScroll, {{ passive: true }});
      onScroll();
    }}

    function initScrollReveals() {{
      const reveals = document.querySelectorAll('.reveal-item');
      if (!('IntersectionObserver' in window)) {{
        reveals.forEach(el => el.classList.add('is-visible'));
        return;
      }}
      const observer = new IntersectionObserver((entries) => {{
        entries.forEach(entry => {{
          if (entry.isIntersecting) {{
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }}
        }});
      }}, {{ threshold: 0.05, rootMargin: '0px 0px -20px 0px' }});
      reveals.forEach(el => observer.observe(el));
    }}

    function initDrawingScrollAnimation() {{
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
        return;
      }}

      const items = [];
      document.querySelectorAll('.venue-sketch-img, .spanish-steps-img').forEach(el => {{
        items.push({{ el, host: el.parentElement, y: 0, s: 1, o: 1 }});
      }});
      if (!items.length) return;

      let rafId = null;

      function computeTarget(item) {{
        const rect = item.host.getBoundingClientRect();
        const vh = window.innerHeight || 800;
        const center = rect.top + rect.height * 0.5;
        const raw = (vh * 0.52 - center) / (vh * 0.72);
        const p = Math.max(-1.2, Math.min(1.2, raw));
        const focus = Math.max(0, 1 - Math.abs(p) * 0.72);
        const amp = window.innerWidth < 768 ? 0.65 : 1;

        const targetY = -p * 18 * amp;
        const targetS = 0.94 + focus * 0.08;
        const targetO = Math.min(1, 0.25 + focus * 0.88);
        return {{ y: targetY, s: targetS, o: targetO }};
      }}

      function applyImmediate() {{
        items.forEach(item => {{
          const t = computeTarget(item);
          item.y = t.y;
          item.s = t.s;
          item.o = t.o;
          item.el.style.transform =
            'translate3d(0, ' + item.y.toFixed(2) + 'px, 0) scale(' + item.s.toFixed(4) + ')';
          item.el.style.opacity = item.o.toFixed(3);
        }});
      }}

      function tick() {{
        let moving = false;
        const ease = 0.12;
        items.forEach(item => {{
          const t = computeTarget(item);
          const dy = t.y - item.y;
          const ds = t.s - item.s;
          const do_ = t.o - item.o;

          if (Math.abs(dy) > 0.04 || Math.abs(ds) > 0.0004 || Math.abs(do_) > 0.002) {{
            moving = true;
            item.y += dy * ease;
            item.s += ds * ease;
            item.o += do_ * ease;
          }} else {{
            item.y = t.y;
            item.s = t.s;
            item.o = t.o;
          }}

          item.el.style.transform =
            'translate3d(0, ' + item.y.toFixed(2) + 'px, 0) scale(' + item.s.toFixed(4) + ')';
          item.el.style.opacity = item.o.toFixed(3);
        }});

        rafId = moving ? requestAnimationFrame(tick) : null;
      }}

      function schedule() {{
        if (!rafId) {{
          rafId = requestAnimationFrame(tick);
        }}
      }}

      applyImmediate();
      window.addEventListener('scroll', schedule, {{ passive: true }});
      window.addEventListener('resize', schedule, {{ passive: true }});
    }}

    function dismissPreloader() {{
      const preloader = document.getElementById('sitePreloader');
      if (preloader && !preloader.classList.contains('loaded')) {{
        preloader.classList.add('loaded');
        setTimeout(initScrollReveals, 80);
      }}
    }}

    if (document.readyState === 'loading') {{
      document.addEventListener('DOMContentLoaded', () => {{
        initStickyNav();
        initScrollReveals();
        initDrawingScrollAnimation();
      }});
    }} else {{
      initStickyNav();
      initScrollReveals();
      initDrawingScrollAnimation();
    }}

    window.addEventListener('load', () => setTimeout(dismissPreloader, 900));
    setTimeout(dismissPreloader, 2200);
  </script>
</body>
</html>
"""


def main() -> None:
    for tier in TIERS:
        slug = tier['slug']
        root_html = render_page(tier, is_subfolder=False)
        sub_html = render_page(tier, is_subfolder=True)

        root_path = os.path.join(BASE_DIR, f'{slug}.html')
        with open(root_path, 'w', encoding='utf-8') as f:
            f.write(root_html)

        sub_dir = os.path.join(BASE_DIR, slug)
        os.makedirs(sub_dir, exist_ok=True)
        sub_path = os.path.join(sub_dir, 'index.html')
        with open(sub_path, 'w', encoding='utf-8') as f:
            f.write(sub_html)

        print(f'Generated {slug}.html and {slug}/index.html')


if __name__ == '__main__':
    main()
