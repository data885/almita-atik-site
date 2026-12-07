#!/usr/bin/env python3
"""Static renderer for Almita Atık Yönetimi. GitHub Pages serves the HTML as-is."""

from __future__ import annotations

import html
import json
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://data885.github.io/almita-atik-site"
LASTMOD = "2026-12-07"
LANGS = ("tr", "en", "ar", "ru")
DIR = {"tr": "ltr", "en": "ltr", "ar": "rtl", "ru": "ltr"}

SLUGS = {
    "home": {"tr": "", "en": "", "ar": "", "ru": ""},
    "spec": {"tr": "sartname/", "en": "specifications/", "ar": "specifications/", "ru": "specifications/"},
    "consult": {"tr": "danismanlik/", "en": "consultancy/", "ar": "consultancy/", "ru": "consultancy/"},
    "impl": {"tr": "uygulama/", "en": "implementation/", "ar": "implementation/", "ru": "implementation/"},
    "erp": {lang: "erp/" for lang in LANGS},
    "sectors": {"tr": "sektorler/", "en": "sectors/", "ar": "sectors/", "ru": "sectors/"},
    "esg": {lang: "esg/" for lang in LANGS},
    "guide": {"tr": "rehber/", "en": "guides/", "ar": "guides/", "ru": "guides/"},
    "guide_spec": {
        "tr": "rehber/teknik-sartname/",
        "en": "guides/technical-specification/",
        "ar": "guides/technical-specification/",
        "ru": "guides/technical-specification/",
    },
    "guide_zero": {
        "tr": "rehber/sifir-atik-belgesi/",
        "en": "guides/zero-waste-certificate/",
        "ar": "guides/zero-waste-certificate/",
        "ru": "guides/zero-waste-certificate/",
    },
    "guide_store": {
        "tr": "rehber/gecici-depolama/",
        "en": "guides/temporary-storage/",
        "ar": "guides/temporary-storage/",
        "ru": "guides/temporary-storage/",
    },
    "guide_decl": {
        "tr": "rehber/atik-beyani/",
        "en": "guides/waste-declaration/",
        "ar": "guides/waste-declaration/",
        "ru": "guides/waste-declaration/",
    },
    "faq": {"tr": "sss/", "en": "faq/", "ar": "faq/", "ru": "faq/"},
    "tool_check": {
        "tr": "araclar/on-kontrol/",
        "en": "tools/obligation-check/",
        "ar": "tools/obligation-check/",
        "ru": "tools/obligation-check/",
    },
    "tool_cal": {
        "tr": "araclar/takvim/",
        "en": "tools/calendar/",
        "ar": "tools/calendar/",
        "ru": "tools/calendar/",
    },
    "lists": {"tr": "kontrol-listeleri/", "en": "checklists/", "ar": "checklists/", "ru": "checklists/"},
    "trust": {"tr": "guven/", "en": "trust/", "ar": "trust/", "ru": "trust/"},
    "about": {"tr": "hakkimizda/", "en": "about/", "ar": "about/", "ru": "about/"},
    "contact": {"tr": "iletisim/", "en": "contact/", "ar": "contact/", "ru": "contact/"},
    "assess": {"tr": "on-degerlendirme/", "en": "assessment/", "ar": "assessment/", "ru": "assessment/"},
}

NAV = ("spec", "consult", "impl", "erp", "sectors", "guide")


def T(tr, en, ar, ru):
    return {"tr": tr, "en": en, "ar": ar, "ru": ru}


def path(lang: str, key: str) -> str:
    prefix = "" if lang == "tr" else f"{lang}/"
    return prefix + SLUGS[key][lang]


def rel_link(current: str, target: str) -> str:
    start = "/" + current
    if not start.endswith("/"):
        start += "/"
    dest = "/" if target == "" else "/" + target
    rel = posixpath.relpath(dest, start)
    if rel == ".":
        return "./"
    if target == "" or target.endswith("/"):
        if not rel.endswith("/"):
            rel += "/"
    return rel


def prefix(current: str) -> str:
    root = rel_link(current, "")
    return "" if root == "./" else root


