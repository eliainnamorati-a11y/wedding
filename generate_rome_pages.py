#!/usr/bin/env python3
"""
generate_rome_pages.py
Generates the 3 shareable Rome wedding invitation tier pages designed directly
from the original physical invitation stationery suite (April 16–18, 2027)
and linked to the 3 official RSVP Google Forms:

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
        'welcome_note': (
            "We are overjoyed to celebrate our wedding weekend in Rome with you &mdash; "
            "from our Friday cocktail reception at Terrazza Ciampini, to our Nuptial Mass "
            "in St Peter's Basilica and evening celebration at Villa Aurelia, to our Sunday "
            "farewell lunch overlooking the Spanish Steps."
        ),
        'has_friday': True,
        'has_sunday': True,
        'rsvp_lead': (
            "Kindly complete the short reply form for each celebration below by "
            "<strong>31 January 2027</strong> so we can confirm your attendance and dinner preference."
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
        'welcome_note': (
            "We are overjoyed to celebrate our wedding in Rome with you &mdash; "
            "from our Nuptial Mass in the Cappella del Coro of St Peter's Basilica "
            "and evening celebration at Villa Aurelia, to our Sunday farewell lunch "
            "overlooking the Spanish Steps at Hotel Hassler Roma."
        ),
        'has_friday': False,
        'has_sunday': True,
        'rsvp_lead': (
            "Kindly complete the short reply form for each celebration below by "
            "<strong>31 January 2027</strong> so we can confirm your attendance and dinner preference."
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
        'welcome_note': (
            "We are overjoyed to celebrate our wedding day in Rome with you &mdash; "
            "joining us for our Nuptial Mass in the Cappella del Coro of St Peter's Basilica, "
            "followed by an evening of celebration, dinner and dancing at Villa Aurelia."
        ),
        'has_friday': False,
        'has_sunday': False,
        'rsvp_lead': (
            "Kindly confirm your attendance and dinner preference below by "
            "<strong>31 January 2027</strong>."
        ),
    },
]


def img_tag(path_from_root: str, rel: str, alt: str, css_class: str = '', version: str = '2') -> str:
    cls = f' class="{css_class}"' if css_class else ''
    web_src = f'/{path_from_root}?v={version}'
    local_src = f'{rel}{path_from_root}?v={version}'
    return (
        f'<img src="{web_src}" '
        f'onerror="this.onerror=null;this.src=\'{local_src}\';" '
        f'alt="{alt}"{cls}>'
    )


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

          <div class="card-eyebrow">An Evening in Rome</div>
          <h3 class="card-script-title">Cocktail Reception</h3>

          <p class="card-inscription-lead">
            Please join us<br>
            for an evening of celebration<br>
            on the eve of our wedding
          </p>

          <div class="card-date-block">
            <div class="card-date-main">Friday, 16 April 2027</div>
            <div class="card-time-sub">At 6:00 PM</div>
          </div>

          <div class="card-venue-block">
            <h4 class="card-venue-gold">Terrazza Ciampini</h4>
            <div class="card-address">
              Piazza della Trinit&agrave; dei Monti, 2<br>
              Roma
            </div>
          </div>

          <div class="card-attire-block">
            <div class="card-attire-line">Elegant Cocktail Attire</div>
          </div>

          <div class="schedule-links">
            <a href="https://maps.google.com/?q=Terrazza+Ciampini+Piazza+della+Trinita+dei+Monti+2+Roma" target="_blank" rel="noopener" class="inline-map-link">
              View on Google Maps &rarr;
            </a>
            <a href="{FORMS['friday']}" target="_blank" rel="noopener" class="inline-map-link rsvp-track" data-rsvp-key="friday">
              RSVP for Cocktail Reception &rarr;
            </a>
          </div>
        </div>

        <div class="card-botanical-bottom" aria-hidden="true">
          {bot_arch}
        </div>
      </article>
    </section>
"""


