"""Shared markup helpers for the static generator."""

from engine import T, UI, cta, crumbs_html, esc, path, prefix, rel_link

CTA_TITLE = T(
    "Tesisiniz İçin Doğru Atık Yönetimi Yol Haritasını Oluşturalım",
    "Build the Right Waste Management Roadmap for Your Facility",
    "لنصمّم خارطة الطريق المناسبة لإدارة النفايات في منشأتكم",
    "Построим дорожную карту управления отходами для вашего объекта",
)
CTA_TEXT = T(
    "Mevcut atık akışınızı, mevzuat yükümlülüklerinizi ve teknik ihtiyaçlarınızı uzman ekibimizle birlikte değerlendirelim.",
    "Evaluate your current waste streams, regulatory obligations and technical requirements together with our specialist team.",
    "لنقّم معًا تدفّقات النفايات الحالية والتزاماتكم النظامية واحتياجاتكم الفنية مع فريقنا المختص.",
    "Оцените текущие потоки отходов, нормативные обязательства и технические задачи вместе с нашей командой.",
)

WIDTHS = (640, 1280, 1920)

PHOTO_ALT = {
    "sort": T("Geri dönüşüm hattında ayrıştırılan ambalajlar", "Packaging sorted on a recycling line", "تغليف يُفرز على خط إعادة التدوير", "Упаковка на линии сортировки"),
    "bales": T("Geri kazanım tesisinde balyalanmış karton", "Baled cardboard at a recovery facility", "كرتون مكبوس في منشأة استرجاع", "Кипы картона на установке переработки"),
    "plant": T("Üretim hattında çalışan mühendis", "An engineer on a production line", "مهندسة على خط إنتاج", "Инженер на производственной линии"),
    "facility": T("Modern atık yönetimi ve geri kazanım tesisi yerleşkesi", "Modern waste management and recovery facility campus", "مجمع حديث لإدارة النفايات والاسترجاع", "Современный комплекс управления и переработки отходов"),
    "city": T("Yeşil dokusu olan kent silüeti", "A city skyline with trees", "أفق مدينة مع أشجار", "Городской силуэт с деревьями"),
    "industry": T("Endüstriyel tesis ve boru hatları", "Industrial plant and pipework", "منشأة صناعية وخطوط أنابيب", "Промышленная установка и трубопроводы"),
    "construction": T("İnşaat şantiyesi", "A construction site", "موقع بناء", "Строительная площадка"),
    "hospital": T("Hastane koridoru", "A hospital corridor", "ممر مستشفى", "Коридор больницы"),
    "hotel": T("Otel binası", "A hotel building", "مبنى فندق", "Здание отеля"),
    "campus": T("Üniversite yerleşkesi", "A university campus", "حرم جامعي", "Университетский кампус"),
    "residential": T("Konut blokları", "Residential blocks", "مبانٍ سكنية", "Жилые дома"),
    "office": T("Ofis kuleleri", "Office towers", "أبراج مكاتب", "Офисные башни"),
    "truck": T("Atık toplama aracı", "A waste collection vehicle", "مركبة جمع نفايات", "Мусоровоз"),
}

PAGE_PHOTO = {
    "spec": "sort",
    "consult": "facility",
    "impl": "industry",
    "erp": "plant",
    "sectors": "city",
    "esg": "city",
    "about": "facility",
    "contact": "city",
    "assess": "city",
    "faq": "sort",
    "lists": "sort",
    "trust": "city",
    "tool_check": "facility",
    "tool_cal": "facility",
    "guide": "sort",
}

SECTOR_PHOTO = {
    "sanayi": "industry",
    "otel": "hotel",
    "hastane": "hospital",
    "okul": "campus",
    "site": "residential",
    "belediye": "city",
    "santiye": "construction",
    "avm": "office",
}


def L(lang, current, key):
    return esc(rel_link(current, path(lang, key)))


def finish(lang, current):
    return cta(lang, current, CTA_TITLE[lang], CTA_TEXT[lang])


def picture(current, name, alt, sizes="100vw", eager=False, low_priority=False):
    pre = prefix(current)
    def srcset(ext):
        return ", ".join(f"{pre}assets/img/photos/{name}-{w}.{ext} {w}w" for w in WIDTHS)
    if eager:
        priority = 'fetchpriority="high"'
    elif low_priority:
        priority = 'fetchpriority="low" loading="lazy"'
    else:
        priority = 'loading="lazy"'
    return (
        f'<picture>'
        f'<source type="image/avif" srcset="{srcset("avif")}" sizes="{esc(sizes)}">'
        f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{esc(sizes)}">'
        f'<img src="{pre}assets/img/photos/{name}-1280.webp" alt="{esc(alt)}" width="1280" height="720" decoding="async" {priority}>'
        f'</picture>'
    )


def hero(page, lang, current, kicker, lede):
    key = page["key"]
    photo = "sort" if str(key).startswith("guide") else PAGE_PHOTO.get(key, "sort")
    alt = PHOTO_ALT[photo][lang]
    return f"""<header class="page-hero">
      <div class="page-hero-bg">{picture(current, photo, alt, eager=True)}</div>
      <div class="wrap page-hero-inner">{crumbs_html(page, lang, current)}
        <p class="kicker">{esc(kicker)}</p>
        <h1>{esc(page["h1"][lang])}</h1>
        <p class="lede">{esc(lede)}</p>
      </div>
    </header>"""


def aside(lang, links_html, cta_href, cta_label):
    return f"""<aside class="aside"><h2>{esc(UI["on_this"][lang])}</h2>{links_html}
      <a class="btn" href="{cta_href}">{esc(cta_label)}</a></aside>"""