def abs_url(url_path: str) -> str:
    return SITE + "/" if url_path == "" else SITE + "/" + url_path


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def file_for(url_path: str) -> Path:
    return ROOT / "index.html" if url_path == "" else ROOT / url_path / "index.html"


WA = """<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#fff" d="M5 6.5A3.5 3.5 0 0 1 8.5 3h7A3.5 3.5 0 0 1 19 6.5v6a3.5 3.5 0 0 1-3.5 3.5H10l-3.2 2.4c-.55.42-1.3-.02-1.3-.7V16A3.5 3.5 0 0 1 5 12.5v-6z"/></svg>"""

HERO = """<svg class="hero-art" viewBox="0 0 640 640" role="img" aria-hidden="true">
  <rect width="640" height="640" rx="36" fill="#12382f"/>
  <rect x="28" y="28" width="584" height="584" rx="28" fill="#f7f4ec"/>
  <g fill="none" stroke="#1c6b56" stroke-width="1.6">
    <path d="M120 168h150M120 196h110M370 168h150M370 196h120M120 430h130M370 430h150M370 458h90"/>
  </g>
  <g class="ring">
    <circle cx="320" cy="320" r="118" fill="none" stroke="#1c6b56" stroke-width="1.5" stroke-dasharray="5 7"/>
  </g>
  <circle cx="320" cy="320" r="74" fill="#12382f"/>
  <path fill="#f4f1e8" d="M320 286c1 10 7 17 17 20-10 3-16 10-17 20-1-10-7-17-17-20 10-3 16-10 17-20z"/>
  <circle cx="320" cy="332" r="3" fill="#c6a15b"/>
  <g font-family="Georgia, serif" font-size="15" fill="#12382f">
    <rect x="86" y="118" width="168" height="92" rx="10" fill="#fff" stroke="#ddd4c3"/>
    <rect x="386" y="118" width="168" height="92" rx="10" fill="#fff" stroke="#ddd4c3"/>
    <rect x="86" y="430" width="168" height="92" rx="10" fill="#fff" stroke="#ddd4c3"/>
    <rect x="386" y="430" width="168" height="92" rx="10" fill="#fff" stroke="#ddd4c3"/>
  </g>
  <g fill="#1c6b56">
    <circle cx="118" cy="164" r="5"/>
    <circle cx="418" cy="164" r="5"/>
    <circle cx="118" cy="466" r="5"/>
    <circle cx="418" cy="466" r="5"/>
  </g>
  <path d="M248 150h28l-8-8M276 150l-8 8M248 490h28M276 490l-8-8M364 150h-28M336 150l8-8M392 490h-28M364 490l8 8" fill="none" stroke="#8a6232" stroke-width="1.6"/>
</svg>"""