def render_saturday_section(slug: str, rel: str) -> str:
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

            <div class="card-eyebrow">Saturday, 17 April 2027 &middot; At 3:30 PM</div>
            <h3 class="card-script-title">The Nuptial Mass</h3>

            <div class="card-venue-block" style="margin-top: 0.35rem;">
              <h4 class="card-venue-gold">Cappella del Coro</h4>
              <div class="card-address">St Peter's Basilica, Vatican City</div>
            </div>

            <p class="card-inscription-note">
              The Nuptial Mass will be celebrated by<br>
              His Eminence Cardinal Fernando V&eacute;rgez Alzaga.
            </p>

            <div class="card-gold-hairline" aria-hidden="true"></div>

            <!-- Reverse of St Peter's Physical Card: Arrival Map & Instructions -->
            <div class="vatican-arrival-block">
              <h4 class="card-script-subtitle">Arrival at St Peter's Basilica</h4>

              <div class="vatican-map-frame">
                {vat_map}
              </div>

              <div class="vatican-cutoff-banner">
                <strong>Please arrive by 3:00 PM</strong>
                <span>Late entry is not possible for Vatican security reasons.</span>
              </div>

              <div class="vatican-steps">
                <div class="vatican-step">
                  <span class="step-dot" aria-hidden="true"></span>
                  <div>
                    <div class="step-title">Ingresso del Petriano <span class="gold-star">&starf;</span> <span class="step-note">(on the map)</span></div>
                    <div class="step-detail">Piazza del Sant'Uffizio &middot; 00193 Rome, Italy &middot; Vatican City Entrance</div>
                  </div>
                </div>
                <div class="vatican-step">
                  <span class="step-dot" aria-hidden="true"></span>
                  <div>
                    <div class="step-title">Choir Chapel</div>
                    <div class="step-detail">Hosts will guide you to the chapel &middot; Ceremony at 3:30 PM</div>
                  </div>
                </div>
              </div>

              <div class="schedule-links" style="margin-top: 1.55rem;">
                <a href="{web_guide}" onclick="this.href=location.protocol==='file:'?'{local_guide}':'{web_guide}'" class="inline-map-link">
                  Full Vatican Arrival Guide &rarr;
                </a>
                <a href="https://www.google.com/maps/search/?api=1&amp;query=41.9011,12.4561" target="_blank" rel="noopener" class="inline-map-link">
                  Open Ingresso del Petriano Pin &rarr;
                </a>
              </div>
            </div>

            <div class="card-gold-hairline" aria-hidden="true"></div>

            <div class="card-attire-block">
              <div class="card-eyebrow" style="margin-bottom: 0.55rem;">Formal Attire</div>
              <p class="card-attire-detail">
                <strong>Ladies:</strong> Elegant formal dresses, with shoulders and knees covered, in keeping with the Vatican's dress code.<br>
                <strong>Gentlemen:</strong> Dark suits.
              </p>
            </div>
          </div>

          <div class="card-botanical-bottom" aria-hidden="true">
            {vat_bot}
          </div>
        </article>

        <!-- CARD 3: THE WEDDING CELEBRATION AT VILLA AURELIA (Exact Powder-Blue Cardstock #E1E8E8) -->
        <article class="stationery-card card-villa-blue reveal-item" style="--delay: 0.12s;">
          <div class="card-botanical-top" aria-hidden="true">
            {villa_top}
          </div>

          <div class="card-inner">
            <div class="card-monogram-wrap monogram-in-arch">
              {ed_gold}
            </div>

            <h3 class="card-script-title">The Wedding Celebration</h3>
            <p class="card-inscription-lead" style="margin-bottom: 1.7rem;">
              An evening of celebration, dinner and dancing
            </p>

            <div class="card-date-block">
              <div class="card-date-main">Saturday, 17 April 2027</div>
              <div class="card-time-sub">At 5:30 PM</div>
            </div>

            <div class="card-venue-block">
              <h4 class="card-venue-gold">Villa Aurelia</h4>
              <div class="card-address">
                Largo di Porta San Pancrazio, 1<br>
                Roma
              </div>
            </div>

            <p class="shuttle-note">
              Private transportation will be provided from the Vatican following the ceremony.
            </p>

            <div class="schedule-links">
              <a href="https://maps.google.com/?q=Villa+Aurelia+Largo+di+Porta+San+Pancrazio+1+Roma" target="_blank" rel="noopener" class="inline-map-link">
                Villa Aurelia on Google Maps &rarr;
              </a>
              <a href="{FORMS['saturday']}" target="_blank" rel="noopener" class="inline-map-link rsvp-track" data-rsvp-key="saturday">
                RSVP &amp; Select Dinner Meal &rarr;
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


def render_sunday_section(rel: str) -> str:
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

          <h3 class="card-script-title">A Roman Farewell</h3>

          <p class="card-inscription-lead">
            Please join us for a farewell lunch<br>
            as we bring our wedding celebrations to a close.
          </p>

          <div class="card-date-block">
            <div class="card-date-main">Sunday, 18 April 2027</div>
            <div class="card-time-sub">At 12:30 PM</div>
          </div>

          <div class="card-venue-block">
            <h4 class="card-venue-gold">Hotel Hassler Roma</h4>
            <div class="card-address">
              Panoramic Terrace, Seventh Floor<br>
              Piazza della Trinit&agrave; dei Monti, 6<br>
              Roma
            </div>
          </div>

          <div class="card-attire-block">
            <div class="card-attire-line">Elegant Daytime Attire</div>
            <div class="card-attire-sub">Jackets requested for gentlemen</div>
          </div>

          <div class="schedule-links">
            <a href="https://maps.google.com/?q=Hotel+Hassler+Roma+Piazza+della+Trinita+dei+Monti+6" target="_blank" rel="noopener" class="inline-map-link">
              View on Google Maps &rarr;
            </a>
            <a href="{FORMS['sunday']}" target="_blank" rel="noopener" class="inline-map-link rsvp-track" data-rsvp-key="sunday">
              RSVP for Farewell Lunch &rarr;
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
            'date': 'Friday, 16 April 2027 &middot; 6:00 PM',
            'title': 'Cocktail Reception',
            'venue': 'Terrazza Ciampini &middot; Piazza della Trinit&agrave; dei Monti, 2, Roma',
            'detail': 'Confirm attendance &amp; any dietary requirements or allergies.',
            'cta': 'RSVP for Cocktail Reception',
            'url': FORMS['friday'],
        })
    events.append({
        'key': 'saturday',
        'date': 'Saturday, 17 April 2027 &middot; 3:30 PM &amp; 5:30 PM',
        'title': 'Church Ceremony &amp; Wedding Celebration',
        'venue': "St Peter's Basilica (arrive by 3:00 PM) &amp; Villa Aurelia, Roma",
        'detail': (
            "Confirm attendance for both St Peter's Basilica &amp; Villa Aurelia, "
            "plus dinner meal choice (Meat, Fish, or Vegetarian) and dietary notes."
        ),
        'cta': 'RSVP for Ceremony &amp; Celebration',
        'url': FORMS['saturday'],
    })
    if has_sunday:
        events.append({
            'key': 'sunday',
            'date': 'Sunday, 18 April 2027 &middot; 12:30 PM',
            'title': 'A Roman Farewell &middot; Farewell Lunch',
            'venue': 'Hotel Hassler Roma &middot; Panoramic Terrace, Seventh Floor, Roma',
            'detail': 'Confirm attendance &amp; any dietary requirements or allergies.',
            'cta': 'RSVP for Farewell Lunch',
            'url': FORMS['sunday'],
        })

    total = len(events)
    cards_html = []
    for idx, ev in enumerate(events, 1):
        delay = 0.16 + (idx - 1) * 0.08
        kicker = f"Event {idx} of {total} &middot; {ev['date']}" if total > 1 else ev['date']
        cards_html.append(f"""          <div class="rsvp-event-card reveal-item" data-card-key="{ev['key']}" style="--delay: {delay:.2f}s;">
            <div class="rsvp-card-top">
              <div class="rsvp-card-kicker">{kicker}</div>
              <span class="rsvp-opened-badge" data-badge-key="{ev['key']}" aria-live="polite">&#10003; Form Opened</span>
            </div>
            <h3 class="rsvp-card-title">{ev['title']}</h3>
            <div class="rsvp-card-venue">{ev['venue']}</div>
            <p class="rsvp-card-detail">{ev['detail']}</p>
            <a href="{ev['url']}" target="_blank" rel="noopener" class="stationery-rsvp-btn rsvp-track" data-rsvp-key="{ev['key']}">
              <span>{ev['cta']}</span>
              <span class="btn-arrow" aria-hidden="true">&rarr;</span>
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

    events_sections = ''
    if has_friday:
        events_sections += render_friday_section(rel)
    events_sections += render_saturday_section(slug, rel)
    if has_sunday:
        events_sections += render_sunday_section(rel)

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
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500&family=Great+Vibes&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">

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
      /* Typography faithful to the physical invitation suite (Trajan/Cinzel + Mozart Script) */
      --font-inscription: 'Cinzel', 'Cormorant Garamond', Georgia, serif;
      --font-serif: 'Cormorant Garamond', Georgia, serif;
      --font-script: 'Mozart Script Thin', 'Great Vibes', cursive;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;

      /* Exact palette sampled from the physical invitation PDF */
      --color-cotton: #FFFFFF;
      --color-parchment: #F6F4EF;
      --color-card-soft: #FCFBF8;
      --color-villa-blue: #E1E8E8;
      --color-powder-mist: #EDF2F2;
      --color-powder-accent: #E6EFEF;
      --color-powder-border: rgba(152, 173, 174, 0.42);
      --color-gold: #AD976E;
      --color-gold-deep: #8D764C;
      --color-gold-hover: #7B653E;
      --color-gold-hairline: rgba(173, 151, 110, 0.34);
      --color-slate: #5E6669;
      --color-charcoal: #363A3B;
      --color-ink: #242627;
      --color-border-subtle: #E5E0D6;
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
      line-height: 1.7;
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
      transition: opacity 0.8s cubic-bezier(0.16, 1, 0.3, 1),
                  transform 0.8s cubic-bezier(0.16, 1, 0.3, 1),
                  visibility 0.8s ease;
    }}

    .site-preloader.loaded {{
      opacity: 0;
      transform: scale(1.04);
      visibility: hidden;
      pointer-events: none;
    }}

    .preloader-monogram-box {{
      width: 96px;
      height: 96px;
      display: flex;
      align-items: center;
      justify-content: center;
      animation: monogramEntrance 1s cubic-bezier(0.16, 1, 0.3, 1) forwards;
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
       STICKY SUBTLE TOP BAR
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
      padding: 0.7rem 2rem;
      background: rgba(255, 255, 255, 0.93);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--color-gold-hairline);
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
      gap: 0.7rem;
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
      font-size: 0.92rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-ink);
    }}

    .sticky-rsvp-btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      background: var(--color-gold);
      color: #FFFFFF;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.71rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      font-weight: 500;
      padding: 0.62rem 1.35rem;
      transition: background 0.25s ease, transform 0.2s ease;
    }}

    .sticky-rsvp-btn:hover {{
      background: var(--color-gold-deep);
      transform: translateY(-1px);
    }}

    /* =========================================
       FULLSCREEN CINEMATIC VIDEO HERO
       ========================================= */
    .hero {{
      position: relative;
      width: 100%;
      height: 100vh;
      height: 100svh;
      min-height: 640px;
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
      background: radial-gradient(circle at center, rgba(16, 15, 13, 0.26) 0%, rgba(16, 15, 13, 0.64) 100%);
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
      margin: 0 0 0.45rem;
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
      margin-bottom: 2rem;
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 0.8s forwards;
    }}

    .hero-rsvp-cta {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      max-width: calc(100vw - 2.5rem);
      text-align: center;
      padding: 0.9rem 2rem;
      background: rgba(173, 151, 110, 0.88);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      border: 1px solid rgba(255, 255, 255, 0.44);
      color: #FFFFFF;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.73rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      font-weight: 500;
      transition: background 0.3s ease, transform 0.25s ease, border-color 0.3s ease;
      opacity: 0;
      animation: luxuryFadeUp 1.5s cubic-bezier(0.16, 1, 0.3, 1) 1.05s forwards;
    }}

    .hero-rsvp-cta:hover {{
      background: var(--color-gold);
      border-color: rgba(255, 255, 255, 0.85);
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
      font-weight: 300;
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
       FINE STATIONERY SUITE CARDS & BANDS
       ========================================= */
    .page-body {{
      position: relative;
      z-index: 20;
    }}

    .stationery-band {{
      padding: 4.2rem 1.5rem;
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
      gap: 3.2rem;
      max-width: 780px;
      margin: 0 auto;
    }}

    .stationery-card {{
      position: relative;
      max-width: 780px;
      width: 100%;
      margin: 0 auto;
      text-align: center;
      border-radius: 3px;
      box-shadow: 0 20px 55px rgba(34, 32, 28, 0.065), 0 2px 10px rgba(34, 32, 28, 0.03);
      overflow: hidden;
    }}

    .card-cotton {{
      background-color: var(--color-cotton);
      border: 1px solid rgba(173, 151, 110, 0.24);
    }}

    /* Exact Villa Aurelia Physical Cardstock (#E1E8E8) */
    .card-villa-blue {{
      background-color: var(--color-villa-blue);
      border: 1px solid rgba(132, 156, 158, 0.36);
    }}

    /* Delicate double-frame inner letterpress border */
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

    /* Authentic Botanical Arches Extracted Directly from Original PDF */
    .card-botanical-top {{
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 680px;
      margin: 0 auto;
      padding: 1.55rem 1.4rem 0;
      pointer-events: none;
    }}

    .card-botanical-bottom {{
      position: relative;
      z-index: 3;
      width: 100%;
      max-width: 680px;
      margin: 0 auto;
      padding: 0 1.4rem 1.55rem;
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
      padding: 0.4rem 3.2rem 2.2rem;
      max-width: 660px;
      margin: 0 auto;
    }}

    /* Original Ornate Gold Cross & ED Crest Placement */
    .card-cross-wrap {{
      width: 24px;
      margin: -2.4rem auto 1.35rem;
    }}

    .vatican-cross-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .card-crest-wrap {{
      width: 196px;
      max-width: 52%;
      margin: 0 auto 1.5rem;
    }}

    .crest-in-arch {{
      margin-top: -6.4rem;
    }}

    .ed-crest-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .card-monogram-wrap {{
      width: 78px;
      margin: 0 auto 1.4rem;
    }}

    .monogram-in-arch {{
      margin-top: -5.2rem;
    }}

    .ed-monogram-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    /* =========================================
       STATIONERY TYPOGRAPHY (Trajan/Cinzel + Gold Mozart Script)
       ========================================= */
    .card-eyebrow {{
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: var(--color-slate);
      margin-bottom: 1.25rem;
    }}

    .blessing-line {{
      font-family: var(--font-inscription);
      font-size: 0.82rem;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: var(--color-gold);
      margin-bottom: 1.7rem;
    }}

    .parents-block {{
      font-family: var(--font-inscription);
      font-size: 0.94rem;
      letter-spacing: 0.17em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 1.95;
      margin-bottom: 1.6rem;
    }}

    .parents-conjunction {{
      display: block;
      font-size: 0.72rem;
      letter-spacing: 0.24em;
      color: var(--color-slate);
      margin: 0.18rem 0;
      opacity: 0.88;
    }}

    .honour-line {{
      font-family: var(--font-inscription);
      font-size: 0.8rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 1.95;
      margin-bottom: 1.5rem;
    }}

    .script-couple-name {{
      font-size: clamp(2.15rem, 4.6vw, 3.25rem);
      line-height: 1.4;
      color: var(--color-gold);
      padding: 0.22em 0.6rem 0.12em;
      display: block;
    }}

    .couple-and {{
      font-family: var(--font-inscription);
      font-size: 0.82rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--color-slate);
      display: block;
      margin: 0.15rem 0;
    }}

    .blessing-closing {{
      font-family: var(--font-inscription);
      font-size: 0.77rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      line-height: 2;
      color: var(--color-gold);
      max-width: 500px;
      margin: 1.85rem auto 0;
    }}

    .card-gold-hairline {{
      width: 68px;
      height: 1px;
      background: var(--color-gold);
      opacity: 0.42;
      margin: 2.2rem auto;
    }}

    .welcome-text {{
      font-family: var(--font-serif);
      font-size: clamp(1.18rem, 1.8vw, 1.34rem);
      line-height: 1.88;
      color: var(--color-charcoal);
      font-weight: 400;
      margin: 0 auto;
      max-width: 560px;
    }}

    .card-script-title {{
      font-size: clamp(2.25rem, 4.6vw, 3.35rem);
      line-height: 1.38;
      color: var(--color-gold);
      padding: 0.24em 0.75rem 0.14em;
      margin-bottom: 0.95rem;
    }}

    .card-script-subtitle {{
      font-size: clamp(1.85rem, 3.8vw, 2.6rem);
      line-height: 1.4;
      color: var(--color-gold);
      padding: 0.2em 0.6rem 0.12em;
      margin-bottom: 1.35rem;
    }}

    .card-inscription-lead {{
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.19em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 2;
      margin-bottom: 1.9rem;
    }}

    .card-inscription-note {{
      font-family: var(--font-inscription);
      font-size: 0.76rem;
      letter-spacing: 0.17em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 2;
      margin-top: 1.35rem;
    }}

    .card-date-block {{
      margin-bottom: 1.65rem;
    }}

    .card-date-main {{
      font-family: var(--font-inscription);
      font-size: 1.04rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      font-weight: 500;
      margin-bottom: 0.28rem;
    }}

    .card-time-sub {{
      font-family: var(--font-inscription);
      font-size: 0.9rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-slate);
    }}

    .card-venue-block {{
      margin-bottom: 1.7rem;
    }}

    .card-venue-gold {{
      font-family: var(--font-inscription);
      font-size: 1.15rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 600;
      margin-bottom: 0.45rem;
    }}

    .card-address {{
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 1.9;
    }}

    .card-attire-block {{
      margin-bottom: 1.75rem;
    }}

    .card-attire-line {{
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 500;
      margin-bottom: 0.35rem;
    }}

    .card-attire-sub {{
      font-family: var(--font-inscription);
      font-size: 0.74rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-slate);
    }}

    .card-attire-detail {{
      font-family: var(--font-serif);
      font-size: 1.14rem;
      line-height: 1.8;
      color: var(--color-charcoal);
      max-width: 520px;
      margin: 0 auto;
    }}

    .shuttle-note {{
      font-family: var(--font-inscription);
      font-size: 0.74rem;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 1.9;
      margin: 0 auto 1.8rem;
      max-width: 480px;
      padding: 0.85rem 1.25rem;
      background: rgba(255, 255, 255, 0.55);
      border: 1px solid rgba(136, 158, 160, 0.3);
    }}

    .schedule-links {{
      display: flex;
      justify-content: center;
      gap: 1.45rem;
      margin-top: 0.6rem;
      flex-wrap: wrap;
    }}

    .inline-map-link {{
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      text-decoration: none;
      font-weight: 600;
      border-bottom: 1px solid rgba(141, 118, 76, 0.45);
      padding-bottom: 0.2rem;
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
      transition: color 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
    }}

    .inline-map-link:hover {{
      color: var(--color-ink);
      border-bottom-color: var(--color-ink);
      transform: translateX(2px);
    }}

    /* =========================================
       VATICAN ARRIVAL MAP & STEPS (Inside Card 2)
       ========================================= */
    .vatican-arrival-block {{
      margin: 0.25rem 0;
    }}

    .vatican-map-frame {{
      width: 100%;
      max-width: 580px;
      margin: 0 auto 1.65rem;
      padding: 0.65rem;
      background: #FFFFFF;
      border: 1px solid rgba(173, 151, 110, 0.24);
    }}

    .vatican-map-img {{
      width: 100%;
      height: auto;
      display: block;
    }}

    .vatican-cutoff-banner {{
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      gap: 0.28rem;
      background: var(--color-powder-accent);
      border: 1px solid var(--color-powder-border);
      padding: 0.95rem 1.8rem;
      margin-bottom: 1.8rem;
      max-width: 100%;
    }}

    .vatican-cutoff-banner strong {{
      font-family: var(--font-inscription);
      font-size: 0.82rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 600;
    }}

    .vatican-cutoff-banner span {{
      font-family: var(--font-inscription);
      font-size: 0.72rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-slate);
    }}

    .vatican-steps {{
      max-width: 490px;
      margin: 0 auto;
      text-align: left;
      display: flex;
      flex-direction: column;
      gap: 1.2rem;
      border-left: 1px solid var(--color-gold-hairline);
      padding-left: 1.35rem;
    }}

    .vatican-step {{
      display: flex;
      align-items: flex-start;
      position: relative;
    }}

    .step-dot {{
      position: absolute;
      left: -1.67rem;
      top: 0.42rem;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--color-slate);
    }}

    .step-title {{
      font-family: var(--font-inscription);
      font-size: 0.79rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 600;
      margin-bottom: 0.2rem;
    }}

    .gold-star {{
      color: var(--color-gold);
      font-size: 0.92rem;
    }}

    .step-note {{
      font-weight: 400;
      color: var(--color-slate);
    }}

    .step-detail {{
      font-family: var(--font-serif);
      font-size: 1.08rem;
      color: var(--color-charcoal);
      line-height: 1.55;
    }}

    /* =========================================
       SPANISH STEPS ARCHITECTURAL VIGNETTE (Card 1)
       ========================================= */
    .spanish-steps-vignette {{
      width: 100%;
      max-width: 430px;
      margin: 2.6rem auto 0.2rem;
    }}

    .spanish-steps-img {{
      width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    /* =========================================
       KINDLY REPLY / RSVP BACK-OF-CARD SECTION
       ========================================= */
    .rsvp-band {{
      scroll-margin-top: 4.5rem;
    }}

    .rsvp-headline {{
      font-size: clamp(2.6rem, 5vw, 3.6rem);
      line-height: 1.35;
      color: var(--color-gold);
      padding: 0.2em 0.6rem 0.1em;
      margin-top: 0.25rem;
      margin-bottom: 1.15rem;
    }}

    .rsvp-deadline-pill {{
      display: inline-block;
      font-family: var(--font-inscription);
      font-size: 0.78rem;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: var(--color-ink);
      font-weight: 600;
      padding: 0.52rem 1.45rem;
      border: 1px solid var(--color-gold);
      background: var(--color-card-soft);
      margin-bottom: 1.45rem;
    }}

    .rsvp-lead {{
      font-family: var(--font-serif);
      font-size: 1.22rem;
      color: var(--color-charcoal);
      margin: 0 auto 1.5rem;
      max-width: 540px;
      line-height: 1.75;
    }}

    .rsvp-progress-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      font-family: var(--font-sans);
      font-size: 0.71rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-slate);
      background: var(--color-parchment);
      border: 1px solid var(--color-gold-hairline);
      padding: 0.42rem 1.15rem;
      margin-bottom: 2rem;
      font-weight: 500;
      transition: color 0.25s ease, background 0.25s ease, border-color 0.25s ease;
    }}

    .rsvp-progress-pill.is-complete {{
      color: #2E6B4F;
      background: #E8F3ED;
      border-color: rgba(46, 107, 79, 0.32);
      font-weight: 600;
    }}

    .rsvp-cards-stack {{
      display: flex;
      flex-direction: column;
      gap: 1.35rem;
      margin-bottom: 2.3rem;
      text-align: left;
    }}

    .rsvp-event-card {{
      background: var(--color-card-soft);
      border: 1px solid var(--color-gold-hairline);
      padding: 1.85rem 2rem;
      transition: border-color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
    }}

    .rsvp-event-card:hover {{
      border-color: var(--color-gold);
      transform: translateY(-2px);
      box-shadow: 0 10px 28px rgba(34, 32, 28, 0.06);
    }}

    .rsvp-card-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      flex-wrap: wrap;
      margin-bottom: 0.5rem;
    }}

    .rsvp-card-kicker {{
      font-family: var(--font-inscription);
      font-size: 0.72rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
      font-weight: 600;
    }}

    .rsvp-opened-badge {{
      display: none;
      font-family: var(--font-sans);
      font-size: 0.68rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #2E6B4F;
      background: #E8F3ED;
      border: 1px solid rgba(46, 107, 79, 0.25);
      padding: 0.2rem 0.62rem;
      font-weight: 600;
    }}

    .rsvp-opened-badge.is-opened {{
      display: inline-flex;
      align-items: center;
    }}

    .rsvp-card-title {{
      font-family: var(--font-serif);
      font-size: 1.58rem;
      font-weight: 500;
      color: var(--color-ink);
      margin-bottom: 0.22rem;
      line-height: 1.3;
    }}

    .rsvp-card-venue {{
      font-family: var(--font-sans);
      font-size: 0.84rem;
      color: var(--color-slate);
      margin-bottom: 0.8rem;
    }}

    .rsvp-card-detail {{
      font-family: var(--font-serif);
      font-size: 1.07rem;
      color: var(--color-charcoal);
      line-height: 1.6;
      margin-bottom: 1.35rem;
    }}

    .stationery-rsvp-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.7rem;
      background: var(--color-gold);
      color: #FFFFFF;
      border: 1px solid var(--color-gold);
      padding: 0.92rem 1.9rem;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.74rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      font-weight: 600;
      transition: background 0.25s ease, border-color 0.25s ease, transform 0.2s ease;
    }}

    .stationery-rsvp-btn:hover {{
      background: var(--color-gold-deep);
      border-color: var(--color-gold-deep);
      transform: translateY(-1px);
    }}

    .stationery-rsvp-btn .btn-arrow {{
      transition: transform 0.2s ease;
    }}

    .stationery-rsvp-btn:hover .btn-arrow {{
      transform: translateX(3px);
    }}

    /* Email fallback box matching physical card wording */
    .rsvp-email-note {{
      padding: 1.45rem 1rem 0.5rem;
      border-top: 1px solid var(--color-gold-hairline);
      font-family: var(--font-inscription);
      font-size: 0.76rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 2;
    }}

    .rsvp-email-link {{
      color: var(--color-gold-deep);
      font-weight: 600;
      text-decoration: none;
      border-bottom: 1px solid var(--color-gold);
      padding-bottom: 0.12rem;
      transition: color 0.2s ease, border-color 0.2s ease;
    }}

    .rsvp-email-link:hover {{
      color: var(--color-ink);
      border-bottom-color: var(--color-ink);
    }}

    /* Footer */
    .site-footer {{
      background: var(--color-parchment);
      border-top: 1px solid var(--color-border-subtle);
      padding: 3.2rem 1.5rem;
      text-align: center;
    }}

    .footer-monogram {{
      width: 62px;
      height: 54px;
      margin: 0 auto 0.95rem;
    }}

    .footer-names {{
      font-family: var(--font-inscription);
      font-size: 0.94rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      margin-bottom: 0.35rem;
    }}

    .footer-place {{
      font-family: var(--font-inscription);
      font-size: 0.72rem;
      letter-spacing: 0.26em;
      text-transform: uppercase;
      color: var(--color-gold-deep);
    }}

    /* =========================================
       SCROLL REVEALS
       ========================================= */
    .reveal-item {{
      opacity: 0;
      transform: translateY(22px);
      transition: opacity 0.9s cubic-bezier(0.16, 1, 0.3, 1),
                  transform 0.9s cubic-bezier(0.16, 1, 0.3, 1);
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
        font-size: 0.82rem;
      }}
      .sticky-rsvp-btn {{
        padding: 0.52rem 0.95rem;
        font-size: 0.66rem;
        letter-spacing: 0.15em;
      }}
      .stationery-band {{
        padding: 2.6rem 0.9rem;
      }}
      .saturday-stack {{
        gap: 2.2rem;
      }}
      .stationery-card::before {{
        inset: 8px;
      }}
      .card-botanical-top {{
        padding: 1.05rem 0.85rem 0;
      }}
      .card-botanical-bottom {{
        padding: 0 0.85rem 1.05rem;
      }}
      .card-inner {{
        padding: 0.35rem 1.45rem 1.75rem;
      }}
      .card-cross-wrap {{
        width: 20px;
        margin: -1.5rem auto 1rem;
      }}
      .card-crest-wrap {{
        width: 152px;
        margin-bottom: 1.2rem;
      }}
      .crest-in-arch {{
        margin-top: -3.6rem;
      }}
      .card-monogram-wrap {{
        width: 62px;
        margin-bottom: 1.1rem;
      }}
      .monogram-in-arch {{
        margin-top: -3rem;
      }}
      .rsvp-headline {{
        margin-top: 0.15rem;
      }}
      .rsvp-event-card {{
        padding: 1.45rem 1.25rem;
      }}
      .stationery-rsvp-btn {{
        width: 100%;
      }}
      .schedule-links {{
        gap: 1rem;
      }}
      .spanish-steps-vignette {{
        max-width: 310px;
        margin-top: 2.1rem;
      }}
    }}

    @media (max-width: 480px) {{
      .h1-mega {{
        font-size: clamp(2.6rem, 11vw, 3.4rem);
      }}
      .hero-rsvp-cta {{
        padding: 0.8rem 1.25rem;
        font-size: 0.66rem;
        letter-spacing: 0.14em;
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
        margin-top: -2.8rem;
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
    <a href="#rsvp" class="sticky-rsvp-btn">Kindly Reply</a>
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
      <a href="#rsvp" class="hero-rsvp-cta">Kindly Reply by 31 January 2027 &rarr;</a>
    </div>

    <a href="#invitation" class="scroll-down">
      <span>Invitation &amp; Details</span>
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 13l5 5 5-5M7 6l5 5 5-5"/></svg>
    </a>
  </header>

  <!-- Main Stationery Suite Content -->
  <main class="page-body">

    <!-- FORMAL INVITATION LETTERHEAD (Matches Physical St Peter's Card Front) -->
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
            Request the honour of your presence<br>
            at the marriage of their children
          </p>

          <div>
            <span class="script-couple-name">Elia Mercedes Innamorati</span>
            <span class="couple-and">and</span>
            <span class="script-couple-name">Daniel Alexander Meister</span>
          </div>

          <p class="blessing-closing">
            Your presence and prayers<br>
            will be a cherished blessing<br>
            as they begin their married life together.
          </p>

          <div class="card-gold-hairline" aria-hidden="true"></div>

          <p class="welcome-text">
            {tier['welcome_note']}
          </p>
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
          <div class="rsvp-deadline-pill">By 31 January 2027</div>
          <p class="rsvp-lead">
            {tier['rsvp_lead']}
          </p>
{progress_html}
          <div class="rsvp-cards-stack">
{rsvp_cards_html}
          </div>

          <div class="rsvp-email-note">
            Or email <a href="mailto:wedding@innamorati.ch?subject=Rome%20Wedding%20RSVP" class="rsvp-email-link">wedding@innamorati.ch</a><br>
            to register or for any questions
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
