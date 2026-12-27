#!/usr/bin/env python3
"""
generate_rome_pages.py
Generates the 3 shareable Rome wedding invitation tier pages based on the
final physical invitation suite (April 16–18, 2027) and official Google Forms:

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
        'rsvp_bg_class': 'rsvp-powder-blue',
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
        'rsvp_bg_class': 'rsvp-powder-blue',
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
        'rsvp_bg_class': 'rsvp-ivory',
        'rsvp_lead': (
            "Kindly confirm your attendance and dinner preference below by "
            "<strong>31 January 2027</strong>."
        ),
    },
]

MONOGRAM_PATHS = (
    '          <path fill="url(#{grad_id})" d="M45,84.5h0c-4.2-.7-7.3-8.1-.3-17.7,6-8.2,14.7-12.6,22.1-14.1-1.7-.7-2.5-2.2-2.7-4-5.7,2.2-12.6,3.9-19.4,3.5-18.4-1.1-17.5-17.6-6.5-22v.5c-9.3,4-11,20,6.6,21,6.8.4,13.6-1.3,19.2-3.5-.1-3,1.3-6.7,3.6-9.7,4.1-5.3,11.1-9.2,14.3-7.7,4.4,2-1.7,8.9-6.2,11.9-2.3,1.6-6.3,3.8-11.2,5.8,0,2,1,3.6,3.1,4.1.6-.1,1.2-.2,1.8-.3.7,0,1.6,0,1.6.4,0,.4-1.2.5-1.8.5s-1.1,0-1.5-.1c-7.3,1.1-14.7,5.7-20.9,14.2-6.8,9.2-5.7,16-1.7,16.7.5-2.3,1.4-4.6,2.9-6.9,11.5-18.2,27.7-17,14.1-1.1-5.4,6.3-12.2,8.9-16.6,8.6-.8,3.9-.3,7.5.8,9.8l-.5.3c-1.2-2.3-1.7-6.1-.9-10.1ZM61.8,75.5c12.8-15-2.2-15.7-13.3,1.9-1.4,2.2-2.3,4.5-2.8,6.7,4.2.4,10.8-2.3,16.1-8.6ZM75.5,42.3c4-2.7,10.1-9.3,6.2-11.1-3-1.4-9.4,2.7-13.3,7.8-2.2,2.9-3.7,6.3-3.8,9,4.8-1.9,8.7-4.1,10.9-5.7Z"/>\n'
    '          <path fill="url(#{grad_id})" d="M58.1,114c-.3,0-.5-.2-.8-.2-3.2,1.6-6.5,2.5-9.8,2.5s-6.4-1.1-5.5-2.7c.7-1.3,3.2-2.3,5.9-2.3,2.6,0,5.9.9,9.2,1.9,9.2-4.9,17-15.3,21.2-21.4,4.3-6,11-15.3,18.1-21.9-3-4.2-7.8-6.9-14.4-6.8-9.7.1-18,5.5-23.4,12.1-7.1,8.7-8.8,19.1-3.6,22.1,8.6,5.1,16.4-6.5,15.4-8.9l.5-.2c1.6,4-7.9,14.4-16.1,9.5-5.5-3.3-4.4-14.3,2.9-23.2,5.4-6.6,14.6-11.9,24.4-12,6.7,0,11.6,2.7,14.8,7,4.2-3.8,8.6-6.7,12.6-7.2v.5c-4.2.6-8.2,3.4-12.2,7.3,4.9,7.1,5,18,.1,26.7-8.1,14.3-19.7,19.3-28,19.5-3.3,0-7.4-1.2-11.3-2.5ZM42.4,113.7c-.6,1.2,1.4,2,5.1,2s6.1-.9,9-2.3c-3.1-1-6.1-1.8-8.5-1.8-2.6,0-4.9.9-5.5,2.1h0ZM58.3,113.5c3.9,1.2,7.9,2.5,11.1,2.4,8.2-.2,19.3-5.2,27.2-19.3,4.8-8.5,4.9-19.1.3-26-5.8,5.9-11.3,14.3-16.6,21.8-4.2,5.9-12.7,16.1-22.3,21h.3Z"/>'
)


def monogram_svg(grad_id: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 134.6 141.7" '
        f'class="monogram-svg" aria-label="E &amp; D Monogram">\n'
        f'          <defs>\n'
        f'            <linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'              <stop offset="0%" stop-color="#9E825A" />\n'
        f'              <stop offset="35%" stop-color="#D8C29D" />\n'
        f'              <stop offset="70%" stop-color="#BFA175" />\n'
        f'              <stop offset="100%" stop-color="#8C7049" />\n'
        f'            </linearGradient>\n'
        f'          </defs>\n'
        f'{MONOGRAM_PATHS.format(grad_id=grad_id)}\n'
        f'        </svg>'
    )


def render_friday_section() -> str:
    return f"""    <!-- FRIDAY, 16 APRIL 2027: COCKTAIL RECEPTION -->
    <section class="day-spread day-ivory" id="friday">
      <div class="day-container-centered">

        <div class="venue-gold-icon reveal-item" style="--delay: 0.05s;">
          <svg viewBox="0 0 48 48" aria-hidden="true">
            <path d="M12 13L24 27L36 13H12Z"/>
            <path d="M24 27V39M16 39H32"/>
            <path d="M8 43H40" opacity="0.5"/>
          </svg>
        </div>

        <div class="day-eyebrow reveal-item" style="--delay: 0.1s;">An Evening in Rome</div>
        <h3 class="day-main-title reveal-item" style="--delay: 0.15s;">Cocktail Reception</h3>
        <div class="day-date-sub reveal-item" style="--delay: 0.2s;">Friday, 16 April 2027 &middot; 6:00 PM</div>

        <p class="day-prose reveal-item" style="--delay: 0.28s;">
          Please join us for an evening of celebration on the eve of our wedding, overlooking the Spanish Steps and the rooftops of Rome.
        </p>

        <div class="schedule-block-centered">
          <div class="schedule-entry-centered reveal-item" style="--delay: 0.34s;">
            <div class="schedule-time">6:00 PM</div>
            <div class="schedule-info">
              <h4>Terrazza Ciampini</h4>
              <div class="schedule-location">Piazza della Trinit&agrave; dei Monti, 2 &middot; Roma</div>
              <div class="schedule-links">
                <a href="https://maps.google.com/?q=Terrazza+Ciampini+Piazza+della+Trinita+dei+Monti+2+Roma" target="_blank" rel="noopener" class="inline-map-link">
                  View on Google Maps &rarr;
                </a>
                <a href="{FORMS['friday']}" target="_blank" rel="noopener" class="inline-map-link rsvp-track" data-rsvp-key="friday">
                  RSVP for Cocktail Reception &rarr;
                </a>
              </div>
            </div>
          </div>
        </div>

        <div class="attire-editorial-centered reveal-item" style="--delay: 0.4s;">
          <div class="attire-label">Attire</div>
          <div class="attire-theme-name">Elegant Cocktail Attire</div>
        </div>

      </div>
    </section>