UI = {
    "skip": T("İçeriğe geç", "Skip to content", "تخطَّ إلى المحتوى", "К содержанию"),
    "menu": T("Menü", "Menu", "القائمة", "Меню"),
    "nav": T("Ana menü", "Primary", "القائمة الرئيسية", "Основное меню"),
    "lang": T("Dil", "Language", "اللغة", "Язык"),
    "contact": T("İletişim", "Contact", "اتصال", "Контакты"),
    "assess": T("Teklif iste", "Request a proposal", "اطلب عرضًا", "Запросить предложение"),
    "cta_long": T("Teklif / Ön değerlendirme iste", "Request a proposal", "اطلب عرضًا / تقييمًا", "Запросить предложение"),
    "cta_expert": T("Uzmanla görüş", "Talk to a specialist", "تحدث مع مختص", "Поговорить со специалистом"),
    "services": T("Hizmetler", "Services", "الخدمات", "Услуги"),
    "company": T("Kurumsal", "Company", "الشركة", "Компания"),
    "home": T("Ana sayfa", "Home", "الرئيسية", "Главная"),
    "crumb": T("Konum", "Breadcrumb", "مسار الصفحة", "Навигация"),
    "brand_sub": T("Atık Yönetimi", "Waste Management", "إدارة النفايات", "Управление отходами"),
    "footer": T(
        "Almita Danışmanlık’ın atık yönetimi hizmet markası. İstanbul.",
        "The waste-management brand of Almita Danışmanlık (Almita Consulting). Istanbul.",
        "العلامة التجارية لإدارة النفايات التابعة لاستشارات ألمیتا. إسطنبول.",
        "Марка услуг по отходам компании Almita Danışmanlık (Almita Consulting). Стамбул.",
    ),
    "email": T("E-posta", "Email", "البريد", "Эл. почта"),
    "phone": T("Telefon", "Phone", "الهاتف", "Телефон"),
    "address": T("Adres", "Address", "العنوان", "Адрес"),
    "address_value": T("TODO — İstanbul, Türkiye", "TODO — Istanbul, Türkiye", "TODO — إسطنبول، تركيا", "TODO — Стамбул, Турция"),
    "rights": T(
        "Almita Danışmanlık. Markanın sahibi Mürsel Alkan.",
        "Almita Danışmanlık. The brand is owned by Mürsel Alkan.",
        "ألمیتا دانیشمانلك. مالك العلامة مرسل ألكان.",
        "Almita Danışmanlık. Владелец марки — Мурсел Алкан.",
    ),
    "placeholder_note": T(
        "E-posta, telefon ve açık adres kasıtlı olarak boş bırakıldı.",
        "Email, phone and street address are intentionally blank.",
        "تُرك البريد والهاتف والعنوان التفصيلي فارغًا عمدًا.",
        "Почта, телефон и улица намеренно не заполнены.",
    ),
    "wa_todo": T(
        "TODO: WhatsApp numarası tanımlı değil. Numara assets/js/site.js içindeki WHATSAPP_E164 alanına yazılacak.",
        "TODO: WhatsApp number is not set. Add WHATSAPP_E164 in assets/js/site.js.",
        "TODO: رقم واتساب غير مضبوط. يُضاف في WHATSAPP_E164 داخل assets/js/site.js.",
        "TODO: номер WhatsApp не задан. Укажите WHATSAPP_E164 в assets/js/site.js.",
    ),
    "wa_ready": T("WhatsApp ile yazın", "Message us on WhatsApp", "راسلنا عبر واتساب", "Написать в WhatsApp"),
    "on_this": T("Bu sayfada", "On this page", "في هذه الصفحة", "На странице"),
    "related": T("İlgili sayfalar", "Related", "صفحات ذات صلة", "Связанные страницы"),
    "read": T("Yazıyı oku", "Read the article", "اقرأ المقال", "Читать"),
    "nav_labels": {
        "spec": T("Şartname", "Specifications", "المواصفات", "Спецификации"),
        "consult": T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг"),
        "impl": T("Uygulama", "Delivery", "التنفيذ", "Внедрение"),
        "erp": T("ERP", "ERP", "ERP", "ERP"),
        "sectors": T("Sektörler", "Sectors", "القطاعات", "Отрасли"),
        "guide": T("Rehber", "Guides", "الدليل", "Справочник"),
    },
    "og_alt": T(
        "Almita Atık Yönetimi: şartname, danışmanlık, uygulama ve dijital takip",
        "Almita Waste Management: specifications, consultancy, delivery and digital tracking",
        "ألمیتا لإدارة النفايات: مواصفات واستشارات وتنفيذ وتتبع رقمي",
        "Almita: спецификации, консалтинг, внедрение и цифровой учёт отходов",
    ),
    "locale": {"tr": "tr_TR", "en": "en_US", "ar": "ar_AR", "ru": "ru_RU"},
    "form_todo": T(
        "Form henüz bir e-posta adresine veya Formspree formuna bağlı değil. assets/js/site.js dosyasındaki TODO alanlarını doldurun.",
        "The form is not connected to an email address or a Formspree form yet. Fill in the TODO values in assets/js/site.js.",
        "النموذج غير مربوط ببريد أو بنموذج Formspree بعد. أكمل حقول TODO في assets/js/site.js.",
        "Форма ещё не привязана к почте или Formspree. Заполните TODO в assets/js/site.js.",
    ),
    "send": T("Gönder", "Send", "إرسال", "Отправить"),
    "noscript": T(
        "TODO: Form için JavaScript gerekir. E-posta adresi de henüz tanımlı değildir.",
        "TODO: The form needs JavaScript. An email address is not published yet either.",
        "TODO: النموذج يحتاج إلى جافاسكربت. عنوان البريد غير منشور بعد.",
        "TODO: форме нужен JavaScript. Адрес почты тоже ещё не опубликован.",
    ),
}


