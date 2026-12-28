#!/usr/bin/env python3
"""
generate_rome_pages.py
Generates the 3 shareable Rome wedding invitation tier pages designed directly
from the original physical invitation stationery suite (April 16–18, 2027).

Structure:
- Clean cinematic hero (no top RSVP button)
- Formal invitation letterhead with compact Day 1 / Day 2 / Day 3 jump pills
- Strictly ONE stationery card per day (with Nuptial Mass & Villa Aurelia
  Celebration unified into a single Saturday card & single RSVP form)
- Soft rounded pill actions (no gold boxy buttons) and zero repetition
- Compact closing footer with live form progress & email contact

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


def img_tag(path_from_root: str, rel: str, alt: str, css_class: str = '', version: str = '3') -> str:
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
            'short_date': 'Fri 16 Apr',
            'full_date': 'Friday, 16 April 2027',
        })
        idx += 1

    is_multi = has_friday or has_sunday
    days.append({
        'key': 'saturday',
        'anchor': 'saturday',
        'day_label': f'Day {idx}' if is_multi else 'The Wedding Day',
        'short_date': 'Sat 17 Apr',
        'full_date': 'Saturday, 17 April 2027',
    })
    idx += 1

    if has_sunday:
        days.append({
            'key': 'sunday',
            'anchor': 'sunday',
            'day_label': f'Day {idx}',
            'short_date': 'Sun 18 Apr',
            'full_date': 'Sunday, 18 April 2027',
        })
    return days


def render_sticky_nav_links(days: list[dict]) -> str:
    if len(days) == 1:
        return (
            '      <a href="#saturday" class="sticky-nav-pill">Wedding Day</a>\n'
            '      <a href="#saturday-rsvp" class="sticky-nav-pill sticky-nav-pill-accent">RSVP</a>'
        )
    links = []
    for d in days:
        links.append(
            f'      <a href="#{d["anchor"]}" class="sticky-nav-pill" data-nav-section="{d["anchor"]}">'
            f'{d["day_label"]}</a>'
        )
    return '\n'.join(links)


def render_intro_day_bar(days: list[dict]) -> str:
    if len(days) == 1:
        return """          <div class="intro-rsvp-note">
            <p class="intro-note-text">
              Kindly reply by <strong>31 January 2027</strong> using the RSVP button below.
            </p>
          </div>"""

    pills = []
    for d in days:
        pills.append(
            f'              <a href="#{d["anchor"]}" class="day-jump-pill" data-jump-key="{d["key"]}">'
            f'<span class="jump-day-num">{d["day_label"]}</span>'
            f'<span class="jump-sep" aria-hidden="true">&middot;</span>'
            f'<span class="jump-day-date">{d["short_date"]}</span>'
            f'<span class="jump-check" data-badge-key="{d["key"]}" aria-hidden="true">&#10003;</span>'
            f'</a>'
        )
    pills_html = '\n'.join(pills)
    return f"""          <div class="intro-rsvp-note">
            <p class="intro-note-text">
              Please RSVP for each day below by <strong>31 January 2027</strong> &mdash; one short form per day.
            </p>
            <div class="day-jump-row">
{pills_html}
            </div>
          </div>"""


def render_friday_card(rel: str, day_info: dict, band_class: str) -> str:
    top_arch = img_tag('assets/images/invitation/botanical_friday_top.png', rel, '', 'botanical-arch-img')
    crest = img_tag('assets/images/invitation/ed_crest_gold_blue.png', rel, 'E &amp; D Monogram Crest', 'ed-crest-img')
    bot_arch = img_tag('assets/images/invitation/botanical_friday_bottom.png', rel, '', 'botanical-arch-img')

    return f"""    <!-- DAY 1 · FRIDAY, 16 APRIL 2027: COCKTAIL RECEPTION -->
    <section class="stationery-band {band_class}" id="friday">
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {top_arch}
        </div>

        <div class="card-inner">
          <div class="card-crest-wrap crest-in-arch">
            {crest}
          </div>

          <div class="day-header">
            <span class="day-badge">{day_info['day_label']}</span>
            <span class="day-date-label">{day_info['full_date']}</span>
          </div>

          <h2 class="card-script-title">Cocktail Reception</h2>
          <p class="card-readable-lead">
            An evening in Rome on the eve of our wedding.
          </p>

          <div class="details-list">
            <div class="detail-row">
              <div class="detail-label">Time</div>
              <div class="detail-value"><strong>6:00 PM</strong></div>
            </div>
            <div class="detail-row">
              <div class="detail-label">Venue</div>
              <div class="detail-value">
                <strong class="venue-highlight">Terrazza Ciampini</strong><br>
                Piazza della Trinit&agrave; dei Monti, 2, Roma
              </div>
            </div>
            <div class="detail-row">
              <div class="detail-label">Dress Code</div>
              <div class="detail-value"><strong>Elegant Cocktail Attire</strong></div>
            </div>
          </div>

          <div class="card-rsvp-footer">
            <div class="pill-actions">
              <a href="{FORMS['friday']}" target="_blank" rel="noopener" class="pill-btn pill-primary rsvp-track" data-rsvp-key="friday">
                <span>RSVP for {day_info['day_label']}</span>
                <span aria-hidden="true">&rarr;</span>
              </a>
              <a href="https://maps.google.com/?q=Terrazza+Ciampini+Piazza+della+Trinita+dei+Monti+2+Roma" target="_blank" rel="noopener" class="pill-btn pill-outline">
                <span>Google Maps</span>
              </a>
            </div>
            <div class="opened-pill-row">
              <span class="rsvp-opened-badge" data-badge-key="friday" aria-live="polite">&#10003; Form opened</span>
            </div>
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
    vat_map = img_tag(
        'assets/images/vatican_arrival_map.jpg',
        rel,
        "Arrival Map for Ingresso del Petriano at St Peter's Basilica, Vatican City",
        'vatican-map-img',
        version='3'
    )
    ed_gold = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'ed-monogram-img')

    rsvp_cta_label = (
        f"RSVP for {day_info['day_label']}"
        if is_multi
        else "RSVP for Saturday"
    )

    return f"""    <!-- {day_info['day_label'].upper()} · SATURDAY, 17 APRIL 2027: UNIFIED CEREMONY & CELEBRATION CARD -->
    <section class="stationery-band {band_class}" id="saturday">
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {vat_top}
        </div>

        <div class="card-inner">
          <div class="card-cross-wrap" aria-hidden="true">
            {cross_img}
          </div>

          <div class="day-header">
            <span class="day-badge">{day_info['day_label']}</span>
            <span class="day-date-label">{day_info['full_date']}</span>
          </div>

          <h2 class="card-script-title card-script-title-spacious">The Wedding Day</h2>

          <!-- PART 1: THE NUPTIAL MASS -->
          <div class="wedding-part">
            <div class="part-time-pill">3:30 PM &middot; The Ceremony</div>
            <h3 class="part-heading">The Nuptial Mass</h3>
            <p class="part-subline">
              Celebrated by <strong>His Eminence Cardinal Fernando V&eacute;rgez Alzaga</strong>
            </p>

            <div class="details-list">
              <div class="detail-row">
                <div class="detail-label">Venue</div>
                <div class="detail-value">
                  <strong class="venue-highlight">Cappella del Coro (Choir Chapel)</strong><br>
                  St Peter's Basilica, Vatican City
                </div>
              </div>
              <div class="detail-row">
                <div class="detail-label">Arrival</div>
                <div class="detail-value">
                  <strong>Please arrive by 3:00 PM</strong> at <strong>Ingresso del Petriano <span class="gold-star">&starf;</span></strong>
                  (Piazza del Sant'Uffizio, 00193 Rome). Late entry is not possible for Vatican security reasons; our hosts will greet and guide you to the Chapel.
                </div>
              </div>
              <div class="detail-row">
                <div class="detail-label">Dress Code</div>
                <div class="detail-value">
                  <strong>Formal Attire</strong><br>
                  Ladies: Elegant formal dresses with shoulders and knees covered (Vatican dress code).<br>
                  Gentlemen: Dark suits.
                </div>
              </div>
            </div>

            <div class="vatican-map-frame">
              {vat_map}
            </div>

            <div class="pill-actions pill-actions-compact">
              <a href="https://www.google.com/maps/search/?api=1&amp;query=41.9011,12.4561" target="_blank" rel="noopener" class="pill-btn pill-outline pill-sm">
                <span>Entrance Pin on Maps</span>
              </a>
              <a href="{web_guide}" onclick="this.href=location.protocol==='file:'?'{local_guide}':'{web_guide}'" class="pill-btn pill-outline pill-sm">
                <span>Full Vatican Arrival Guide</span>
              </a>
            </div>
          </div>

          <!-- TIMELINE BRIDGE -->
          <div class="part-bridge" aria-hidden="true">
            <span class="part-bridge-line"></span>
            <span class="part-bridge-label">Followed by</span>
            <span class="part-bridge-line"></span>
          </div>

          <!-- PART 2: THE WEDDING CELEBRATION (Villa Aurelia Powder-Blue Cardstock Inset) -->
          <div class="villa-inset-panel">
            <div class="villa-monogram-wrap">
              {ed_gold}
            </div>

            <div class="part-time-pill part-time-pill-on-blue">5:30 PM &middot; Dinner &amp; Dancing</div>
            <h3 class="part-heading">The Wedding Celebration</h3>
            <p class="part-subline">
              An evening of celebration, dinner and dancing.
            </p>

            <div class="details-list details-list-blue">
              <div class="detail-row">
                <div class="detail-label">Venue</div>
                <div class="detail-value">
                  <strong class="venue-highlight">Villa Aurelia</strong><br>
                  Largo di Porta San Pancrazio, 1, Roma
                </div>
              </div>
              <div class="detail-row">
                <div class="detail-label">Transport</div>
                <div class="detail-value">
                  Private transportation will be provided directly from the Vatican following the ceremony.
                </div>
              </div>
            </div>

            <div class="pill-actions pill-actions-compact">
              <a href="https://maps.google.com/?q=Villa+Aurelia+Largo+di+Porta+San+Pancrazio+1+Roma" target="_blank" rel="noopener" class="pill-btn pill-outline-on-blue pill-sm">
                <span>Villa Aurelia on Maps</span>
              </a>
            </div>
          </div>

          <!-- SINGLE UNIFIED RSVP FOR SATURDAY -->
          <div class="card-rsvp-footer saturday-rsvp-box" id="saturday-rsvp">
            <p class="rsvp-helper-note">
              One short form covers both the Ceremony and Villa Aurelia Dinner (including your meal choice: Meat, Fish, or Vegetarian).
            </p>
            <div class="pill-actions">
              <a href="{FORMS['saturday']}" target="_blank" rel="noopener" class="pill-btn pill-primary rsvp-track" data-rsvp-key="saturday">
                <span>{rsvp_cta_label}</span>
                <span aria-hidden="true">&rarr;</span>
              </a>
            </div>
            <div class="opened-pill-row">
              <span class="rsvp-opened-badge" data-badge-key="saturday" aria-live="polite">&#10003; Form opened</span>
            </div>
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
    crest = img_tag('assets/images/invitation/ed_crest_gold_blue.png', rel, 'E &amp; D Monogram Crest', 'ed-crest-img')
    steps = img_tag(
        'assets/images/spanish_steps_illustration.png',
        rel,
        'Architectural illustration of the Spanish Steps and Trinit&agrave; dei Monti, Rome',
        'spanish-steps-img'
    )

    return f"""    <!-- {day_info['day_label'].upper()} · SUNDAY, 18 APRIL 2027: A ROMAN FAREWELL -->
    <section class="stationery-band {band_class}" id="sunday">
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {top_arch}
        </div>

        <div class="card-inner">
          <div class="card-crest-wrap crest-in-arch">
            {crest}
          </div>

          <div class="day-header">
            <span class="day-badge">{day_info['day_label']}</span>
            <span class="day-date-label">{day_info['full_date']}</span>
          </div>

          <h2 class="card-script-title">A Roman Farewell</h2>
          <p class="card-readable-lead">
            A farewell lunch as we bring our wedding celebrations to a close.
          </p>

          <div class="details-list">
            <div class="detail-row">
              <div class="detail-label">Time</div>
              <div class="detail-value"><strong>12:30 PM</strong></div>
            </div>
            <div class="detail-row">
              <div class="detail-label">Venue</div>
              <div class="detail-value">
                <strong class="venue-highlight">Hotel Hassler Roma</strong><br>
                Panoramic Terrace, Seventh Floor<br>
                Piazza della Trinit&agrave; dei Monti, 6, Roma
              </div>
            </div>
            <div class="detail-row">
              <div class="detail-label">Dress Code</div>
              <div class="detail-value">
                <strong>Elegant Daytime Attire</strong><br>
                Jackets requested for gentlemen.
              </div>
            </div>
          </div>

          <div class="card-rsvp-footer">
            <div class="pill-actions">
              <a href="{FORMS['sunday']}" target="_blank" rel="noopener" class="pill-btn pill-primary rsvp-track" data-rsvp-key="sunday">
                <span>RSVP for {day_info['day_label']}</span>
                <span aria-hidden="true">&rarr;</span>
              </a>
              <a href="https://maps.google.com/?q=Hotel+Hassler+Roma+Piazza+della+Trinita+dei+Monti+6" target="_blank" rel="noopener" class="pill-btn pill-outline">
                <span>Google Maps</span>
              </a>
            </div>
            <div class="opened-pill-row">
              <span class="rsvp-opened-badge" data-badge-key="sunday" aria-live="polite">&#10003; Form opened</span>
            </div>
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
    event_keys = [d['key'] for d in days]
    event_keys_js = '[' + ', '.join(f"'{k}'" for k in event_keys) + ']'

    ed_gold_preloader = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')
    ed_gold_nav = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')
    ed_gold_footer = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')

    letterhead_top = img_tag('assets/images/invitation/botanical_vatican_top.png', rel, '', 'botanical-arch-img')
    letterhead_bot = img_tag('assets/images/invitation/botanical_vatican_bottom.png', rel, '', 'botanical-arch-img')
    letterhead_cross = img_tag('assets/images/invitation/vatican_cross_gold.png', rel, '', 'vatican-cross-img')

    sticky_links_html = render_sticky_nav_links(days)
    intro_day_bar_html = render_intro_day_bar(days)

    # Alternate band backgrounds smoothly: Intro is parchment, Day 1 is powder-mist, etc.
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

    progress_html = ''
    if is_multi:
        progress_html = (
            f'      <div id="rsvpProgressBar" class="rsvp-progress-pill" '
            f'aria-live="polite">0 of {len(days)} RSVP forms opened</div>\n'
        )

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
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Great+Vibes&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">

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
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;

      /* Exact palette from the physical invitation PDF */
      --color-cotton: #FFFFFF;
      --color-parchment: #F6F4EF;
      --color-card-soft: #FAF9F6;
      --color-villa-blue: #E1E8E8;
      --color-powder-mist: #EDF2F2;
      --color-powder-pill: #E4ECEC;
      --color-powder-pill-hover: #D4E1E2;
      --color-powder-border: #B9CACB;
      --color-gold: #AD976E;
      --color-gold-deep: #856E44;
      --color-slate: #525B5E;
      --color-charcoal: #2F3436;
      --color-ink: #1E2224;
      --color-border-subtle: #E4DFD5;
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
      font-family: var(--font-sans);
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
       STICKY DAY NAVIGATION BAR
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
      padding: 0.62rem 1.8rem;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--color-border-subtle);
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
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-ink);
    }}

    .sticky-day-links {{
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
    }}

    .sticky-nav-pill {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border-radius: 999px;
      padding: 0.4rem 0.95rem;
      background: transparent;
      border: 1px solid var(--color-border-subtle);
      color: var(--color-slate);
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      font-weight: 500;
      white-space: nowrap;
      transition: background 0.2s ease, border-color 0.2s ease, color 0.2s ease;
    }}

    .sticky-nav-pill:hover,
    .sticky-nav-pill.is-active,
    .sticky-nav-pill-accent {{
      background: var(--color-powder-pill);
      border-color: var(--color-powder-border);
      color: var(--color-ink);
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
      line-height: 1.24;
      padding: 0.25em 1rem 0.15em;
      margin: 0 0 0.55rem;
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
      font-family: var(--font-sans);
      font-size: 0.7rem;
      letter-spacing: 0.22em;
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
       STATIONERY BANDS & CARDS
       ========================================= */
    .page-body {{
      position: relative;
      z-index: 20;
    }}

    .stationery-band {{
      padding: 3.2rem 1.5rem;
      position: relative;
      scroll-margin-top: 3.6rem;
    }}

    .band-parchment {{
      background-color: var(--color-parchment);
    }}

    .band-powder-mist {{
      background: linear-gradient(180deg, #ECF1F1 0%, #E7EEEE 50%, #ECF1F1 100%);
      border-top: 1px solid rgba(152, 173, 174, 0.26);
      border-bottom: 1px solid rgba(152, 173, 174, 0.26);
    }}

    .stationery-card {{
      position: relative;
      max-width: 780px;
      width: 100%;
      margin: 0 auto;
      text-align: center;
      border-radius: 4px;
      box-shadow: 0 18px 48px rgba(34, 32, 28, 0.06), 0 2px 8px rgba(34, 32, 28, 0.025);
      overflow: hidden;
    }}

    .card-cotton {{
      background-color: var(--color-cotton);
      border: 1px solid rgba(173, 151, 110, 0.22);
    }}

    .stationery-card::before {{
      content: '';
      position: absolute;
      inset: 11px;
      border: 1px solid rgba(173, 151, 110, 0.16);
      pointer-events: none;
      z-index: 2;
    }}

    /* Original PDF Botanical Arches */
    .card-botanical-top {{
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 660px;
      margin: 0 auto;
      padding: 1.35rem 1.4rem 0;
      pointer-events: none;
    }}

    .card-botanical-bottom {{
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 660px;
      margin: 0 auto;
      padding: 0 1.4rem 1.35rem;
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
      padding: 0.35rem 3rem 1.9rem;
      max-width: 650px;
      margin: 0 auto;
    }}

    .card-cross-wrap {{
      width: 24px;
      margin: -2.2rem auto 1.25rem;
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
      margin: 0 auto 1.2rem;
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

    /* =========================================
       DAY 1 / DAY 2 / DAY 3 UNMISTAKABLE HEADER
       ========================================= */
    .day-header {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.7rem;
      flex-wrap: wrap;
      margin-bottom: 1.55rem;
    }}

    .day-badge {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 0.34rem 1rem;
      border-radius: 999px;
      background: var(--color-powder-pill);
      border: 1px solid var(--color-powder-border);
      color: var(--color-ink);
      font-family: var(--font-sans);
      font-size: 0.74rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      font-weight: 600;
    }}

    .day-date-label {{
      font-family: var(--font-inscription);
      font-size: 0.86rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 500;
    }}

    /* =========================================
       FORMAL LETTERHEAD & TYPOGRAPHY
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
      margin-bottom: 1.2rem;
    }}

    .script-couple-name {{
      font-size: clamp(2.15rem, 4.5vw, 3.2rem);
      line-height: 1.38;
      color: var(--color-gold);
      padding: 0.2em 0.6rem 0.1em;
      display: block;
    }}

    .couple-and {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.1rem;
      color: var(--color-slate);
      display: block;
      margin: 0.1rem 0;
    }}

    .blessing-closing {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.15rem;
      line-height: 1.75;
      color: var(--color-slate);
      max-width: 480px;
      margin: 1.45rem auto 0;
    }}

    .card-gold-hairline {{
      width: 64px;
      height: 1px;
      background: var(--color-gold);
      opacity: 0.45;
      margin: 1.9rem auto;
    }}

    /* Compact Non-Repetitive Intro Day Switcher */
    .intro-rsvp-note {{
      max-width: 540px;
      margin: 0 auto;
    }}

    .intro-note-text {{
      font-family: var(--font-sans);
      font-size: 0.92rem;
      color: var(--color-charcoal);
      line-height: 1.6;
      margin-bottom: 1.1rem;
    }}

    .intro-note-text strong {{
      color: var(--color-ink);
      font-weight: 600;
    }}

    .day-jump-row {{
      display: flex;
      align-items: center;
      justify-content: center;
      flex-wrap: wrap;
      gap: 0.6rem;
    }}

    .day-jump-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.38rem;
      padding: 0.52rem 1.05rem;
      border-radius: 999px;
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      color: var(--color-charcoal);
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.8rem;
      transition: background 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
    }}

    .day-jump-pill:hover {{
      background: var(--color-powder-pill);
      border-color: var(--color-powder-border);
      transform: translateY(-1px);
    }}

    .jump-day-num {{
      font-weight: 600;
      color: var(--color-ink);
    }}

    .jump-sep {{
      color: var(--color-gold);
    }}

    .jump-day-date {{
      color: var(--color-slate);
    }}

    .jump-check {{
      display: none;
      color: #255D43;
      font-weight: 700;
      margin-left: 0.1rem;
    }}

    .jump-check.is-opened {{
      display: inline;
    }}

    /* Event Card Titles */
    .card-script-title {{
      font-size: clamp(2.25rem, 4.5vw, 3.3rem);
      line-height: 1.36;
      color: var(--color-gold);
      padding: 0.28em 0.75rem 0.12em;
      margin-bottom: 0.65rem;
    }}

    .card-script-title-spacious {{
      margin-bottom: 1.45rem;
    }}

    .card-readable-lead {{
      font-family: var(--font-serif);
      font-size: 1.22rem;
      color: var(--color-charcoal);
      line-height: 1.62;
      max-width: 520px;
      margin: 0 auto 1.75rem;
    }}

    /* =========================================
       UNIFIED SATURDAY CARD (PART 1 + PART 2)
       ========================================= */
    .wedding-part {{
      margin-top: 0.25rem;
    }}

    .part-time-pill {{
      display: inline-block;
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      border-radius: 999px;
      padding: 0.3rem 0.95rem;
      font-weight: 600;
      margin-bottom: 0.65rem;
    }}

    .part-time-pill-on-blue {{
      background: rgba(255, 255, 255, 0.72);
      border-color: rgba(132, 156, 158, 0.38);
      color: var(--color-ink);
    }}

    .part-heading {{
      font-family: var(--font-serif);
      font-size: clamp(1.65rem, 3.4vw, 2.05rem);
      font-weight: 600;
      color: var(--color-ink);
      line-height: 1.25;
      margin-bottom: 0.35rem;
    }}

    .part-subline {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      color: var(--color-slate);
      margin-bottom: 1.35rem;
      line-height: 1.55;
    }}

    .part-subline strong {{
      color: var(--color-charcoal);
      font-weight: 600;
    }}

    .part-bridge {{
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 0.9rem;
      margin: 2rem auto;
      max-width: 440px;
    }}

    .part-bridge-line {{
      flex: 1;
      height: 1px;
      background: rgba(173, 151, 110, 0.35);
    }}

    .part-bridge-label {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.02rem;
      color: var(--color-gold-deep);
      white-space: nowrap;
    }}

    /* Signature Villa Aurelia Powder-Blue Cardstock Inset inside Day 2 */
    .villa-inset-panel {{
      background-color: var(--color-villa-blue);
      border: 1px solid rgba(132, 156, 158, 0.36);
      border-radius: 8px;
      padding: 1.85rem 1.65rem 1.75rem;
      margin: 0 auto 2rem;
      max-width: 560px;
    }}

    .villa-monogram-wrap {{
      width: 54px;
      margin: 0 auto 1rem;
    }}

    .ed-monogram-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .saturday-rsvp-box {{
      padding-top: 0.35rem;
      scroll-margin-top: 5rem;
    }}

    .rsvp-helper-note {{
      font-family: var(--font-sans);
      font-size: 0.88rem;
      color: var(--color-slate);
      max-width: 490px;
      margin: 0 auto 1.15rem;
      line-height: 1.58;
    }}

    /* =========================================
       CLEAN SCANNABLE EVENT DETAILS TABLE
       ========================================= */
    .details-list {{
      text-align: left;
      max-width: 540px;
      margin: 0 auto 1.65rem;
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      border-radius: 6px;
      overflow: hidden;
    }}

    .details-list-blue {{
      background: rgba(255, 255, 255, 0.68);
      border-color: rgba(136, 158, 160, 0.34);
      margin-bottom: 1.35rem;
    }}

    .detail-row {{
      display: grid;
      grid-template-columns: 108px 1fr;
      gap: 0.65rem 1.1rem;
      padding: 0.9rem 1.2rem;
      border-bottom: 1px solid rgba(173, 151, 110, 0.16);
      align-items: baseline;
    }}

    .detail-row:last-child {{
      border-bottom: none;
    }}

    .detail-label {{
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 600;
    }}

    .detail-value {{
      font-family: var(--font-sans);
      font-size: 0.93rem;
      color: var(--color-charcoal);
      line-height: 1.6;
    }}

    .detail-value strong {{
      color: var(--color-ink);
      font-weight: 600;
    }}

    .venue-highlight {{
      font-family: var(--font-serif);
      font-size: 1.2rem;
      font-weight: 600;
      color: var(--color-ink);
    }}

    .gold-star {{
      color: var(--color-gold-deep);
    }}

    /* Vatican Arrival Map */
    .vatican-map-frame {{
      width: 100%;
      max-width: 540px;
      margin: 0 auto 1.15rem;
      padding: 0.55rem;
      background: #FFFFFF;
      border: 1px solid rgba(173, 151, 110, 0.24);
      border-radius: 4px;
    }}

    .vatican-map-img {{
      width: 100%;
      height: auto;
      display: block;
    }}

    /* =========================================
       SOFT ROUNDED PILL ACTIONS (No Gold Boxy Buttons)
       ========================================= */
    .card-rsvp-footer {{
      margin-top: 0.25rem;
    }}

    .pill-actions {{
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 0.8rem;
      flex-wrap: wrap;
    }}

    .pill-actions-compact {{
      gap: 0.65rem;
    }}

    .pill-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      border-radius: 999px;
      padding: 0.8rem 1.7rem;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.83rem;
      letter-spacing: 0.03em;
      font-weight: 500;
      transition: background 0.2s ease, border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    }}

    .pill-sm {{
      padding: 0.58rem 1.25rem;
      font-size: 0.78rem;
    }}

    .pill-btn:hover {{
      transform: translateY(-1px);
    }}

    .pill-primary {{
      background: var(--color-powder-pill);
      color: var(--color-ink);
      border: 1px solid var(--color-powder-border);
    }}

    .pill-primary:hover {{
      background: var(--color-powder-pill-hover);
      border-color: #9FB5B7;
      box-shadow: 0 4px 12px rgba(45, 65, 68, 0.08);
    }}

    .pill-outline {{
      background: #FFFFFF;
      color: var(--color-slate);
      border: 1px solid #D6D1C7;
    }}

    .pill-outline:hover {{
      color: var(--color-ink);
      border-color: var(--color-slate);
    }}

    .pill-outline-on-blue {{
      background: rgba(255, 255, 255, 0.72);
      color: var(--color-charcoal);
      border: 1px solid rgba(114, 134, 136, 0.45);
    }}

    .pill-outline-on-blue:hover {{
      background: #FFFFFF;
      border-color: var(--color-ink);
    }}

    .opened-pill-row {{
      min-height: 1.65rem;
      margin-top: 0.65rem;
      display: flex;
      justify-content: center;
      align-items: center;
    }}

    .rsvp-opened-badge {{
      display: none;
      font-family: var(--font-sans);
      font-size: 0.74rem;
      color: #255D43;
      background: #E8F3ED;
      border: 1px solid rgba(37, 93, 67, 0.26);
      border-radius: 999px;
      padding: 0.24rem 0.8rem;
      font-weight: 600;
    }}

    .rsvp-opened-badge.is-opened {{
      display: inline-flex;
      align-items: center;
    }}

    /* Spanish Steps Architectural Vignette (Sunday Card) */
    .spanish-steps-vignette {{
      width: 100%;
      max-width: 400px;
      margin: 1.75rem auto 0.2rem;
    }}

    .spanish-steps-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    /* =========================================
       COMPACT CLOSING FOOTER (No Redundant RSVP Block)
       ========================================= */
    .site-footer {{
      border-top: 1px solid var(--color-border-subtle);
      padding: 3.2rem 1.5rem 3.6rem;
      text-align: center;
    }}

    .footer-parchment {{
      background: var(--color-parchment);
    }}

    .footer-mist {{
      background: #ECF1F1;
    }}

    .rsvp-progress-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      font-family: var(--font-sans);
      font-size: 0.75rem;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--color-slate);
      background: #FFFFFF;
      border: 1px solid var(--color-border-subtle);
      border-radius: 999px;
      padding: 0.42rem 1.15rem;
      margin-bottom: 1.15rem;
      font-weight: 500;
      transition: color 0.25s ease, background 0.25s ease, border-color 0.25s ease;
    }}

    .rsvp-progress-pill.is-complete {{
      color: #255D43;
      background: #E8F3ED;
      border-color: rgba(37, 93, 67, 0.3);
      font-weight: 600;
    }}

    .footer-rsvp-note {{
      font-family: var(--font-sans);
      font-size: 0.9rem;
      color: var(--color-charcoal);
      line-height: 1.7;
      max-width: 480px;
      margin: 0 auto 2rem;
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
      margin: 0 auto 0.85rem;
    }}

    .footer-names {{
      font-family: var(--font-inscription);
      font-size: 0.9rem;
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
        padding: 0.58rem 1rem;
      }}
      .sticky-brand-text {{
        font-size: 0.78rem;
      }}
      .sticky-nav-pill {{
        padding: 0.36rem 0.75rem;
        font-size: 0.68rem;
      }}
      .stationery-band {{
        padding: 2.1rem 0.85rem;
      }}
      .stationery-card::before {{
        inset: 8px;
      }}
      .card-botanical-top {{
        padding: 1rem 0.8rem 0;
      }}
      .card-botanical-bottom {{
        padding: 0 0.8rem 1rem;
      }}
      .card-inner {{
        padding: 0.3rem 1.25rem 1.55rem;
      }}
      .card-cross-wrap {{
        width: 20px;
        margin: -1.45rem auto 0.95rem;
      }}
      .card-crest-wrap {{
        width: 146px;
        margin-bottom: 1rem;
      }}
      .crest-in-arch {{
        margin-top: -3.5rem;
      }}
      .detail-row {{
        grid-template-columns: 1fr;
        gap: 0.2rem;
        padding: 0.85rem 1rem;
      }}
      .villa-inset-panel {{
        padding: 1.5rem 1.05rem 1.45rem;
      }}
      .pill-btn {{
        width: 100%;
      }}
      .pill-sm {{
        width: 100%;
      }}
      .spanish-steps-vignette {{
        max-width: 300px;
        margin-top: 1.45rem;
      }}
    }}

    @media (max-width: 480px) {{
      .sticky-brand-text {{
        display: none;
      }}
      .h1-mega {{
        font-size: clamp(2.7rem, 11vw, 3.5rem);
      }}
      .script-couple-name {{
        font-size: clamp(1.75rem, 7.6vw, 2.35rem);
      }}
      .card-script-title {{
        font-size: clamp(1.9rem, 8vw, 2.5rem);
      }}
      .crest-in-arch {{
        margin-top: -2.75rem;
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

  <!-- Subtle Sticky Top Day Navigation -->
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
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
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

          <div>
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

  <!-- Compact Closing Footer -->
  <footer class="site-footer {footer_band_class}">
{progress_html}    <p class="footer-rsvp-note">
      Kindly reply by <strong>31 January 2027</strong>.<br>
      Questions or prefer to reply by email? Write to
      <a href="mailto:wedding@innamorati.ch?subject=Rome%20Wedding%20RSVP" class="rsvp-email-link">wedding@innamorati.ch</a>
    </p>
    <div class="footer-monogram">{ed_gold_footer}</div>
    <div class="footer-names">Elia Mercedes Innamorati &amp; Daniel Alexander Meister</div>
  </footer>

  <script>
    const PAGE_EVENT_KEYS = {event_keys_js};
    const STORAGE_KEY = 'rome_rsvp_opened_v1';

    function updateProgressUI(saved) {{
      const progressBar = document.getElementById('rsvpProgressBar');
      if (!progressBar || PAGE_EVENT_KEYS.length <= 1) return;
      const openedCount = PAGE_EVENT_KEYS.filter(k => Boolean(saved[k])).length;
      if (openedCount >= PAGE_EVENT_KEYS.length) {{
        progressBar.textContent = '✓ All ' + PAGE_EVENT_KEYS.length + ' RSVP forms opened';
        progressBar.classList.add('is-complete');
      }} else {{
        progressBar.textContent = openedCount + ' of ' + PAGE_EVENT_KEYS.length + ' RSVP forms opened';
        progressBar.classList.remove('is-complete');
      }}
    }}

    function loadOpenedStates() {{
      let saved = {{}};
      try {{
        saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');
        Object.keys(saved).forEach(key => {{
          if (saved[key]) {{
            document.querySelectorAll('[data-badge-key="' + key + '"]').forEach(el => {{
              el.classList.add('is-opened');
            }});
          }}
        }});
      }} catch (e) {{}}
      updateProgressUI(saved);
    }}

    function markFormOpened(key) {{
      let saved = {{}};
      try {{
        saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');
        saved[key] = true;
        localStorage.setItem(STORAGE_KEY, JSON.stringify(saved));
      }} catch (e) {{
        saved[key] = true;
      }}
      document.querySelectorAll('[data-badge-key="' + key + '"]').forEach(el => {{
        el.classList.add('is-opened');
      }});
      updateProgressUI(saved);
    }}

    function initRsvpTracking() {{
      loadOpenedStates();
      document.querySelectorAll('.rsvp-track').forEach(link => {{
        link.addEventListener('click', () => {{
          const key = link.getAttribute('data-rsvp-key');
          if (key) markFormOpened(key);
        }});
      }});
    }}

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
          const scrollMarker = window.scrollY + window.innerHeight * 0.35;
          let activeId = null;
          sections.forEach(item => {{
            if (item.el.offsetTop <= scrollMarker) {{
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

    function dismissPreloader() {{
      const preloader = document.getElementById('sitePreloader');
      if (preloader && !preloader.classList.contains('loaded')) {{
        preloader.classList.add('loaded');
        setTimeout(initScrollReveals, 80);
      }}
    }}

    if (document.readyState === 'loading') {{
      document.addEventListener('DOMContentLoaded', () => {{
        initRsvpTracking();
        initStickyNav();
        initScrollReveals();
      }});
    }} else {{
      initRsvpTracking();
      initStickyNav();
      initScrollReveals();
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