"""


def render_saturday_section(slug: str, rel: str) -> str:
    local_guide = f"{rel}vatican-entrance.html?from={slug}"
    web_guide = f"/vatican-entrance.html?from={slug}"
    return f"""    <!-- SATURDAY, 17 APRIL 2027: NUPTIAL MASS & WEDDING CELEBRATION -->
    <section class="day-spread day-powder-blue" id="saturday">
      <div class="day-container-centered">

        <!-- Cross / Basilica Emblem -->
        <div class="venue-gold-icon reveal-item" style="--delay: 0.05s;">
          <svg viewBox="0 0 48 48" aria-hidden="true">
            <path d="M24 6V10M16 20C16 14.5 19.5 10 24 10C28.5 10 32 14.5 32 20M12 24H36M14 24V40M20 24V40M28 24V40M34 24V40M10 40H38"/>
            <path d="M12 20H36"/>
          </svg>
        </div>

        <div class="day-eyebrow reveal-item" style="--delay: 0.1s;">Saturday, 17 April 2027</div>
        <h3 class="day-main-title reveal-item" style="--delay: 0.15s;">The Nuptial Mass</h3>
        <div class="day-date-sub reveal-item" style="--delay: 0.2s;">3:30 PM &middot; Cappella del Coro &middot; St Peter's Basilica, Vatican City</div>

        <p class="day-prose reveal-item" style="--delay: 0.26s;">
          The Nuptial Mass will be celebrated by His Eminence Cardinal Fernando V&eacute;rgez Alzaga.
        </p>

        <!-- Arrival at St Peter's Basilica Card (matching physical invitation reverse) -->
        <div class="vatican-arrival-card reveal-item" style="--delay: 0.32s;">
          <div class="vatican-card-kicker">Arrival at St Peter's Basilica</div>

          <div class="vatican-map-frame">
            <img
              src="/assets/images/vatican_arrival_map.jpg"
              onerror="this.onerror=null;this.src='{rel}assets/images/vatican_arrival_map.jpg';"
              alt="Arrival Map for Ingresso del Petriano at St Peter's Basilica, Vatican City"
              class="vatican-map-img"
            >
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
                <div class="step-detail">Piazza del Sant'Uffizio, 00193 Rome, Italy &middot; Vatican City Entrance</div>
              </div>
            </div>
            <div class="vatican-step">
              <span class="step-dot" aria-hidden="true"></span>
              <div>
                <div class="step-title">Choir Chapel (Cappella del Coro)</div>
                <div class="step-detail">Hosts will guide you to the chapel &middot; Ceremony at 3:30 PM</div>
              </div>
            </div>
          </div>

          <div class="schedule-links" style="margin-top: 1.5rem;">
            <a href="{web_guide}" onclick="this.href=location.protocol==='file:'?'{local_guide}':'{web_guide}'" class="inline-map-link">
              Full Vatican Arrival Guide &rarr;
            </a>
            <a href="https://www.google.com/maps/search/?api=1&amp;query=41.9011,12.4561" target="_blank" rel="noopener" class="inline-map-link">
              Open Ingresso del Petriano Pin &rarr;
            </a>
          </div>
        </div>

        <!-- Evening Celebration Stationery Card (Powder Blue Accent matching Villa Aurelia card) -->
        <div class="celebration-subcard reveal-item" style="--delay: 0.38s;">
          <div class="day-eyebrow" style="margin-bottom: 1.35rem;">Following the Ceremony</div>
          <h3 class="day-main-title">The Wedding Celebration</h3>
          <p class="celebration-tagline">An evening of celebration, dinner and dancing</p>

          <div class="schedule-time" style="margin-top: 1.4rem;">Saturday, 17 April 2027 &middot; 5:30 PM</div>
          <h4 class="celebration-venue">Villa Aurelia</h4>
          <div class="schedule-location">Largo di Porta San Pancrazio, 1 &middot; Roma</div>

          <p class="shuttle-note">
            Private transportation will be provided from the Vatican following the ceremony.
          </p>

          <div class="schedule-links" style="margin-top: 1.35rem;">
            <a href="https://maps.google.com/?q=Villa+Aurelia+Largo+di+Porta+San+Pancrazio+1+Roma" target="_blank" rel="noopener" class="inline-map-link">
              Villa Aurelia on Google Maps &rarr;
            </a>
            <a href="{FORMS['saturday']}" target="_blank" rel="noopener" class="inline-map-link rsvp-track" data-rsvp-key="saturday">
              RSVP &amp; Select Dinner Meal &rarr;
            </a>
          </div>
        </div>

        <!-- Formal Attire (exact wording from physical Vatican card) -->
        <div class="attire-editorial-centered reveal-item" style="--delay: 0.44s;">
          <div class="attire-label">Dress Code</div>
          <div class="attire-theme-name">Formal Attire</div>
          <p class="attire-summary-text">
            <strong>Ladies:</strong> Elegant formal dresses, with shoulders and knees covered, in keeping with the Vatican's dress code.<br>
            <strong>Gentlemen:</strong> Dark suits.
          </p>
        </div>

      </div>
    </section>