def org_node() -> dict:
    return {
        "@type": ["Organization", "ProfessionalService"],
        "@id": SITE + "/#organization",
        "name": "Almita Atık Yönetimi",
        "alternateName": ["Almita Waste Management", "Almita Danışmanlık", "Almita Consulting"],
        "url": SITE + "/",
        "logo": SITE + "/assets/img/logo.svg",
        "image": SITE + "/assets/img/og-tr.png",
        "description": "Atık yönetimi şartnamesi, danışmanlık, saha uygulaması ve dijital takip. Almita Danışmanlık, İstanbul.",
        "parentOrganization": {"@type": "Organization", "name": "Almita Danışmanlık", "alternateName": "Almita Consulting"},
        "founder": {"@type": "Person", "name": "Mürsel Alkan"},
        "address": {"@type": "PostalAddress", "addressLocality": "İstanbul", "addressCountry": "TR"},
        "areaServed": {"@type": "Country", "name": "Türkiye"},
        "knowsLanguage": ["tr", "en", "ar", "ru"],
    }


def schema_for(page: dict, lang: str) -> str:
    canonical = abs_url(path(lang, page["key"]))
    graph = [
        org_node(),
        {
            "@type": "WebSite",
            "@id": SITE + "/#website",
            "url": SITE + "/",
            "name": "Almita Atık Yönetimi",
            "inLanguage": list(LANGS),
            "publisher": {"@id": SITE + "/#organization"},
        },
        {
            "@type": "WebPage",
            "@id": canonical + "#webpage",
            "url": canonical,
            "name": page["title"][lang],
            "description": page["description"][lang],
            "inLanguage": lang,
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": SITE + "/#organization"},
            "primaryImageOfPage": f"{SITE}/assets/img/og-{lang}.png",
        },
    ]
    trail = page.get("trail", [])
    if page["key"] != "home":
        items = []
        pos = 1
        items.append({"@type": "ListItem", "position": pos, "name": UI["home"][lang], "item": abs_url(path(lang, "home"))})
        for key in trail:
            pos += 1
            named = page.get("trail_names", {}).get(key)
            if named:
                name = named[lang]
            elif key in UI["nav_labels"]:
                name = UI["nav_labels"][key][lang]
            else:
                name = key
            items.append({"@type": "ListItem", "position": pos, "name": name, "item": abs_url(path(lang, key))})
        pos += 1
        items.append({"@type": "ListItem", "position": pos, "name": page["crumb"][lang], "item": canonical})
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if page.get("kind") == "service":
        graph.append({
            "@type": "Service",
            "name": page["service_name"][lang],
            "serviceType": page["service_name"][lang],
            "url": canonical,
            "provider": {"@id": SITE + "/#organization"},
            "areaServed": {"@type": "Country", "name": "Türkiye"},
            "description": page["description"][lang],
        })
    if page.get("kind") == "software":
        graph.append({
            "@type": "SoftwareApplication",
            "name": "Almita ERP Atık Yönetimi Modülü",
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Web",
            "url": "https://crmalmita.com",
            "description": page["description"][lang],
            "provider": {"@id": SITE + "/#organization"},
        })
    if page.get("kind") == "article":
        graph.append({
            "@type": "Article",
            "headline": page["title"][lang],
            "description": page["description"][lang],
            "inLanguage": lang,
            "datePublished": LASTMOD,
            "dateModified": LASTMOD,
            "author": {"@id": SITE + "/#organization"},
            "publisher": {"@id": SITE + "/#organization"},
            "mainEntityOfPage": canonical,
            "image": f"{SITE}/assets/img/og-{lang}.png",
        })
    if page.get("faqs"):
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": item["q"][lang],
                    "acceptedAnswer": {"@type": "Answer", "text": item["a"][lang]},
                }
                for item in page["faqs"]
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def header(page, lang, current) -> str:
    pre = prefix(current)
    labels = UI["nav_labels"]
    links = []
    for key in NAV:
        current_attr = ' aria-current="page"' if key == page["key"] or (page["key"].startswith("guide_") and key == "guide") else ""
        links.append(f'<a href="{esc(rel_link(current, path(lang, key)))}"{current_attr}>{esc(labels[key][lang])}</a>')
    assess_attr = ' aria-current="page"' if page["key"] == "assess" else ""
    links.append(f'<a class="btn" href="{esc(rel_link(current, path(lang, "assess")))}"{assess_attr}>{esc(UI["assess"][lang])}</a>')
    langs = []
    for code in LANGS:
        cur = ' aria-current="true"' if code == lang else ""
        langs.append(
            f'<a href="{esc(rel_link(current, path(code, page["key"])))}" hreflang="{code}" lang="{code}"{cur}>{code.upper()}</a>'
        )
    lang_html = f'<div class="lang" role="group" aria-label="{esc(UI["lang"][lang])}">{"".join(langs)}</div>'
    return f"""<a class="skip" href="#icerik">{esc(UI["skip"][lang])}</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{esc(rel_link(current, path(lang, "home")))}">
      <img src="{esc(pre)}assets/img/logo.svg" width="42" height="42" alt="">
      <span><span class="brand-name">Almita</span><span class="brand-sub">{esc(UI["brand_sub"][lang])}</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span class="burger" aria-hidden="true"></span><span class="sr-only">{esc(UI["menu"][lang])}</span></button>
    <nav id="site-nav" class="nav" aria-label="{esc(UI["nav"][lang])}">
      {"".join(links)}
      {lang_html}
    </nav>
  </div>
</header>"""


