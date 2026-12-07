"""Shared markup helpers for the static generator."""

from engine import HERO, T, UI, cta, crumbs_html, esc, path, rel_link

CTA_TITLE = T(
    "Kapsamı birlikte ayıralım",
    "Let us separate the scope",
    "لنحدّد النطاق معًا",
    "Разберём объём вместе",
)
CTA_TEXT = T(
    "Ön değerlendirme ücretsizdir. Bir yanıt süresi vaat etmiyoruz.",
    "The preliminary assessment is free. We do not promise a response time.",
    "التقييم الأوّلي مجاني. لا نعد بمدة للرد.",
    "Предварительная оценка бесплатна. Срок ответа мы не обещаем.",
)


def L(lang, current, key):
    return esc(rel_link(current, path(lang, key)))


def finish(lang, current):
    return cta(lang, current, CTA_TITLE[lang], CTA_TEXT[lang])


def hero(page, lang, current, kicker, lede):
    return f"""<header class="page-hero"><div class="wrap">{crumbs_html(page, lang, current)}
      <p class="kicker">{esc(kicker)}</p><h1>{esc(page["h1"][lang])}</h1>
      <p class="lede">{esc(lede)}</p></div></header>"""


def aside(lang, links_html, cta_href, cta_label):
    return f"""<aside class="aside"><h2>{esc(UI["on_this"][lang])}</h2>{links_html}
      <a class="btn" href="{cta_href}">{esc(cta_label)}</a></aside>"""