"""


def render_sunday_section(rel: str) -> str:
    return f"""    <!-- SUNDAY, 18 APRIL 2027: A ROMAN FAREWELL -->
    <section class="day-spread day-ivory" id="sunday">
      <div class="day-container-centered">

        <div class="venue-gold-icon reveal-item" style="--delay: 0.05s;">
          <svg viewBox="0 0 48 48" aria-hidden="true">
            <path d="M14 38V22C14 18 18 14 24 14C30 14 34 18 34 22V38M24 8V14M10 38H38M18 24H30M24 24V32"/>
            <circle cx="24" cy="32" r="2"/>
            <path d="M8 42H40"/>
          </svg>
        </div>

        <div class="day-eyebrow reveal-item" style="--delay: 0.1s;">Farewell Lunch</div>
        <h3 class="day-main-title reveal-item" style="--delay: 0.15s;">A Roman Farewell</h3>
        <div class="day-date-sub reveal-item" style="--delay: 0.2s;">Sunday, 18 April 2027 &middot; 12:30 PM</div>

        <p class="day-prose reveal-item" style="--delay: 0.28s;">
          Please join us for a farewell lunch as we bring our wedding celebrations to a close.
        </p>

        <div class="schedule-block-centered">
          <div class="schedule-entry-centered reveal-item" style="--delay: 0.34s;">
            <div class="schedule-time">12:30 PM</div>
            <div class="schedule-info">
              <h4>Hotel Hassler Roma</h4>
              <div class="schedule-location">Panoramic Terrace, Seventh Floor &middot; Piazza della Trinit&agrave; dei Monti, 6 &middot; Roma</div>
              <div class="schedule-links">
                <a href="https://maps.google.com/?q=Hotel+Hassler+Roma+Piazza+della+Trinita+dei+Monti+6" target="_blank" rel="noopener" class="inline-map-link">
                  View on Google Maps &rarr;
                </a>
                <a href="{FORMS['sunday']}" target="_blank" rel="noopener" class="inline-map-link rsvp-track" data-rsvp-key="sunday">
                  RSVP for Farewell Lunch &rarr;
                </a>
              </div>
            </div>
          </div>
        </div>

        <div class="attire-editorial-centered reveal-item" style="--delay: 0.4s;">
          <div class="attire-label">Attire</div>
          <div class="attire-theme-name">Elegant Daytime Attire</div>
          <p class="attire-summary-text">
            Jackets requested for gentlemen.
          </p>
        </div>

        <figure class="spanish-steps-vignette reveal-item" style="--delay: 0.46s;">
          <img
            src="/assets/images/spanish_steps_illustration.png"
            onerror="this.onerror=null;this.src='{rel}assets/images/spanish_steps_illustration.png';"
            alt="Architectural illustration of the Spanish Steps and Trinit&agrave; dei Monti, Rome"
            decoding="async"
          >
        </figure>

      </div>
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
        delay = 0.28 + (idx - 1) * 0.08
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

    events_sections = ''
    if has_friday:
        events_sections += render_friday_section()
    events_sections += render_saturday_section(slug, rel)
    if has_sunday:
        events_sections += render_sunday_section(rel)

    rsvp_cards_html, event_keys = render_rsvp_cards(has_friday, has_sunday)
    total_events = len(event_keys)
    event_keys_js = '[' + ', '.join(f"'{k}'" for k in event_keys) + ']'

    progress_html = ''
    if total_events > 1:
        progress_html = (
            f'        <div id="rsvpProgressBar" class="rsvp-progress-pill reveal-item" '
            f'style="--delay: 0.24s;" aria-live="polite">0 of {total_events} forms opened</div>\n'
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
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500&family=Great+Vibes&family=Inter:wght@200;300;400;500;600&display=swap" rel="stylesheet">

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
      --font-serif: 'Cormorant Garamond', Georgia, serif;
      --font-script: 'Mozart Script Thin', 'Great Vibes', cursive;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;

      /* Palette harmonizing the Rome site with the physical invitation suite */
      --color-white: #FFFFFF;
      --color-ivory: #F9F7F2;
      --color-card-ivory: #FDFCF9;
      --color-powder-blue: #E6EEEC;
      --color-powder-blue-soft: #EEF4F2;
      --color-powder-blue-border: rgba(132, 152, 148, 0.28);
      --color-dark: #1E1D1B;
      --color-charcoal: #32302E;
      --color-slate: #646866;
      --color-gold: #B29463;
      --color-gold-light: #C6AC80;
      --color-gold-hover: #96794B;
      --color-gold-tint: rgba(178, 148, 99, 0.10);
      --color-hairline: rgba(178, 148, 99, 0.34);
      --color-border-subtle: #E6E1D7;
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
      background-color: var(--color-ivory);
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
    .day-main-title,
    .rsvp-headline {{
      font-family: var(--font-script);
      font-weight: normal;
      font-variant-ligatures: none;
      font-feature-settings: "liga" 0, "dlig" 0;
      overflow: visible;
    }}

    /* =========================================
       LUXURY E&D MONOGRAM PRELOADER
       ========================================= */
    .site-preloader {{
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      height: 100svh;
      background-color: var(--color-ivory);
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
      width: 92px;
      height: 92px;
      display: flex;
      align-items: center;
      justify-content: center;
      animation: monogramEntrance 1s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}

    .monogram-svg {{
      width: 100%;
      height: 100%;
      filter: drop-shadow(0 4px 16px rgba(178, 148, 99, 0.32));
    }}

    @keyframes monogramEntrance {{
      0% {{ opacity: 0; transform: scale(0.8); filter: blur(8px); }}
      100% {{ opacity: 1; transform: scale(1); filter: blur(0); }}
    }}

    /* =========================================
       STICKY SUBTLE TOP BAR (Appears after hero)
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
      padding: 0.75rem 2rem;
      background: rgba(249, 247, 242, 0.92);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--color-hairline);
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
      color: var(--color-dark);
    }}

    .sticky-brand-monogram {{
      width: 30px;
      height: 30px;
      display: inline-flex;
    }}

    .sticky-brand-text {{
      font-family: var(--font-serif);
      font-size: 1.05rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-dark);
    }}

    .sticky-rsvp-btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      background: var(--color-gold);
      color: #FFFFFF;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      font-weight: 500;
      padding: 0.62rem 1.35rem;
      transition: background 0.25s ease, transform 0.2s ease;
    }}

    .sticky-rsvp-btn:hover {{
      background: var(--color-gold-hover);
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
      background-color: #26231F;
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
      background: radial-gradient(circle at center, rgba(16, 15, 13, 0.28) 0%, rgba(16, 15, 13, 0.64) 100%);
      z-index: 2;
    }}

    .hero-top-label {{
      position: absolute;
      top: 2.2rem;
      left: 0;
      right: 0;
      z-index: 10;
      font-family: var(--font-sans);
      font-size: 0.74rem;
      letter-spacing: 0.32em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.86);
      font-weight: 300;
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
      font-family: var(--font-sans);
      font-size: 0.85rem;
      letter-spacing: 0.3em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.94);
      margin-bottom: 0.45rem;
      font-weight: 300;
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
      background: rgba(178, 148, 99, 0.88);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      border: 1px solid rgba(255, 255, 255, 0.42);
      color: #FFFFFF;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.74rem;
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
       FORMAL INVITATION LETTERHEAD (Matches Card)
       ========================================= */
    .page-body {{
      position: relative;
      z-index: 20;
      background-color: var(--color-ivory);
    }}

    .welcome-editorial {{
      padding: 7.5rem 2rem 6.5rem;
      max-width: 820px;
      margin: 0 auto;
      text-align: center;
    }}

    .letterhead-cross {{
      width: 24px;
      height: 30px;
      margin: 0 auto 1.5rem;
      color: var(--color-gold);
    }}

    .blessing-line {{
      font-family: var(--font-serif);
      font-size: 0.92rem;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: var(--color-slate);
      margin-bottom: 1.8rem;
    }}

    .parents-block {{
      font-family: var(--font-serif);
      font-size: 1.05rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      line-height: 1.9;
      margin-bottom: 1.6rem;
    }}

    .parents-conjunction {{
      display: block;
      font-size: 0.78rem;
      letter-spacing: 0.26em;
      color: var(--color-slate);
      margin: 0.25rem 0;
    }}

    .honour-line {{
      font-family: var(--font-serif);
      font-size: 0.92rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-slate);
      line-height: 1.85;
      margin-bottom: 1.5rem;
    }}

    .script-couple-name {{
      font-size: clamp(2.4rem, 5.2vw, 3.6rem);
      line-height: 1.38;
      color: var(--color-gold);
      padding: 0.22em 0.5rem 0.12em;
      display: block;
    }}

    .couple-and {{
      font-family: var(--font-serif);
      font-size: 0.88rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--color-slate);
      display: block;
      margin: 0.1rem 0;
    }}

    .blessing-closing {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.18rem;
      line-height: 1.8;
      color: var(--color-slate);
      max-width: 540px;
      margin: 1.8rem auto 0;
    }}

    .letterhead-rule {{
      width: 52px;
      height: 1px;
      background: var(--color-gold);
      opacity: 0.45;
      margin: 2.2rem auto 2rem;
    }}

    .welcome-text {{
      font-family: var(--font-serif);
      font-size: clamp(1.22rem, 1.9vw, 1.42rem);
      line-height: 1.95;
      color: var(--color-charcoal);
      font-weight: 400;
      margin: 0 auto;
      max-width: 680px;
    }}

    .editorial-divider {{
      width: 1px;
      height: 64px;
      background: var(--color-gold);
      opacity: 0.45;
      margin: 3.6rem auto 0;
      transform: scaleY(0);
      transform-origin: top;
      transition: transform 1.2s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .editorial-divider.is-visible {{
      transform: scaleY(1);
    }}

    /* =========================================
       EVENT SECTIONS (Ivory & Soft Powder Blue)
       ========================================= */
    .day-spread {{
      padding: 6.5rem 1.75rem;
      position: relative;
      border-top: 1px solid var(--color-border-subtle);
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .day-ivory {{
      background-color: var(--color-ivory);
    }}

    .day-powder-blue {{
      background: linear-gradient(180deg, #EAF1F0 0%, #E3ECEA 55%, #EAF1F0 100%);
      border-top-color: var(--color-powder-blue-border);
    }}

    .day-container-centered {{
      max-width: 780px;
      width: 100%;
      margin: 0 auto;
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
    }}

    .venue-gold-icon {{
      width: 38px;
      height: 38px;
      margin-bottom: 1.2rem;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .venue-gold-icon svg {{
      width: 100%;
      height: 100%;
      stroke: var(--color-gold);
      stroke-width: 1.2;
      fill: none;
      stroke-linecap: round;
      stroke-linejoin: round;
    }}

    .day-eyebrow {{
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--color-gold);
      font-weight: 500;
      margin-bottom: 1.35rem;
    }}

    .day-main-title {{
      font-size: clamp(2.1rem, 4.2vw, 3.2rem);
      line-height: 1.38;
      color: var(--color-dark);
      padding: 0.24em 0.85rem 0.14em;
      margin-bottom: 0.9rem;
    }}

    .day-date-sub {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.32rem;
      color: var(--color-slate);
      margin-bottom: 1.8rem;
    }}

    .day-prose {{
      font-family: var(--font-serif);
      font-size: 1.25rem;
      line-height: 1.9;
      color: var(--color-charcoal);
      font-weight: 400;
      margin-bottom: 2.4rem;
      max-width: 640px;
    }}

    .schedule-block-centered {{
      border-top: 1px solid var(--color-hairline);
      padding-top: 2rem;
      margin-bottom: 2.2rem;
      display: flex;
      flex-direction: column;
      gap: 1.8rem;
      width: 100%;
    }}

    .schedule-entry-centered {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}

    .schedule-time {{
      font-family: var(--font-sans);
      font-size: 0.78rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--color-gold);
      font-weight: 600;
      margin-bottom: 0.45rem;
    }}

    .schedule-info h4,
    .celebration-venue {{
      font-family: var(--font-serif);
      font-size: 1.65rem;
      font-weight: 500;
      color: var(--color-dark);
      margin-bottom: 0.3rem;
    }}

    .schedule-location {{
      font-family: var(--font-sans);
      font-size: 0.86rem;
      color: var(--color-slate);
      letter-spacing: 0.02em;
      margin-bottom: 0.5rem;
    }}

    .schedule-links {{
      display: flex;
      justify-content: center;
      gap: 1.4rem;
      margin-top: 1rem;
      flex-wrap: wrap;
    }}

    .inline-map-link {{
      font-family: var(--font-sans);
      font-size: 0.73rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--color-gold-hover);
      text-decoration: none;
      font-weight: 600;
      border-bottom: 1px solid rgba(178, 148, 99, 0.45);
      padding-bottom: 0.2rem;
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
      transition: color 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
    }}

    .inline-map-link:hover {{
      color: var(--color-dark);
      border-bottom-color: var(--color-dark);
      transform: translateX(2px);
    }}

    /* =========================================
       VATICAN ARRIVAL MAP CARD (Physical Card)
       ========================================= */
    .vatican-arrival-card {{
      width: 100%;
      background: var(--color-card-ivory);
      border: 1px solid var(--color-hairline);
      padding: 2.5rem 2.2rem;
      margin: 0.5rem 0 2.5rem;
      box-shadow: 0 12px 36px rgba(30, 29, 27, 0.05);
    }}

    .vatican-card-kicker {{
      font-family: var(--font-serif);
      font-size: 1.45rem;
      font-style: italic;
      color: var(--color-gold-hover);
      margin-bottom: 1.35rem;
    }}

    .vatican-map-frame {{
      width: 100%;
      max-width: 660px;
      margin: 0 auto 1.65rem;
      padding: 0.65rem;
      background: #FFFFFF;
      border: 1px solid rgba(178, 148, 99, 0.26);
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
      gap: 0.25rem;
      background: var(--color-powder-blue-soft);
      border: 1px solid var(--color-powder-blue-border);
      padding: 0.95rem 1.75rem;
      margin-bottom: 1.7rem;
      max-width: 100%;
    }}

    .vatican-cutoff-banner strong {{
      font-family: var(--font-sans);
      font-size: 0.8rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-dark);
      font-weight: 600;
    }}

    .vatican-cutoff-banner span {{
      font-family: var(--font-serif);
      font-size: 1.08rem;
      color: var(--color-slate);
    }}

    .vatican-steps {{
      max-width: 520px;
      margin: 0 auto;
      text-align: left;
      display: flex;
      flex-direction: column;
      gap: 1.15rem;
      border-left: 1px solid var(--color-hairline);
      padding-left: 1.35rem;
    }}

    .vatican-step {{
      display: flex;
      align-items: flex-start;
      gap: 0.85rem;
      position: relative;
    }}

    .step-dot {{
      position: absolute;
      left: -1.67rem;
      top: 0.45rem;
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--color-gold);
    }}

    .step-title {{
      font-family: var(--font-sans);
      font-size: 0.82rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-dark);
      font-weight: 600;
      margin-bottom: 0.2rem;
    }}

    .gold-star {{
      color: var(--color-gold);
      font-size: 0.95rem;
    }}

    .step-note {{
      font-weight: 400;
      color: var(--color-slate);
      text-transform: none;
      letter-spacing: 0.04em;
    }}

    .step-detail {{
      font-family: var(--font-serif);
      font-size: 1.08rem;
      color: var(--color-charcoal);
      line-height: 1.55;
    }}

    /* =========================================
       VILLA AURELIA CELEBRATION SUBCARD
       ========================================= */
    .celebration-subcard {{
      width: 100%;
      background: rgba(255, 255, 255, 0.62);
      border: 1px solid var(--color-hairline);
      padding: 2.8rem 2.2rem;
      margin-bottom: 2.4rem;
    }}

    .celebration-tagline {{
      font-family: var(--font-serif);
      font-style: italic;
      font-size: 1.25rem;
      color: var(--color-slate);
    }}

    .shuttle-note {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      color: var(--color-charcoal);
      margin: 1rem auto 0;
      max-width: 520px;
      padding: 0.75rem 1.25rem;
      background: var(--color-ivory);
      border: 1px solid var(--color-border-subtle);
    }}

    /* =========================================
       ATTIRE SECTION & SPANISH STEPS VIGNETTE
       ========================================= */
    .attire-editorial-centered {{
      border-top: 1px solid var(--color-hairline);
      padding-top: 2rem;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 0.55rem;
      width: 100%;
    }}

    .attire-label {{
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.26em;
      text-transform: uppercase;
      color: var(--color-gold);
      font-weight: 600;
    }}

    .attire-theme-name {{
      font-family: var(--font-serif);
      font-size: 1.55rem;
      font-weight: 500;
      color: var(--color-dark);
    }}

    .attire-summary-text {{
      font-family: var(--font-serif);
      font-size: 1.14rem;
      line-height: 1.8;
      color: var(--color-charcoal);
      max-width: 580px;
    }}

    .spanish-steps-vignette {{
      width: 100%;
      max-width: 440px;
      margin: 3.1rem auto 0;
      opacity: 0.92;
    }}

    .spanish-steps-vignette img {{
      width: 100%;
      height: auto;
      display: block;
    }}

    /* =========================================
       KINDLY REPLY / RSVP REGISTRATION SECTION
       ========================================= */
    .rsvp-editorial-section {{
      scroll-margin-top: 4.5rem;
      padding: 7rem 1.75rem 6rem;
      border-top: 1px solid var(--color-border-subtle);
    }}

    .rsvp-powder-blue {{
      background: linear-gradient(180deg, #EAF1F0 0%, #E3ECEA 100%);
      border-top-color: var(--color-powder-blue-border);
    }}

    .rsvp-ivory {{
      background-color: var(--color-ivory);
    }}

    .rsvp-container {{
      max-width: 740px;
      margin: 0 auto;
      text-align: center;
    }}

    .rsvp-headline {{
      font-size: clamp(2.6rem, 4.8vw, 3.6rem);
      line-height: 1.35;
      color: var(--color-gold);
      padding: 0.2em 0.6rem 0.1em;
      margin-bottom: 1.25rem;
    }}

    .rsvp-deadline-pill {{
      display: inline-block;
      font-family: var(--font-sans);
      font-size: 0.75rem;
      letter-spacing: 0.26em;
      text-transform: uppercase;
      color: var(--color-dark);
      font-weight: 600;
      padding: 0.5rem 1.4rem;
      border: 1px solid var(--color-gold);
      background: rgba(255, 255, 255, 0.72);
      margin-bottom: 1.4rem;
    }}

    .rsvp-lead {{
      font-family: var(--font-serif);
      font-size: 1.25rem;
      color: var(--color-charcoal);
      margin: 0 auto 1.6rem;
      max-width: 580px;
      line-height: 1.75;
    }}

    .rsvp-progress-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-slate);
      background: rgba(255, 255, 255, 0.68);
      border: 1px solid var(--color-hairline);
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
      gap: 1.5rem;
      margin-bottom: 2.8rem;
      text-align: left;
    }}

    .rsvp-event-card {{
      background: var(--color-card-ivory);
      border: 1px solid var(--color-hairline);
      padding: 2rem 2.2rem;
      box-shadow: 0 8px 28px rgba(30, 29, 27, 0.045);
      transition: border-color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
    }}

    .rsvp-event-card:hover {{
      border-color: var(--color-gold);
      transform: translateY(-2px);
      box-shadow: 0 12px 34px rgba(30, 29, 27, 0.07);
    }}

    .rsvp-card-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      flex-wrap: wrap;
      margin-bottom: 0.55rem;
    }}

    .rsvp-card-kicker {{
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-gold-hover);
      font-weight: 600;
    }}

    .rsvp-opened-badge {{
      display: none;
      font-family: var(--font-sans);
      font-size: 0.7rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #2E6B4F;
      background: #E8F3ED;
      border: 1px solid rgba(46, 107, 79, 0.25);
      padding: 0.2rem 0.65rem;
      font-weight: 600;
    }}

    .rsvp-opened-badge.is-opened {{
      display: inline-flex;
      align-items: center;
    }}

    .rsvp-card-title {{
      font-family: var(--font-serif);
      font-size: 1.65rem;
      font-weight: 500;
      color: var(--color-dark);
      margin-bottom: 0.25rem;
      line-height: 1.3;
    }}

    .rsvp-card-venue {{
      font-family: var(--font-sans);
      font-size: 0.85rem;
      color: var(--color-slate);
      margin-bottom: 0.85rem;
    }}

    .rsvp-card-detail {{
      font-family: var(--font-serif);
      font-size: 1.08rem;
      color: var(--color-charcoal);
      line-height: 1.6;
      margin-bottom: 1.45rem;
    }}

    .stationery-rsvp-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.7rem;
      background: var(--color-gold);
      color: #FFFFFF;
      border: 1px solid var(--color-gold);
      padding: 0.95rem 2rem;
      text-decoration: none;
      font-family: var(--font-sans);
      font-size: 0.75rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      font-weight: 600;
      transition: background 0.25s ease, border-color 0.25s ease, transform 0.2s ease;
    }}

    .stationery-rsvp-btn:hover {{
      background: var(--color-gold-hover);
      border-color: var(--color-gold-hover);
      transform: translateY(-1px);
    }}

    .stationery-rsvp-btn .btn-arrow {{
      transition: transform 0.2s ease;
    }}

    .stationery-rsvp-btn:hover .btn-arrow {{
      transform: translateX(3px);
    }}

    /* Email fallback box */
    .rsvp-email-note {{
      padding: 1.75rem 1.5rem;
      border-top: 1px solid var(--color-hairline);
      border-bottom: 1px solid var(--color-hairline);
      font-family: var(--font-serif);
      font-size: 1.15rem;
      color: var(--color-charcoal);
      line-height: 1.75;
    }}

    .rsvp-email-link {{
      color: var(--color-gold-hover);
      font-family: var(--font-sans);
      font-size: 0.85rem;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      font-weight: 600;
      text-decoration: none;
      border-bottom: 1px solid var(--color-gold);
      padding-bottom: 0.15rem;
      transition: color 0.2s ease, border-color 0.2s ease;
    }}

    .rsvp-email-link:hover {{
      color: var(--color-dark);
      border-bottom-color: var(--color-dark);
    }}

    /* Footer */
    .site-footer {{
      background: var(--color-ivory);
      border-top: 1px solid var(--color-border-subtle);
      padding: 3.2rem 1.5rem;
      text-align: center;
    }}

    .footer-monogram {{
      width: 54px;
      height: 54px;
      margin: 0 auto 0.9rem;
      opacity: 0.9;
    }}

    .footer-names {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--color-charcoal);
      margin-bottom: 0.3rem;
    }}

    .footer-place {{
      font-family: var(--font-sans);
      font-size: 0.72rem;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: var(--color-slate);
    }}

    /* =========================================
       SCROLL REVEALS
       ========================================= */
    .reveal-item {{
      opacity: 0;
      transform: translateY(24px);
      transition: opacity 0.95s cubic-bezier(0.16, 1, 0.3, 1),
                  transform 0.95s cubic-bezier(0.16, 1, 0.3, 1);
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
        font-size: 0.92rem;
      }}
      .sticky-rsvp-btn {{
        padding: 0.55rem 1rem;
        font-size: 0.68rem;
        letter-spacing: 0.16em;
      }}
      .welcome-editorial {{
        padding: 5.2rem 1.4rem 4.2rem;
      }}
      .day-spread {{
        padding: 4.5rem 1.25rem;
      }}
      .vatican-arrival-card,
      .celebration-subcard {{
        padding: 1.85rem 1.25rem;
      }}
      .rsvp-editorial-section {{
        padding: 5rem 1.25rem 4.5rem;
      }}
      .rsvp-event-card {{
        padding: 1.6rem 1.35rem;
      }}
      .stationery-rsvp-btn {{
        width: 100%;
      }}
      .schedule-links {{
        gap: 1rem;
      }}
      .spanish-steps-vignette {{
        max-width: 340px;
        margin-top: 2.4rem;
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
      .day-main-title {{
        font-size: clamp(1.85rem, 7.6vw, 2.4rem);
      }}
      .rsvp-headline {{
        font-size: clamp(2.1rem, 8.5vw, 2.65rem);
      }}
    }}
  </style>