def footer(lang, current) -> str:
    pre = prefix(current)
    service = "".join(
        f'<li><a href="{esc(rel_link(current, path(lang, key)))}">{esc(UI["nav_labels"][key][lang])}</a></li>'
        for key in NAV
    )
    company_keys = ("about", "assess", "contact", "faq", "tool_check", "tool_cal", "lists", "trust", "esg")
    # company labels come from crumbs of those pages via a small map passed later — use UI where possible
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="footer-brand" href="{esc(rel_link(current, path(lang, "home")))}"><img src="{esc(pre)}assets/img/logo.svg" width="36" height="36" alt=""><span>Almita</span></a>
      <p>{esc(UI["footer"][lang])}</p>
      <ul>
        <li>{esc(UI["email"][lang])}: TODO</li>
        <li>{esc(UI["phone"][lang])}: TODO</li>
        <li>{esc(UI["address"][lang])}: {esc(UI["address_value"][lang])}</li>
      </ul>
    </div>
    <div><h2>{esc(UI["services"][lang])}</h2><ul>{service}</ul></div>
    <div><h2>{esc(UI["company"][lang])}</h2><ul>__COMPANY__</ul></div>
  </div>
  <div class="wrap legal"><p>© <span data-year>2026</span> {esc(UI["rights"][lang])}</p><p>{esc(UI["placeholder_note"][lang])}</p></div>
</footer>
<div class="sticky-cta">
  <a class="btn" href="{esc(rel_link(current, path(lang, "assess")))}">{esc(UI["assess"][lang])}</a>
  <a class="btn btn-line" href="{esc(rel_link(current, path(lang, "contact")))}">{esc(UI["cta_expert"][lang])}</a>
