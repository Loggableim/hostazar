"""Shared HTML fragments for hostazar generators (AdSense, performance, consent)."""

# Publisher ID verified against the current ads.txt.
ADSENSE_CLIENT_ID = 'ca-pub-9094916118868532'

# Real AdSense slot IDs (account dominikrnr@gmail.com, created 2026-12-27).
# Site approval is pending ("Wird vorbereitet"); slots stay inert until the
# consent manager loads the AdSense script after explicit consent.
SLOT_ID_IN_ARTICLE = '8409066803'   # hostazar-inarticle (In-Article, fluid)
SLOT_ID_MID_CONTENT = '5782903467'  # hostazar-midcontent (Display, responsive)
SLOT_ID_END_ARTICLE = '8550656701'  # hostazar-endarticle (Display, responsive)
SLOT_ID_HOME_DISPLAY = '7315476989'  # hostazar-home-display (Display, responsive)

ADSENSE_LOADER_SCRIPT = (
    '  <script data-hz-src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='
    + ADSENSE_CLIENT_ID
    + '" crossorigin="anonymous"></script>\n'
)

CONSENT_CSS = '  <link rel="stylesheet" href="/css/consent-banner.css">\n'

BODY_SCRIPTS = (
    '<script src="/data/script.js" defer></script>\n'
    '<script src="/js/consent-manager.js" defer></script>\n'
)


def ad_slot_responsive(label='Anzeige', slot_id=SLOT_ID_MID_CONTENT):
    """Reserved ad area with fixed min-height to limit CLS."""
    return (
        '\n<!-- AdSense slot (reserved space) -->\n'
        '<div class="ad-slot ad-slot--responsive" role="complementary" aria-label="Werbung">\n'
        '  <span class="ad-slot-label">' + label + '</span>\n'
        '  <ins class="adsbygoogle"\n'
        '       style="display:block"\n'
        '       data-ad-client="' + ADSENSE_CLIENT_ID + '"\n'
        '       data-ad-slot="' + slot_id + '"\n'
        '       data-ad-format="auto"\n'
        '       data-full-width-responsive="true"></ins>\n'
        '</div>\n'
    )


def ad_slot_in_article():
    """In-Article slot, placed after the intro (never above the H1)."""
    return (
        '\n<!-- AdSense slot (reserved space) -->\n'
        '<div class="ad-slot ad-slot--responsive" role="complementary" aria-label="Werbung">\n'
        '  <span class="ad-slot-label">Anzeige</span>\n'
        '  <ins class="adsbygoogle"\n'
        '       style="display:block; text-align:center;"\n'
        '       data-ad-layout="in-article"\n'
        '       data-ad-format="fluid"\n'
        '       data-ad-client="' + ADSENSE_CLIENT_ID + '"\n'
        '       data-ad-slot="' + SLOT_ID_IN_ARTICLE + '"></ins>\n'
        '</div>\n'
    )


def ad_slot_mid_article():
    return ad_slot_responsive('Anzeige — Artikelmitte', SLOT_ID_MID_CONTENT)


def ad_slot_end_article():
    return ad_slot_responsive('Anzeige — Ende des Artikels', SLOT_ID_END_ARTICLE)


def ad_slot_home_display():
    """Single display slot for homepage / category pages (below the lists)."""
    return ad_slot_responsive('Anzeige', SLOT_ID_HOME_DISPLAY)