</head>
<body>

  <!-- Luxury E&D Monogram Preloader -->
  <div id="sitePreloader" class="site-preloader" aria-hidden="true">
    <div class="preloader-monogram-box">
      {monogram_svg('goldGradPreloader')}
    </div>
  </div>

  <!-- Subtle Sticky Top Navigation -->
  <nav id="stickyNav" class="sticky-nav" aria-label="Wedding navigation">
    <a href="#top" class="sticky-brand">
      <span class="sticky-brand-monogram">{monogram_svg('goldGradNav')}</span>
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

  <!-- Main Editorial Content -->
  <main class="page-body">

    <!-- Formal Invitation Letterhead (Matching the Physical St Peter's Card) -->
    <section class="welcome-editorial" id="invitation">
      <div class="letterhead-cross reveal-item" style="--delay: 0.05s;" aria-hidden="true">
        <svg viewBox="0 0 24 30" fill="none" stroke="currentColor" stroke-width="1.3">
          <path d="M12 2V28M5 10H19"/>
        </svg>
      </div>

      <p class="blessing-line reveal-item" style="--delay: 0.1s;">With the blessing of God</p>

      <div class="parents-block reveal-item" style="--delay: 0.16s;">
        Fausto and Maria Innamorati
        <span class="parents-conjunction">together with</span>
        Stefan and Rosita Meister
      </div>

      <p class="honour-line reveal-item" style="--delay: 0.22s;">
        Request the honour of your presence<br>
        at the marriage of their children
      </p>

      <div class="reveal-item" style="--delay: 0.28s;">
        <span class="script-couple-name">Elia Mercedes Innamorati</span>
        <span class="couple-and">and</span>
        <span class="script-couple-name">Daniel Alexander Meister</span>
      </div>

      <p class="blessing-closing reveal-item" style="--delay: 0.34s;">
        Your presence and prayers will be a cherished blessing as they begin their married life together.
      </p>

      <div class="letterhead-rule reveal-item" style="--delay: 0.38s;" aria-hidden="true"></div>

      <p class="welcome-text reveal-item" style="--delay: 0.42s;">
        {tier['welcome_note']}
      </p>

      <div class="editorial-divider reveal-item" style="--delay: 0.46s;"></div>
    </section>

{events_sections}    <!-- KINDLY REPLY / REGISTRATION SECTION -->
    <section class="rsvp-editorial-section {tier['rsvp_bg_class']}" id="rsvp">
      <div class="rsvp-container">
        <h2 class="rsvp-headline reveal-item" style="--delay: 0.08s;">Kindly Reply</h2>
        <div class="rsvp-deadline-pill reveal-item" style="--delay: 0.14s;">By 31 January 2027</div>
        <p class="rsvp-lead reveal-item" style="--delay: 0.2s;">
          {tier['rsvp_lead']}
        </p>
{progress_html}
        <div class="rsvp-cards-stack">
{rsvp_cards_html}
        </div>

        <div class="rsvp-email-note reveal-item" style="--delay: 0.48s;">
          Or email <a href="mailto:wedding@innamorati.ch?subject=Rome%20Wedding%20RSVP" class="rsvp-email-link">wedding@innamorati.ch</a><br>
          to register or for any questions.
        </div>
      </div>
    </section>

  </main>

  <footer class="site-footer">
    <div class="footer-monogram">{monogram_svg('goldGradFooter')}</div>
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
      const reveals = document.querySelectorAll('.reveal-item, .editorial-divider');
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
      }}, {{ threshold: 0.08, rootMargin: '0px 0px -24px 0px' }});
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