</div>"""


def whatsapp(lang, current) -> str:
    href = rel_link(current, path(lang, "contact"))
    return f'<a class="wa wa--todo" data-whatsapp href="{esc(href)}" title="{esc(UI["wa_todo"][lang])}" aria-label="{esc(UI["wa_todo"][lang])}" data-ready-label="{esc(UI["wa_ready"][lang])}">{WA}</a>'


def head(page, lang, current) -> str:
    canonical = abs_url(current)
    alternates = "\n  ".join(
        f'<link rel="alternate" hreflang="{code}" href="{esc(abs_url(path(code, page["key"])))}">' for code in LANGS
    )
    og = f"{SITE}/assets/img/og-{lang}.png"
    pre = prefix(current)
    locales = "\n  ".join(
        f'<meta property="og:locale:alternate" content="{UI["locale"][code]}">' for code in LANGS if code != lang
    )
    return f"""<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page["title"][lang])}</title>
  <meta name="description" content="{esc(page["description"][lang])}">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#12382f">
  <link rel="canonical" href="{esc(canonical)}">
  {alternates}
  <link rel="alternate" hreflang="x-default" href="{esc(abs_url(path("tr", page["key"])))}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{UI["locale"][lang]}">
  {locales}
  <meta property="og:site_name" content="Almita Atık Yönetimi">
  <meta property="og:title" content="{esc(page["title"][lang])}">
  <meta property="og:description" content="{esc(page["description"][lang])}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(UI["og_alt"][lang])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(page["title"][lang])}">
  <meta name="twitter:description" content="{esc(page["description"][lang])}">
  <meta name="twitter:image" content="{og}">
  <link rel="icon" href="{esc(pre)}assets/img/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{esc(pre)}assets/img/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="{esc(pre)}assets/img/apple-touch-icon.png">
  <link rel="manifest" href="{esc(rel_link(current, "site.webmanifest"))}">
  <link rel="stylesheet" href="{esc(pre)}assets/css/site.css">
  <script type="application/ld+json">
{schema_for(page, lang)}
  </script>
</head>"""


def crumbs_html(page, lang, current) -> str:
    items = [f'<li><a href="{esc(rel_link(current, path(lang, "home")))}">{esc(UI["home"][lang])}</a></li>']
    for key in page.get("trail", []):
        name = page.get("trail_names", {}).get(key, UI["nav_labels"].get(key))[lang]
        items.append(f'<li><a href="{esc(rel_link(current, path(lang, key)))}">{esc(name)}</a></li>')
    items.append(f'<li aria-current="page">{esc(page["crumb"][lang])}</li>')
    return f'<nav class="crumbs" aria-label="{esc(UI["crumb"][lang])}"><ol>{"".join(items)}</ol></nav>'


def cta(lang, current, title, text) -> str:
    return f"""<section class="cta"><div class="wrap"><h2>{esc(title)}</h2><p>{esc(text)}</p><div class="actions"><a class="btn btn-light" href="{esc(rel_link(current, path(lang, "assess")))}">{esc(UI["assess"][lang])}</a><a class="btn btn-on-dark" href="{esc(rel_link(current, path(lang, "contact")))}">{esc(UI["contact"][lang])}</a></div></div></section>"""


def render(page, lang) -> str:
    current = path(lang, page["key"])
    company_labels = page["_company"]
    company = "".join(
        f'<li><a href="{esc(rel_link(current, path(lang, key)))}">{esc(company_labels[key][lang])}</a></li>'
        for key in ("about", "assess", "contact", "faq", "tool_check", "tool_cal", "lists", "trust", "esg")
    )
    foot = footer(lang, current).replace("__COMPANY__", company)
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{DIR[lang]}">
{head(page, lang, current)}
<body>
{header(page, lang, current)}
<main id="icerik">
{page["body"](lang, current, page)}
</main>
{foot}
{whatsapp(lang, current)}
<script src="{esc(prefix(current))}assets/js/site.js" defer></script>
</body>
</html>
"""


