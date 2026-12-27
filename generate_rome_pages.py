#!/usr/bin/env python3
"""
generate_rome_pages.py
Generates the 3 shareable Rome wedding invitation tier pages designed directly
from the original physical invitation stationery suite (April 16–18, 2027),
with clear at-a-glance navigation, readable typography, soft pill controls
(no gold boxy buttons), and direct links to the 3 official RSVP Google Forms:

  1. /rome-weekend     -> Fri (Ciampini) + Sat (St Peter's & Villa Aurelia) + Sun (Hassler)
  2. /rome-celebration -> Sat (St Peter's & Villa Aurelia) + Sun (Hassler)
  3. /rome-wedding     -> Sat (St Peter's & Villa Aurelia) only

Each tier is written to both `<slug>.html` and `<slug>/index.html` for clean
URLs on GitHub Pages (https://innamorati-meister.com/<slug>).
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
        'hero_sub': 'Rome, Italy',
        'overview_title': 'Your Rome Weekend at a Glance',
        'overview_sub': 'Three days of celebrations in Rome. Please register for each day by 31 January 2027.',
        'has_friday': True,
        'has_sunday': True,
        'rsvp_lead': (
            "There is one quick 1-minute RSVP form for each day so we can confirm "
            "your attendance and Saturday dinner choice. Please complete <strong>all 3 forms</strong> "
            "below by <strong>31 January 2027</strong>."
        ),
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
        'hero_sub': 'Rome, Italy',
        'overview_title': 'Your Rome Celebrations at a Glance',
        'overview_sub': 'Two days of celebrations in Rome. Please register for each day by 31 January 2027.',
        'has_friday': False,
        'has_sunday': True,
        'rsvp_lead': (
            "There is one quick 1-minute RSVP form for each day so we can confirm "
            "your attendance and Saturday dinner choice. Please complete <strong>both forms</strong> "
            "below by <strong>31 January 2027</strong>."
        ),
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
        'hero_dates': '17 APRIL 2027',
        'hero_sub': "St Peter's Basilica · Villa Aurelia · Rome",
        'overview_title': 'Wedding Day at a Glance',
        'overview_sub': 'Saturday, 17 April 2027 in Rome. Please register below by 31 January 2027.',
        'has_friday': False,
        'has_sunday': False,
        'rsvp_lead': (
            "Please complete the short RSVP form below by <strong>31 January 2027</strong> "
            "to confirm your attendance for the ceremony &amp; celebration and select your dinner meal."
        ),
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


def render_overview_items(has_friday: bool, has_sunday: bool) -> str:
    items = []
    if has_friday:
        items.append("""          <a href="#friday" class="glance-item">
            <div class="glance-day">Friday, 16 April</div>
            <div class="glance-title">Cocktail Reception</div>
            <div class="glance-meta">6:00 PM &middot; Terrazza Ciampini</div>
            <div class="glance-attire">Elegant Cocktail Attire</div>
          </a>""")
    items.append("""          <a href="#saturday" class="glance-item">
            <div class="glance-day">Saturday, 17 April</div>
            <div class="glance-title">Nuptial Mass &amp; Celebration</div>
            <div class="glance-meta">3:00 PM Arrival (St Peter's) &middot; 5:30 PM (Villa Aurelia)</div>
            <div class="glance-attire">Formal Attire (Shoulders &amp; knees covered; dark suits)</div>
          </a>""")
    if has_sunday:
        items.append("""          <a href="#sunday" class="glance-item">
            <div class="glance-day">Sunday, 18 April</div>
            <div class="glance-title">A Roman Farewell Lunch</div>
            <div class="glance-meta">12:30 PM &middot; Hotel Hassler Roma</div>
            <div class="glance-attire">Elegant Daytime Attire (Jackets for gentlemen)</div>
          </a>""")
    return '\n'.join(items)


def render_friday_section(rel: str) -> str:
    top_arch = img_tag('assets/images/invitation/botanical_friday_top.png', rel, '', 'botanical-arch-img')
    crest = img_tag('assets/images/invitation/ed_crest_gold_blue.png', rel, 'E &amp; D Monogram Crest', 'ed-crest-img')
    bot_arch = img_tag('assets/images/invitation/botanical_friday_bottom.png', rel, '', 'botanical-arch-img')

    return f"""    <!-- FRIDAY, 16 APRIL 2027: COCKTAIL RECEPTION (Matches Physical Card 4) -->
    <section class="stationery-band band-parchment" id="friday">
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {top_arch}
        </div>

        <div class="card-inner">
          <div class="card-crest-wrap crest-in-arch">
            {crest}
          </div>

          <div class="card-eyebrow">Day 1 &middot; An Evening in Rome</div>
          <h3 class="card-script-title">Cocktail Reception</h3>
          <p class="card-readable-lead">
            Please join us for an evening of celebration on the eve of our wedding.
          </p>

          <div class="details-list">
            <div class="detail-row">
              <div class="detail-label">When</div>
              <div class="detail-value"><strong>Friday, 16 April 2027</strong> at <strong>6:00 PM</strong></div>
            </div>
            <div class="detail-row">
              <div class="detail-label">Where</div>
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

          <div class="pill-actions">
            <a href="{FORMS['friday']}" target="_blank" rel="noopener" class="pill-btn pill-primary rsvp-track" data-rsvp-key="friday">
              <span>RSVP for Friday</span>
              <span aria-hidden="true">&rarr;</span>
            </a>
            <a href="https://maps.google.com/?q=Terrazza+Ciampini+Piazza+della+Trinita+dei+Monti+2+Roma" target="_blank" rel="noopener" class="pill-btn pill-outline">
              <span>Google Maps</span>
            </a>
          </div>
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {bot_arch}
        </div>
      </article>
    </section>
"""


def render_saturday_section(slug: str, rel: str, day_prefix: str) -> str:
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

    villa_top = img_tag('assets/images/invitation/botanical_villa_top.png', rel, '', 'botanical-arch-img')
    villa_bot = img_tag('assets/images/invitation/botanical_villa_bottom.png', rel, '', 'botanical-arch-img')
    ed_gold = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'ed-monogram-img')

    return f"""    <!-- SATURDAY, 17 APRIL 2027: NUPTIAL MASS & WEDDING CELEBRATION (Matches Physical Cards 2 & 3) -->
    <section class="stationery-band band-powder-mist" id="saturday">
      <div class="saturday-stack">

        <!-- CARD 2: ST PETER'S BASILICA NUPTIAL MASS & ARRIVAL MAP -->
        <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
          <div class="card-botanical-top" aria-hidden="true">
            {vat_top}
          </div>

          <div class="card-inner">
            <div class="card-cross-wrap" aria-hidden="true">
              {cross_img}
            </div>

            <div class="card-eyebrow">{day_prefix}Part 1 &middot; The Ceremony</div>
            <h3 class="card-script-title">The Nuptial Mass</h3>
            <p class="card-readable-lead">
              Celebrated by <strong>His Eminence Cardinal Fernando V&eacute;rgez Alzaga</strong>
            </p>

            <div class="details-list">
              <div class="detail-row">
                <div class="detail-label">When</div>
                <div class="detail-value">
                  <strong>Saturday, 17 April 2027</strong><br>
                  <strong>Arrive by 3:00 PM</strong> &middot; Ceremony starts at <strong>3:30 PM</strong>
                </div>
              </div>
              <div class="detail-row">
                <div class="detail-label">Where</div>
                <div class="detail-value">
                  <strong class="venue-highlight">Cappella del Coro (Choir Chapel)</strong><br>
                  St Peter's Basilica, Vatican City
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

            <div class="card-gold-hairline" aria-hidden="true"></div>

            <!-- Reverse of St Peter's Physical Card: Arrival Map & Clear Steps -->
            <div class="vatican-arrival-block">
              <h4 class="card-script-subtitle">Arrival at St Peter's Basilica</h4>

              <div class="vatican-cutoff-banner">
                <strong>Important: Please arrive by 3:00 PM</strong>
                <span>Late entry is not possible for Vatican security reasons.</span>
              </div>

              <div class="vatican-map-frame">
                {vat_map}
              </div>

              <div class="vatican-steps">
                <div class="vatican-step">
                  <span class="step-num" aria-hidden="true">1</span>
                  <div>
                    <div class="step-title">Go to Ingresso del Petriano <span class="gold-star">&starf;</span> (marked on map)</div>
                    <div class="step-detail">Piazza del Sant'Uffizio, 00193 Rome, Italy &mdash; Vatican City guest entrance (not the public tourist lines).</div>
                  </div>
                </div>
                <div class="vatican-step">
                  <span class="step-num" aria-hidden="true">2</span>
                  <div>
                    <div class="step-title">Meet Our Hosts for the Choir Chapel</div>
                    <div class="step-detail">Our hosts will greet you at the entrance and guide you inside to Cappella del Coro for the 3:30 PM ceremony.</div>
                  </div>
                </div>
              </div>

              <div class="pill-actions">
                <a href="https://www.google.com/maps/search/?api=1&amp;query=41.9011,12.4561" target="_blank" rel="noopener" class="pill-btn pill-primary">
                  <span>Open Entrance Pin on Map</span>
                  <span aria-hidden="true">&rarr;</span>
                </a>
                <a href="{web_guide}" onclick="this.href=location.protocol==='file:'?'{local_guide}':'{web_guide}'" class="pill-btn pill-outline">
                  <span>Full Vatican Arrival Guide</span>
                </a>
              </div>
            </div>
          </div>

          <div class="card-botanical-bottom" aria-hidden="true">
            {vat_bot}
          </div>
        </article>

        <!-- CARD 3: THE WEDDING CELEBRATION AT VILLA AURELIA (Exact Powder-Blue Cardstock #E1E8E8) -->
        <article class="stationery-card card-villa-blue reveal-item" style="--delay: 0.1s;">
          <div class="card-botanical-top" aria-hidden="true">
            {villa_top}
          </div>

          <div class="card-inner">
            <div class="card-monogram-wrap monogram-in-arch">
              {ed_gold}
            </div>

            <div class="card-eyebrow">{day_prefix}Part 2 &middot; Dinner &amp; Dancing</div>
            <h3 class="card-script-title">The Wedding Celebration</h3>
            <p class="card-readable-lead">
              An evening of celebration, dinner and dancing following the ceremony.
            </p>

            <div class="details-list details-list-blue">
              <div class="detail-row">
                <div class="detail-label">When</div>
                <div class="detail-value"><strong>Saturday, 17 April 2027</strong> at <strong>5:30 PM</strong></div>
              </div>
              <div class="detail-row">
                <div class="detail-label">Where</div>
                <div class="detail-value">
                  <strong class="venue-highlight">Villa Aurelia</strong><br>
                  Largo di Porta San Pancrazio, 1, Roma
                </div>
              </div>
              <div class="detail-row">
                <div class="detail-label">Transport</div>
                <div class="detail-value">Private transportation will be provided directly from the Vatican after the ceremony.</div>
              </div>
            </div>

            <div class="pill-actions">
              <a href="{FORMS['saturday']}" target="_blank" rel="noopener" class="pill-btn pill-on-blue rsvp-track" data-rsvp-key="saturday">
                <span>RSVP &amp; Choose Dinner Meal</span>
                <span aria-hidden="true">&rarr;</span>
              </a>
              <a href="https://maps.google.com/?q=Villa+Aurelia+Largo+di+Porta+San+Pancrazio+1+Roma" target="_blank" rel="noopener" class="pill-btn pill-outline-on-blue">
                <span>Villa Aurelia on Maps</span>
              </a>
            </div>
          </div>

          <div class="card-botanical-bottom" aria-hidden="true">
            {villa_bot}
          </div>
        </article>

      </div>
    </section>
"""


def render_sunday_section(rel: str, day_num: int) -> str:
    top_arch = img_tag('assets/images/invitation/botanical_hassler_top.png', rel, '', 'botanical-arch-img')
    crest = img_tag('assets/images/invitation/ed_crest_gold_blue.png', rel, 'E &amp; D Monogram Crest', 'ed-crest-img')
    steps = img_tag(
        'assets/images/spanish_steps_illustration.png',
        rel,
        'Architectural illustration of the Spanish Steps and Trinit&agrave; dei Monti, Rome',
        'spanish-steps-img'
    )

    return f"""    <!-- SUNDAY, 18 APRIL 2027: A ROMAN FAREWELL (Matches Physical Card 1) -->
    <section class="stationery-band band-parchment" id="sunday">
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {top_arch}
        </div>

        <div class="card-inner">
          <div class="card-crest-wrap crest-in-arch">
            {crest}
          </div>

          <div class="card-eyebrow">Day {day_num} &middot; Farewell Lunch</div>
          <h3 class="card-script-title">A Roman Farewell</h3>
          <p class="card-readable-lead">
            Please join us for a farewell lunch as we bring our wedding celebrations to a close.
          </p>

          <div class="details-list">
            <div class="detail-row">
              <div class="detail-label">When</div>
              <div class="detail-value"><strong>Sunday, 18 April 2027</strong> at <strong>12:30 PM</strong></div>
            </div>
            <div class="detail-row">
              <div class="detail-label">Where</div>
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

          <div class="pill-actions">
            <a href="{FORMS['sunday']}" target="_blank" rel="noopener" class="pill-btn pill-primary rsvp-track" data-rsvp-key="sunday">
              <span>RSVP for Sunday Lunch</span>
              <span aria-hidden="true">&rarr;</span>
            </a>
            <a href="https://maps.google.com/?q=Hotel+Hassler+Roma+Piazza+della+Trinita+dei+Monti+6" target="_blank" rel="noopener" class="pill-btn pill-outline">
              <span>Google Maps</span>
            </a>
          </div>

          <figure class="spanish-steps-vignette">
            {steps}
          </figure>
        </div>
      </article>
    </section>
"""


def render_rsvp_cards(has_friday: bool, has_sunday: bool) -> tuple[str, list[str]]:
    events = []
    if has_friday:
        events.append({
            'key': 'friday',
            'day': 'Friday, 16 April &middot; 6:00 PM',
            'title': 'Cocktail Reception',
            'venue': 'Terrazza Ciampini',
            'detail': 'Confirm attendance and any dietary requirements or allergies.',
            'cta': 'RSVP for Cocktail Reception',
            'url': FORMS['friday'],
        })
    events.append({
        'key': 'saturday',
        'day': 'Saturday, 17 April &middot; 3:30 PM &amp; 5:30 PM',
        'title': 'Ceremony &amp; Wedding Celebration',
        'venue': "St Peter's Basilica &amp; Villa Aurelia",
        'detail': 'Confirm attendance for both venues, choose your dinner meal (Meat, Fish, or Vegetarian), and share any dietary notes.',
        'cta': 'RSVP &amp; Choose Dinner Meal',
        'url': FORMS['saturday'],
    })
    if has_sunday:
        events.append({
            'key': 'sunday',
            'day': 'Sunday, 18 April &middot; 12:30 PM',
            'title': 'A Roman Farewell Lunch',
            'venue': 'Hotel Hassler Roma',
            'detail': 'Confirm attendance and any dietary requirements or allergies.',
            'cta': 'RSVP for Farewell Lunch',
            'url': FORMS['sunday'],
        })

    total = len(events)
    cards_html = []
    for idx, ev in enumerate(events, 1):
        step_badge = f'<span class="rsvp-step-num" aria-hidden="true">{idx}</span>' if total > 1 else ''
        cards_html.append(f"""          <div class="rsvp-event-card" data-card-key="{ev['key']}">
            <div class="rsvp-card-header">
              <div class="rsvp-title-group">
                {step_badge}
                <div>
                  <div class="rsvp-card-day">{ev['day']}</div>
                  <h3 class="rsvp-card-title">{ev['title']}</h3>
                  <div class="rsvp-card-venue">{ev['venue']}</div>
                </div>
              </div>
              <span class="rsvp-opened-badge" data-badge-key="{ev['key']}" aria-live="polite">&#10003; Opened</span>
            </div>
            <p class="rsvp-card-detail">{ev['detail']}</p>
            <a href="{ev['url']}" target="_blank" rel="noopener" class="pill-btn pill-primary rsvp-card-cta rsvp-track" data-rsvp-key="{ev['key']}">
              <span>{ev['cta']}</span>
              <span aria-hidden="true">&rarr;</span>
            </a>
          </div>""")

    return '\n'.join(cards_html), [e['key'] for e in events]


def render_page(tier: dict, is_subfolder: bool) -> str:
    rel = '../' if is_subfolder else ''
    slug = tier['slug']
    has_friday = tier['has_friday']
    has_sunday = tier['has_sunday']

    ed_gold_preloader = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')
    ed_gold_nav = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')
    ed_gold_footer = img_tag('assets/images/invitation/ed_monogram_gold.png', rel, 'E &amp; D Monogram', 'monogram-img')

    letterhead_top = img_tag('assets/images/invitation/botanical_vatican_top.png', rel, '', 'botanical-arch-img')
    letterhead_bot = img_tag('assets/images/invitation/botanical_vatican_bottom.png', rel, '', 'botanical-arch-img')
    letterhead_cross = img_tag('assets/images/invitation/vatican_cross_gold.png', rel, '', 'vatican-cross-img')

    rsvp_top = img_tag('assets/images/invitation/botanical_rsvp_top.png', rel, '', 'botanical-arch-img')
    rsvp_bot = img_tag('assets/images/invitation/botanical_rsvp_bottom.png', rel, '', 'botanical-arch-img')

    overview_items_html = render_overview_items(has_friday, has_sunday)

    events_sections = ''
    if has_friday:
        events_sections += render_friday_section(rel)
    sat_prefix = 'Day 2 &middot; ' if has_friday else ('Day 1 &middot; ' if has_sunday else 'Saturday &middot; ')
    events_sections += render_saturday_section(slug, rel, sat_prefix)
    if has_sunday:
        sun_num = 3 if has_friday else 2
        events_sections += render_sunday_section(rel, sun_num)

    rsvp_cards_html, event_keys = render_rsvp_cards(has_friday, has_sunday)
    total_events = len(event_keys)
    event_keys_js = '[' + ', '.join(f"'{k}'" for k in event_keys) + ']'

    progress_html = ''
    if total_events > 1:
        progress_html = (
            f'          <div id="rsvpProgressBar" class="rsvp-progress-pill" '
            f'aria-live="polite">0 of {total_events} forms opened</div>\n'
        )

    rsvp_band_class = 'band-powder-mist' if has_sunday else 'band-parchment'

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
      --color-gold-hairline: rgba(173, 151, 110, 0.32);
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
    .card-script-title,
    .card-script-subtitle,
    .rsvp-headline {{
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
       STICKY SUBTLE TOP BAR (Soft Pill — No Gold Square)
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
      padding: 0.65rem 1.8rem;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--color-border-subtle);
      transform: translateY(-100%);
      opacity: 0;
      transition: transform 0.35s ease, opacity 0.35s ease;
    }}

    .sticky-nav.visible {{
      transform: translateY(0);
      opacity: 1;
    }}

    .sticky-brand {{
      display: inline-flex;
      align-items: center;
      gap: 0.65rem;
      text-decoration: none;
      color: var(--color-ink);
    }}

    .sticky-brand-monogram {{
      width: 34px;
      height: 30px;
      display: inline-flex;
    }}

    .sticky-brand-text {{
      font-family: var(--font-inscription);
      font-size: 0.9rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-ink);
    }}

    .sticky-rsvp-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      background: var(--color-powder-pill);
      color: var(--color-ink);
      border: 1px solid var(--color-powder-border);
      border-radius: 999px;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.74rem;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      font-weight: 500;
      padding: 0.5rem 1.25rem;
      transition: background 0.2s ease, transform 0.2s ease;
    }}

    .sticky-rsvp-pill:hover {{
      background: var(--color-powder-pill-hover);
      transform: translateY(-1px);
    }}

    /* =========================================
       FULLSCREEN CINEMATIC VIDEO HERO (Airy Frosted Glass Pill)
       ========================================= */
    .hero {{
      position: relative;
      width: 100%;
      height: 100vh;
      height: 100svh;
      min-height: 620px;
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
      background: radial-gradient(circle at center, rgba(16, 15, 13, 0.25) 0%, rgba(16, 15, 13, 0.64) 100%);
      z-index: 2;
    }}

    .hero-top-label {{
      position: absolute;
      top: 2.2rem;
      left: 0;
      right: 0;
      z-index: 10;
      font-family: var(--font-inscription);
      font-size: 0.76rem;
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
      font-size: clamp(3.1rem, 9vw, 7rem);
      line-height: 1.24;
      padding: 0.25em 1rem 0.15em;
      margin: 0 0 0.4rem;
      color: #FFFFFF;
      text-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
      opacity: 0;
      animation: luxuryFadeUp 1.6s cubic-bezier(0.16, 1, 0.3, 1) 0.25s forwards;
    }}

    .location-text {{
      font-family: var(--font-inscription);
      font-size: 0.88rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.94);
      margin-bottom: 0.45rem;
      text-shadow: 0 2px 12px rgba(0, 0, 0, 0.5);
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 0.55s forwards;
    }}

    .hero-date {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.45rem;
      color: rgba(255, 255, 255, 0.94);
      letter-spacing: 0.04em;
      text-shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
      margin-bottom: 2.1rem;
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 0.8s forwards;
    }}

    .hero-rsvp-link {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.55rem;
      max-width: calc(100vw - 2.5rem);
      padding: 0.82rem 1.85rem;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.14);
      backdrop-filter: blur(10px);
      -webkit-backdrop-filter: blur(10px);
      border: 1px solid rgba(255, 255, 255, 0.72);
      color: #FFFFFF;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.78rem;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      font-weight: 500;
      transition: background 0.25s ease, transform 0.25s ease, border-color 0.25s ease;
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 1.05s forwards;
    }}

    .hero-rsvp-link:hover {{
      background: rgba(255, 255, 255, 0.26);
      border-color: #FFFFFF;
      transform: translateY(-2px);
    }}

    .scroll-down {{
      position: absolute;
      bottom: 2rem;
      left: 0;
      right: 0;
      margin: 0 auto;
      width: max-content;
      z-index: 10;
      color: rgba(255, 255, 255, 0.85);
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
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 1.25s forwards;
    }}

    .scroll-down:hover {{
      color: #FFFFFF;
    }}

    .scroll-down svg {{
      animation: subtlePulseArrow 2.2s ease-in-out 2.5s infinite;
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
    }}

    .band-parchment {{
      background-color: var(--color-parchment);
    }}

    .band-powder-mist {{
      background: linear-gradient(180deg, #ECF1F1 0%, #E7EEEE 50%, #ECF1F1 100%);
      border-top: 1px solid rgba(152, 173, 174, 0.28);
      border-bottom: 1px solid rgba(152, 173, 174, 0.28);
    }}

    .saturday-stack {{
      display: flex;
      flex-direction: column;
      gap: 2.6rem;
      max-width: 780px;
      margin: 0 auto;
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

    .card-villa-blue {{
      background-color: var(--color-villa-blue);
      border: 1px solid rgba(132, 156, 158, 0.36);
    }}

    .stationery-card::before {{
      content: '';
      position: absolute;
      inset: 11px;
      border: 1px solid rgba(173, 151, 110, 0.16);
      pointer-events: none;
      z-index: 2;
    }}

    .card-villa-blue::before {{
      border-color: rgba(136, 158, 160, 0.28);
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
      margin: -2.2rem auto 1.2rem;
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

    .card-monogram-wrap {{
      width: 74px;
      margin: 0 auto 1.15rem;
    }}

    .monogram-in-arch {{
      margin-top: -4.9rem;
    }}

    .ed-monogram-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    /* =========================================
       READABLE STATIONERY TYPOGRAPHY
       ========================================= */
    .card-eyebrow {{
      font-family: var(--font-sans);
      font-size: 0.74rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-slate);
      font-weight: 500;
      margin-bottom: 1.05rem;
    }}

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
      margin: 2rem auto;
    }}

    .card-script-title {{
      font-size: clamp(2.25rem, 4.5vw, 3.3rem);
      line-height: 1.36;
      color: var(--color-gold);
      padding: 0.22em 0.75rem 0.12em;
      margin-bottom: 0.75rem;
    }}

    .card-script-subtitle {{
      font-size: clamp(1.85rem, 3.8vw, 2.55rem);
      line-height: 1.38;
      color: var(--color-gold);
      padding: 0.18em 0.6rem 0.1em;
      margin-bottom: 1.15rem;
    }}

    .card-readable-lead {{
      font-family: var(--font-serif);
      font-size: 1.24rem;
      color: var(--color-charcoal);
      line-height: 1.65;
      max-width: 520px;
      margin: 0 auto 1.8rem;
    }}

    /* =========================================
       AT-A-GLANCE SCHEDULE OVERVIEW (Inside Letterhead Card)
       ========================================= */
    .glance-box {{
      text-align: left;
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      border-radius: 6px;
      padding: 1.6rem 1.7rem;
      margin-top: 0.4rem;
    }}

    .glance-header {{
      text-align: center;
      margin-bottom: 1.25rem;
    }}

    .glance-heading {{
      font-family: var(--font-inscription);
      font-size: 0.92rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 600;
      margin-bottom: 0.35rem;
    }}

    .glance-sub {{
      font-family: var(--font-sans);
      font-size: 0.88rem;
      color: var(--color-slate);
      line-height: 1.55;
    }}

    .glance-list {{
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
      margin-bottom: 1.25rem;
    }}

    .glance-item {{
      display: block;
      text-decoration: none;
      background: #FFFFFF;
      border: 1px solid var(--color-border-subtle);
      border-left: 3px solid var(--color-powder-border);
      border-radius: 4px;
      padding: 0.95rem 1.15rem;
      transition: border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    }}

    .glance-item:hover {{
      border-color: var(--color-powder-border);
      border-left-color: var(--color-gold);
      transform: translateX(2px);
      box-shadow: 0 4px 14px rgba(34, 32, 28, 0.05);
    }}

    .glance-day {{
      font-family: var(--font-sans);
      font-size: 0.73rem;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 600;
      margin-bottom: 0.15rem;
    }}

    .glance-title {{
      font-family: var(--font-serif);
      font-size: 1.32rem;
      font-weight: 600;
      color: var(--color-ink);
      line-height: 1.25;
      margin-bottom: 0.2rem;
    }}

    .glance-meta {{
      font-family: var(--font-sans);
      font-size: 0.88rem;
      color: var(--color-charcoal);
      margin-bottom: 0.15rem;
    }}

    .glance-attire {{
      font-family: var(--font-sans);
      font-size: 0.8rem;
      color: var(--color-slate);
    }}

    .glance-footer {{
      text-align: center;
    }}

    /* =========================================
       CLEAN SCANNABLE EVENT DETAILS TABLE
       ========================================= */
    .details-list {{
      text-align: left;
      max-width: 540px;
      margin: 0 auto 1.85rem;
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      border-radius: 6px;
      overflow: hidden;
    }}

    .details-list-blue {{
      background: rgba(255, 255, 255, 0.62);
      border-color: rgba(136, 158, 160, 0.35);
    }}

    .detail-row {{
      display: grid;
      grid-template-columns: 112px 1fr;
      gap: 0.75rem 1.15rem;
      padding: 0.95rem 1.25rem;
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
      font-size: 0.94rem;
      color: var(--color-charcoal);
      line-height: 1.6;
    }}

    .detail-value strong {{
      color: var(--color-ink);
      font-weight: 600;
    }}

    .venue-highlight {{
      font-family: var(--font-serif);
      font-size: 1.22rem;
      font-weight: 600;
      color: var(--color-ink);
    }}

    /* =========================================
       SOFT ROUNDED PILL ACTIONS (Zero Gold Boxy Buttons!)
       ========================================= */
    .pill-actions {{
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 0.85rem;
      flex-wrap: wrap;
      margin-top: 0.25rem;
    }}

    .pill-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      border-radius: 999px;
      padding: 0.78rem 1.65rem;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.82rem;
      letter-spacing: 0.04em;
      font-weight: 500;
      transition: background 0.2s ease, border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    }}

    .pill-btn:hover {{
      transform: translateY(-1px);
    }}

    /* Primary soft powder-blue stationery pill */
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

    /* Crisp white pill on powder-blue Villa Aurelia card */
    .pill-on-blue {{
      background: #FFFFFF;
      color: var(--color-ink);
      border: 1px solid rgba(132, 156, 158, 0.52);
    }}

    .pill-on-blue:hover {{
      background: #F6FAFA;
      border-color: var(--color-slate);
      box-shadow: 0 4px 12px rgba(45, 65, 68, 0.08);
    }}

    /* Subtle outline pill for secondary links (Google Maps, Guide) */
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
      background: transparent;
      color: var(--color-charcoal);
      border: 1px solid rgba(94, 108, 110, 0.42);
    }}

    .pill-outline-on-blue:hover {{
      background: rgba(255, 255, 255, 0.55);
      border-color: var(--color-ink);
    }}

    /* =========================================
       VATICAN ARRIVAL MAP & STEPS
       ========================================= */
    .vatican-arrival-block {{
      margin: 0.2rem 0;
    }}

    .vatican-cutoff-banner {{
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      gap: 0.2rem;
      background: var(--color-powder-pill);
      border: 1px solid var(--color-powder-border);
      border-radius: 6px;
      padding: 0.9rem 1.55rem;
      margin-bottom: 1.45rem;
      max-width: 100%;
    }}

    .vatican-cutoff-banner strong {{
      font-family: var(--font-sans);
      font-size: 0.92rem;
      color: var(--color-ink);
      font-weight: 600;
    }}

    .vatican-cutoff-banner span {{
      font-family: var(--font-sans);
      font-size: 0.84rem;
      color: var(--color-slate);
    }}

    .vatican-map-frame {{
      width: 100%;
      max-width: 580px;
      margin: 0 auto 1.6rem;
      padding: 0.6rem;
      background: #FFFFFF;
      border: 1px solid rgba(173, 151, 110, 0.24);
      border-radius: 4px;
    }}

    .vatican-map-img {{
      width: 100%;
      height: auto;
      display: block;
    }}

    .vatican-steps {{
      max-width: 520px;
      margin: 0 auto 1.65rem;
      text-align: left;
      display: flex;
      flex-direction: column;
      gap: 1.05rem;
    }}

    .vatican-step {{
      display: flex;
      align-items: flex-start;
      gap: 0.85rem;
    }}

    .step-num {{
      width: 26px;
      height: 26px;
      border-radius: 50%;
      background: var(--color-powder-pill);
      border: 1px solid var(--color-powder-border);
      color: var(--color-ink);
      font-family: var(--font-sans);
      font-size: 0.78rem;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      margin-top: 0.15rem;
    }}

    .step-title {{
      font-family: var(--font-sans);
      font-size: 0.93rem;
      color: var(--color-ink);
      font-weight: 600;
      margin-bottom: 0.15rem;
    }}

    .gold-star {{
      color: var(--color-gold-deep);
    }}

    .step-detail {{
      font-family: var(--font-sans);
      font-size: 0.88rem;
      color: var(--color-slate);
      line-height: 1.55;
    }}

    /* =========================================
       SPANISH STEPS ARCHITECTURAL VIGNETTE (Card 1)
       ========================================= */
    .spanish-steps-vignette {{
      width: 100%;
      max-width: 410px;
      margin: 2.3rem auto 0.2rem;
    }}

    .spanish-steps-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    /* =========================================
       KINDLY REPLY / RSVP SECTION
       ========================================= */
    .rsvp-band {{
      scroll-margin-top: 4.5rem;
    }}

    .rsvp-headline {{
      font-size: clamp(2.55rem, 5vw, 3.5rem);
      line-height: 1.35;
      color: var(--color-gold);
      padding: 0.2em 0.6rem 0.1em;
      margin-top: 0.2rem;
      margin-bottom: 0.95rem;
    }}

    .rsvp-deadline-pill {{
      display: inline-block;
      font-family: var(--font-sans);
      font-size: 0.78rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 600;
      padding: 0.45rem 1.25rem;
      border-radius: 999px;
      border: 1px solid var(--color-powder-border);
      background: var(--color-powder-pill);
      margin-bottom: 1.2rem;
    }}

    .rsvp-lead {{
      font-family: var(--font-sans);
      font-size: 0.96rem;
      color: var(--color-charcoal);
      margin: 0 auto 1.25rem;
      max-width: 520px;
      line-height: 1.65;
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
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      border-radius: 999px;
      padding: 0.38rem 1.05rem;
      margin-bottom: 1.7rem;
      font-weight: 500;
      transition: color 0.25s ease, background 0.25s ease, border-color 0.25s ease;
    }}

    .rsvp-progress-pill.is-complete {{
      color: #255D43;
      background: #E8F3ED;
      border-color: rgba(37, 93, 67, 0.3);
      font-weight: 600;
    }}

    .rsvp-cards-stack {{
      display: flex;
      flex-direction: column;
      gap: 1.15rem;
      margin-bottom: 2rem;
      text-align: left;
    }}

    .rsvp-event-card {{
      background: var(--color-card-soft);
      border: 1px solid var(--color-border-subtle);
      border-radius: 8px;
      padding: 1.55rem 1.65rem;
      transition: border-color 0.25s ease, box-shadow 0.25s ease;
    }}

    .rsvp-event-card:hover {{
      border-color: var(--color-powder-border);
      box-shadow: 0 8px 24px rgba(34, 32, 28, 0.05);
    }}

    .rsvp-card-header {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 0.75rem;
      margin-bottom: 0.75rem;
    }}

    .rsvp-title-group {{
      display: flex;
      align-items: flex-start;
      gap: 0.85rem;
    }}

    .rsvp-step-num {{
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: var(--color-powder-pill);
      border: 1px solid var(--color-powder-border);
      color: var(--color-ink);
      font-family: var(--font-sans);
      font-size: 0.82rem;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      margin-top: 0.2rem;
    }}

    .rsvp-card-day {{
      font-family: var(--font-sans);
      font-size: 0.74rem;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 600;
      margin-bottom: 0.15rem;
    }}

    .rsvp-card-title {{
      font-family: var(--font-serif);
      font-size: 1.52rem;
      font-weight: 600;
      color: var(--color-ink);
      line-height: 1.22;
      margin-bottom: 0.15rem;
    }}

    .rsvp-card-venue {{
      font-family: var(--font-sans);
      font-size: 0.85rem;
      color: var(--color-slate);
    }}

    .rsvp-opened-badge {{
      display: none;
      font-family: var(--font-sans);
      font-size: 0.72rem;
      color: #255D43;
      background: #E8F3ED;
      border: 1px solid rgba(37, 93, 67, 0.26);
      border-radius: 999px;
      padding: 0.22rem 0.7rem;
      font-weight: 600;
      white-space: nowrap;
    }}

    .rsvp-opened-badge.is-opened {{
      display: inline-flex;
      align-items: center;
    }}

    .rsvp-card-detail {{
      font-family: var(--font-sans);
      font-size: 0.9rem;
      color: var(--color-charcoal);
      line-height: 1.58;
      margin-bottom: 1.15rem;
    }}

    .rsvp-card-cta {{
      padding: 0.78rem 1.55rem;
    }}

    .rsvp-email-note {{
      padding: 1.35rem 0.75rem 0.35rem;
      border-top: 1px solid var(--color-border-subtle);
      font-family: var(--font-sans);
      font-size: 0.88rem;
      color: var(--color-slate);
      line-height: 1.7;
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

    /* Footer */
    .site-footer {{
      background: var(--color-parchment);
      border-top: 1px solid var(--color-border-subtle);
      padding: 3rem 1.5rem;
      text-align: center;
    }}

    .footer-monogram {{
      width: 60px;
      height: 52px;
      margin: 0 auto 0.9rem;
    }}

    .footer-names {{
      font-family: var(--font-inscription);
      font-size: 0.92rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      margin-bottom: 0.3rem;
    }}

    .footer-place {{
      font-family: var(--font-sans);
      font-size: 0.78rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-slate);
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
        padding: 0.6rem 1.1rem;
      }}
      .sticky-brand-text {{
        font-size: 0.8rem;
      }}
      .sticky-rsvp-pill {{
        padding: 0.45rem 1rem;
        font-size: 0.7rem;
      }}
      .stationery-band {{
        padding: 2.1rem 0.85rem;
      }}
      .saturday-stack {{
        gap: 1.9rem;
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
        margin-bottom: 1.05rem;
      }}
      .crest-in-arch {{
        margin-top: -3.5rem;
      }}
      .card-monogram-wrap {{
        width: 60px;
        margin-bottom: 0.95rem;
      }}
      .monogram-in-arch {{
        margin-top: -2.9rem;
      }}
      .glance-box {{
        padding: 1.25rem 1rem;
      }}
      .detail-row {{
        grid-template-columns: 1fr;
        gap: 0.2rem;
        padding: 0.85rem 1rem;
      }}
      .pill-btn {{
        width: 100%;
      }}
      .rsvp-event-card {{
        padding: 1.3rem 1.15rem;
      }}
      .rsvp-headline {{
        margin-top: 0.15rem;
      }}
      .spanish-steps-vignette {{
        max-width: 300px;
        margin-top: 1.85rem;
      }}
    }}

    @media (max-width: 480px) {{
      .h1-mega {{
        font-size: clamp(2.6rem, 11vw, 3.4rem);
      }}
      .hero-rsvp-link {{
        padding: 0.75rem 1.3rem;
        font-size: 0.72rem;
        letter-spacing: 0.1em;
      }}
      .script-couple-name {{
        font-size: clamp(1.75rem, 7.6vw, 2.35rem);
      }}
      .card-script-title {{
        font-size: clamp(1.85rem, 7.8vw, 2.45rem);
      }}
      .card-script-subtitle {{
        font-size: clamp(1.65rem, 6.8vw, 2.1rem);
      }}
      .rsvp-headline {{
        font-size: clamp(2.1rem, 8.6vw, 2.65rem);
      }}
      .crest-in-arch {{
        margin-top: -2.75rem;
      }}
      .monogram-in-arch {{
        margin-top: -2.35rem;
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

  <!-- Subtle Sticky Top Navigation -->
  <nav id="stickyNav" class="sticky-nav" aria-label="Wedding navigation">
    <a href="#top" class="sticky-brand">
      <span class="sticky-brand-monogram">{ed_gold_nav}</span>
      <span class="sticky-brand-text">Elia &amp; Daniel</span>
    </a>
    <a href="#rsvp" class="sticky-rsvp-pill">RSVP &rarr;</a>
  </nav>

  <!-- Fullscreen Cinematic Hero -->
  <header class="hero" id="top">
    <video autoplay loop muted playsinline preload="auto" class="hero-bg-video">
      <source src="/Elia%20wedding.mp4" type="video/mp4">
      <source src="{rel}Elia%20wedding.mp4" type="video/mp4">
    </video>
    <div class="hero-overlay"></div>

    <div class="hero-top-label">Rome, Italy</div>

    <div class="hero-content">
      <h1 class="h1-mega">Elia &amp; Daniel</h1>
      <div class="location-text">{tier['hero_dates']}</div>
      <div class="hero-date">{tier['hero_sub']}</div>
      <a href="#rsvp" class="hero-rsvp-link">RSVP by 31 January 2027 &rarr;</a>
    </div>

    <a href="#invitation" class="scroll-down">
      <span>Schedule &amp; Details</span>
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 13l5 5 5-5M7 6l5 5 5-5"/></svg>
    </a>
  </header>

  <!-- Main Stationery Suite Content -->
  <main class="page-body">

    <!-- FORMAL INVITATION LETTERHEAD + AT-A-GLANCE OVERVIEW -->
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

          <!-- Easy-to-Scan Schedule Overview -->
          <div class="glance-box">
            <div class="glance-header">
              <h2 class="glance-heading">{tier['overview_title']}</h2>
              <p class="glance-sub">{tier['overview_sub']}</p>
            </div>
            <div class="glance-list">
{overview_items_html}
            </div>
            <div class="glance-footer">
              <a href="#rsvp" class="pill-btn pill-primary">
                <span>Jump to RSVP Forms</span>
                <span aria-hidden="true">&darr;</span>
              </a>
            </div>
          </div>
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {letterhead_bot}
        </div>
      </article>
    </section>

{events_sections}    <!-- KINDLY REPLY / REGISTRATION SECTION (Matches Physical Card Reverse) -->
    <section class="stationery-band {rsvp_band_class} rsvp-band" id="rsvp">
      <article class="stationery-card card-cotton reveal-item" style="--delay: 0.05s;">
        <div class="card-botanical-top" aria-hidden="true">
          {rsvp_top}
        </div>

        <div class="card-inner">
          <h2 class="rsvp-headline">Kindly Reply</h2>
          <div class="rsvp-deadline-pill">Deadline: 31 January 2027</div>
          <p class="rsvp-lead">
            {tier['rsvp_lead']}
          </p>
{progress_html}
          <div class="rsvp-cards-stack">
{rsvp_cards_html}
          </div>

          <div class="rsvp-email-note">
            Prefer to register by email or have a question?<br>
            Write to <a href="mailto:wedding@innamorati.ch?subject=Rome%20Wedding%20RSVP" class="rsvp-email-link">wedding@innamorati.ch</a>
          </div>
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {rsvp_bot}
        </div>
      </article>
    </section>

  </main>

  <footer class="site-footer">
    <div class="footer-monogram">{ed_gold_footer}</div>
    <div class="footer-names">Elia Mercedes Innamorati &amp; Daniel Alexander Meister</div>
    <div class="footer-place">Rome &middot; April 2027</div>
  </footer>

  <script>
    const PAGE_SLUG = '{slug}';
    const PAGE_EVENT_KEYS = {event_keys_js};
    const STORAGE_KEY = 'rome_rsvp_opened_v1';

    function updateProgressUI(saved) {{
      const progressBar = document.getElementById('rsvpProgressBar');
      if (!progressBar || PAGE_EVENT_KEYS.length <= 1) return;
      const openedCount = PAGE_EVENT_KEYS.filter(k => Boolean(saved[k])).length;
      if (openedCount >= PAGE_EVENT_KEYS.length) {{
        progressBar.textContent = '✓ All ' + PAGE_EVENT_KEYS.length + ' forms opened';
        progressBar.classList.add('is-complete');
      }} else {{
        progressBar.textContent = openedCount + ' of ' + PAGE_EVENT_KEYS.length + ' forms opened';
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
      const onScroll = () => {{
        const threshold = hero.offsetHeight * 0.72;
        nav.classList.toggle('visible', window.scrollY > threshold);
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
      }}, {{ threshold: 0.06, rootMargin: '0px 0px -20px 0px' }});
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