def write_support() -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for key in SLUGS:
        for lang in LANGS:
            loc = abs_url(path(lang, key))
            lines.append("  <url>")
            lines.append(f"    <loc>{loc}</loc>")
            lines.append(f"    <lastmod>{LASTMOD}</lastmod>")
            for code in LANGS:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{abs_url(path(code, key))}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(path("tr", key))}"/>')
            lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    manifest = {
        "name": "Almita Atık Yönetimi",
        "short_name": "Almita Atık",
        "lang": "tr",
        "start_url": "./",
        "scope": "./",
        "display": "browser",
        "background_color": "#f4f1e8",
        "theme_color": "#12382f",
        "icons": [
            {"src": "assets/img/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"},
            {"src": "assets/img/favicon-32.png", "sizes": "32x32", "type": "image/png"},
            {"src": "assets/img/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
        ],
    }
    (ROOT / "site.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    (ROOT / ".gitignore").write_text(".DS_Store\nThumbs.db\n", encoding="utf-8")
    (ROOT / "404.html").write_text(PAGE_404, encoding="utf-8")
    # favicon.svg is the mark without a wordmark
    (ROOT / "assets/img/favicon.svg").write_text(
        (ROOT / "assets/img/logo.svg").read_text(encoding="utf-8"), encoding="utf-8"
    )


PAGE_404 = """<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sayfa bulunamadı | Almita Atık Yönetimi</title>
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#12382f">
  <style>
    body{margin:0;background:#f4f1e8;color:#14211c;font-family:Georgia,"Times New Roman",serif}
    main{max-width:40rem;margin:0 auto;padding:4rem 1.25rem}
    h1{font-size:clamp(2.1rem,5vw,3.4rem);line-height:1.15;color:#0c2822}
    p{font-family:"Segoe UI",sans-serif;color:#3d5148;font-size:1.05rem}
    a{display:inline-flex;min-height:48px;align-items:center;margin:0.35rem 0.5rem 0.35rem 0;padding:0.6rem 0.9rem;background:#12382f;color:#fffcf6;text-decoration:none;font-family:"Segoe UI",sans-serif;font-weight:650}
  </style>
</head>
<body>
  <main>
    <p>404</p>
    <h1>Bu adres sitede yok.</h1>
    <p>The address is not on this site. / Этот адрес не найден. / <span dir="rtl" lang="ar">هذا العنوان غير موجود في الموقع.</span></p>
    <p>
      <a id="home-tr" href="/almita-atik-site/">Türkçe</a>
      <a id="home-en" href="/almita-atik-site/en/">English</a>
      <a id="home-ar" href="/almita-atik-site/ar/">العربية</a>
      <a id="home-ru" href="/almita-atik-site/ru/">Русский</a>
    </p>
  </main>
  <script>
    (function () {
      var base = location.hostname.endsWith("github.io") ? "/almita-atik-site/" : "/";
      document.getElementById("home-tr").href = base;
      document.getElementById("home-en").href = base + "en/";
      document.getElementById("home-ar").href = base + "ar/";
      document.getElementById("home-ru").href = base + "ru/";
    })();
  </script>
</body>
</html>
"""


def check(pages) -> None:
    forbidden = ("lorem ipsum", "+90 555", "555 123", "müşterimiz", "our client acme", "iso 9001 certified")
    for page in pages:
        for lang in LANGS:
            text = file_for(path(lang, page["key"])).read_text(encoding="utf-8")
            assert text.count("<h1") == 1, (page["key"], lang)
            assert f'lang="{lang}"' in text
            assert f'dir="{DIR[lang]}"' in text
            for code in LANGS:
                assert f'hreflang="{code}"' in text
            assert 'hreflang="x-default"' in text
            low = text.lower()
            for word in forbidden:
                assert word not in low, (word, page["key"], lang)
            refs = re.findall(r'(?:href|src)="([^"#]+)', text)
            for ref in refs:
                if ref.startswith(("mailto:", "https://", "http://")):
                    continue
                resolved = (file_for(path(lang, page["key"])).parent / ref).resolve()
                assert resolved.exists(), (page["key"], lang, ref, resolved)


def self_test() -> None:
    assert rel_link("", "sartname/") == "sartname/"
    assert rel_link("sartname/", "") == "../"
    assert rel_link("en/specifications/", "en/") == "../"
    assert rel_link("en/guides/technical-specification/", "en/guides/") == "../"
    assert rel_link("rehber/teknik-sartname/", "sartname/") == "../../sartname/"
    assert path("ar", "home") == "ar/"
    assert path("tr", "spec") == "sartname/"
    assert path("ru", "guide_decl") == "ru/guides/waste-declaration/"
