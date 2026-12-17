"""Home, services, sectors, ESG."""

from engine import T, esc
from shared import L, PHOTO_ALT, SECTOR_PHOTO, aside, finish, hero, picture

COMPANY = {
    "about": T("Hakkımızda", "About", "من نحن", "О нас"),
    "assess": T("Ön değerlendirme", "Assessment", "تقييم أوّلي", "Оценка"),
    "contact": T("İletişim", "Contact", "اتصال", "Контакты"),
    "faq": T("Sık sorulan sorular", "FAQ", "أسئلة شائعة", "Вопросы"),
    "tool_check": T("Yükümlülük ön kontrolü", "Obligation check", "فحص الالتزامات", "Проверка обязанностей"),
    "tool_cal": T("Yükümlülük takvimi", "Obligation calendar", "تقويم الالتزامات", "Календарь обязанностей"),
    "lists": T("Kontrol listeleri", "Checklists", "قوائم التحقق", "Контрольные списки"),
    "trust": T("Güven ve vakalar", "Trust", "الثقة والحالات", "Доверие и кейсы"),
    "esg": T("ESG verisi", "ESG data", "بيانات ESG", "Данные ESG"),
}


def home():
    h1 = T(
        "Atık yönetimini şartnameden dijital takibe tek çatı altında kuruyoruz.",
        "End-to-end waste management, from technical tender specs to digital control.",
        "إدارة نفايات مؤسسية متكاملة من المواصفة الفنية حتى التتبع الرقمي.",
        "Комплексное управление отходами: от тендерной спецификации до цифрового учёта.",
    )
    lede = T(
        "Almita Atık Yönetimi; sanayi tesisleri, OSB’ler, belediyeler, hastaneler, oteller, eğitim kurumları, siteler ve şantiyeler için tüm atık süreçlerini tek bir mühendislik disiplininde birleştirir.",
        "Almita Waste Management unites specification writing, regulatory consultancy, field operations and digital tracking under one engineering discipline for industry, municipalities, healthcare and hospitality.",
        "تجمع ألمیتا لإدارة النفايات إعداد المواصفات والاستشارات التنظيمية والتجهيز الميداني والتتبع الرقمي في مسار هندسي واحد للمصانع والبلديات والمستشفيات والفنادق.",
        "Almita объединяет разработку спецификаций, экологический консалтинг, полевое внедрение и цифровой учёт в едином инженерном контуре для заводов, муниципалитетов, клиник и отелей.",
    )
    position = T(
        "Teknik şartname hazırlığı, mevzuat danışmanlığı, saha kurulumu ve Almita ERP izleme altyapısıyla kesintisiz kurumsal uyum.",
        "Seamless regulatory compliance powered by tender specification engineering, site implementation and Almita ERP monitoring.",
        "امتثال تنظيمي متواصل عبر هندسة المواصفات الفنية والاستشارات الميدانية ونظام المتابعة Almita ERP.",
        "Непрерывное нормативное соответствие на базе инженерных спецификаций, полевого внедрения и мониторинга в Almita ERP.",
    )
    steps = [
        T("İhtiyaç ve Kapsam Analizi", "Scope & Needs Assessment", "تحليل الاحتياج والنطاق", "Анализ задач и объёма"),
        T("Yerinde Saha Etüdü", "On-Site Technical Audit", "المسح الميداني للموقع", "Выездной аудит площадки"),
        T("Şartname ve Yönetim Planı", "Specification & Waste Plan", "المواصفة وخطة الإدارة", "Спецификация и план обращения"),
        T("Saha Kurulumu ve Eğitim", "Field Deployment & Training", "التجهيز الميداني والتدريب", "Внедрение и обучение персонала"),
        T("Almita ERP Entegrasyonu", "Almita ERP Onboarding", "الربط مع Almita ERP", "Интеграция с Almita ERP"),
        T("Sürekli İzleme ve Raporlama", "Ongoing Monitoring & Reporting", "المتابعة والتقارير الدورية", "Регулярный контроль и отчётность"),
    ]
    step_text = [
        T("Tesisinizin faaliyet alanı, atık envanteri ve hizmet alımı ya da işletme ihtiyacı netleştirilir.", "We map your facility profile, waste inventory and whether the project requires procurement specs or field operations.", "نحدّد طبيعة المنشأة وجرد النفايات ونطاق المشروع بين شراء الخدمة أو التشغيل.", "Определяем профиль объекта, состав отходов и формат задачи: тендер или эксплуатация."),
        T("Atığın oluşum noktaları, geçici depolama koşulları ve sevkiyat rotaları sahada incelenir.", "Generation points, temporary storage safety and haulage routes are inspected directly on site.", "نعاين في الموقع نقاط التولّد وظروف التخزين المؤقت ومسارات الخروج.", "На площадке оцениваем точки образования, зоны временного хранения и маршруты вывоза."),
        T("Kuruma özel teknik şartname, atık yönetim planı veya Sıfır Atık yerleşim projesi hazırlanır.", "A tailored technical specification, waste management plan or Zero-Waste layout blueprint is drafted.", "نُعدّ مواصفة فنية مخصّصة أو خطة إدارة نفايات أو مخطّط صفر نفايات.", "Готовим техническую спецификацию, план обращения с отходами или схему «Ноль отходов»."),
        T("Ayrıştırma istasyonları, etiketleme standartları ve operasyonel ekip eğitimleri devreye alınır.", "Sorting stations, regulatory labelling standards and operational staff training are put into practice.", "نفعّل محطات الفرز ومعايير الترميز وتدريب الفرق التشغيلية في الموقع.", "Запускаем станции сортировки, стандарты маркировки и инструктаж персонала."),
        T("Atık hareketleri, depolama süre sayaçları, lisans doğrulamaları ve beyan taslakları ERP’ye aktarılır.", "Waste movements, storage countdowns, licence checks and declaration drafts are structured inside Almita ERP.", "تُنقل حركات النفايات وعدادات التخزين ومطابقة التراخيص ومسودات الإقرار إلى ERP.", "Движения отходов, таймеры хранения, проверка лицензий и черновики деклараций переносятся в ERP."),
        T("Periyodik performans raporlaması sürdürülür; resmî beyanlar tesisin kendi EÇBS hesabından onaylanır.", "Periodic reporting continues smoothly while official declarations are submitted from your own Ministry portal account.", "تستمر التقارير الدورية وتُقدَّم الإقرارات الرسمية عبر حساب المنشأة المعتمد.", "Сохраняется ритм отчётности; официальную декларацию предприятие подаёт из своего кабинета."),
    ]
    reasons = [
        (T("Şartname ve Saha Bütünlüğü", "Alignment Between Spec & Yard", "اتساق المواصفة مع الواقع الميداني", "Единство спецификации и площадки"),
         T("İhale teknik şartnamesi, atık yönetim planı ve günlük saha uygulaması birbiriyle tam uyumlu tek bir standartta yazılır.", "Tender specifications, waste plans and daily field routines follow one coherent standard without operational contradictions.", "تُكتب كراسة المواصفات وخطة الإدارة والتشغيل اليومي وفق معيار واحد متكامل.", "Тендерная документация, план и ежедневная работа выстроены по единому стандарту без противоречий.")),
        (T("Tesise Özel Mevzuat Mimarisi", "Site-Specific Regulatory Precision", "هندسة امتثال مفصّلة للمنشأة", "Точечное соответствие нормам"),
         T("Atık Yönetimi Yönetmeliği, Sıfır Atık Yönetmeliği, beyan ve MoTAT süreçleri şablon listelerle değil, tesisinizin gerçek atık akışına göre kurgulanır.", "Waste Management & Zero-Waste regulations, declarations and MoTAT controls are engineered around your actual waste streams.", "تُصمَّم متطلبات اللوائح والإقرارات وMoTAT وفق التدفّق الفعلي لنفايات منشأتكم.", "Требования регламентов, деклараций и MoTAT выстраиваются под реальные потоки вашего объекта.")),
        (T("Bağımsız ve Şeffaf Koordinasyon", "Independent Licensed Coordination", "تنسيق مستقل مع الشركات المرخّصة", "Независимая координация лицензиатов"),
         T("Toplama, taşıma ve bertaraf işlemleri Çevre, Şehircilik ve İklim Değişikliği Bakanlığı lisanslı firmalarla yürütülür; biz teknik denetimi ve kapsam yönetimini üstleniriz.", "Collection, transport and disposal stay with Ministry-licensed carriers; we manage the technical scope, compliance audits and handover discipline.", "يتولى النقل والتخلص شركات مرخّصة؛ بينما نتولى نحن الضبط الفني وإدارة النطاق والتدقيق.", "Вывоз и утилизацию ведут лицензированные компании, а мы обеспечиваем технический контроль и приёмку.")),
        (T("Denetime Hazır Dijital İzlenebilirlik", "Audit-Ready Digital Traceability", "قابلية تتبع رقمية جاهزة للتدقيق", "Цифровая прослеживаемость к проверкам"),
         T("Geçici depolama süreleri, alıcı lisans eşleşmeleri ve beyan taslakları şartnamedeki performans kriterleriyle aynı yapıda kayıt altına alınır.", "Temporary storage limits, receiver licence matches and declaration drafts are logged in the exact structure defined by your contract.", "تُوثَّق مدد التخزين ومطابقة التراخيص ومسودات الإقرارات بلغة معايير العقد نفسها.", "Сроки хранения, соответствие лицензий и черновики деклараций фиксируются по критериям договора.")),
    ]

    def body(lang, current, page):
        rails = [
            ("01", T("Teknik Şartname Hazırlığı", "Technical Specifications", "إعداد المواصفات الفنية", "Технические спецификации"),
             T("Toplama, taşıma, geri kazanım ve bertaraf ihaleleri için ölçülebilir, hukuki ve teknik açıdan eksiksiz şartname metinleri.", "Measurable, audit-proof technical specifications for waste collection, transport, recovery and disposal tenders.", "نصوص مواصفات فنية قابلة للقياس لمناقصات الجمع والنقل والاسترجاع والتخلص.", "Измеримые технические спецификации для тендеров на сбор, перевозку, переработку и удаление."),
             "spec", T("Detayları incele →", "Explore details →", "استعرض التفاصيل ←", "Подробнее →")),
            ("02", T("Mevzuat ve Süreç Danışmanlığı", "Regulatory Consultancy", "الاستشارات التنظيمية", "Экологический консалтинг"),
             T("Atık yönetim planı, yıllık beyan hazırlığı, Sıfır Atık belgelendirme dosyası, saha etüdü ve kurum içi eğitimler.", "Waste management plans, annual declaration readiness, Zero-Waste certification files, audits and staff training.", "خطط إدارة النفايات وجاهزية الإقرار السنوي وملفات صفر نفايات والتدقيق والتدريب.", "Планы обращения, подготовка деклараций, досье «Ноль отходов», аудит и обучение."),
             "consult", T("Detayları incele →", "Explore details →", "استعرض التفاصيل ←", "Подробнее →")),
            ("03", T("Saha Kurulumu ve Koordinasyon", "Turnkey Field Deployment", "التجهيز والتنفيذ الميداني", "Полевое внедрение под ключ"),
             T("Ayrıştırma altyapısının kurulumu, Sıfır Atık yerleşim planlaması ve lisanslı bertaraf firmalarıyla operasyon koordinasyonu.", "On-site sorting infrastructure, Zero-Waste station layout and operational coordination with licensed recovery partners.", "تأسيس البنية التحتية للفرز وترتيب صفر نفايات وتنسيق العمل مع الجهات المرخّصة.", "Развёртывание инфраструктуры сортировки, схема «Ноль отходов» и координация лицензиатов."),
             "impl", T("Detayları incele →", "Explore details →", "استعرض التفاصيل ←", "Подробнее →")),
            ("04", T("Almita ERP Dijital Takip", "Almita ERP Digital Tracking", "التتبع الرقمي عبر Almita ERP", "Цифровой учёт Almita ERP"),
             T("Geçici depolama geri sayımı, alıcı lisans doğrulaması, UATF/MoTAT mutabakatı ve yıllık beyan taslağı yönetimi.", "Temporary storage countdowns, licence scope checks, UATF/MoTAT reconciliation and declaration draft workflows.", "عدّاد التخزين المؤقت وفحص نطاق التراخيص ومطابقة UATF/MoTAT ومسودات الإقرار.", "Таймеры хранения, проверка лицензий, сверка UATF/MoTAT и подготовка деклараций."),
             "erp", T("Modülü incele →", "Explore module →", "استعرض الوحدة ←", "К модулю →")),
        ]
        icons = {
            "spec": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M8 5h11l6 6v16a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M18 5v6h6M11 17h10M11 22h7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
            "consult": '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="11" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 10v7l4 2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
            "impl": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M6 26V14l10-7 10 7v12" fill="none" stroke="currentColor" stroke-width="2"/><path d="M13 26v-7h6v7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
            "erp": '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="5" y="6" width="22" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M9 22v4M23 22v4M8 26h16M9 14h4v5H9zM15 11h4v8h-4zM21 16h3v3h-3z" fill="currentColor"/></svg>',
        }
        rail = []
        for idx, title, text, key, more in rails:
            rail.append(
                f'<li><a class="icon-card" href="{L(lang, current, key)}"><span class="ico">{icons[key]}</span><span class="card-index">{idx}</span><strong>{esc(title[lang])}</strong><span>{esc(text[lang])}</span><span class="text-link">{esc(more[lang])}</span></a></li>'
            )
        lis = []
        for i, (title, text) in enumerate(zip(steps, step_text), start=1):
            lis.append(f'<li><p class="card-index">0{i}</p><h3>{esc(title[lang])}</h3><p>{esc(text[lang])}</p></li>')
        cards = []
        for title, text in reasons:
            cards.append(f'<article class="reason"><h3>{esc(title[lang])}</h3><p>{esc(text[lang])}</p></article>')
        sectors = T("Sektörler", "Sectors", "القطاعات", "Отрасли")
        tiles = []
        for sid, title, sub in (
            ("sanayi", T("Sanayi ve OSB", "Industry and OSB", "الصناعة والمناطق المنظمة", "Промышленность"),
             T("180 gün depo, MoTAT & lisans", "180-day clock, MoTAT & licence", "حد 180 يومًا وMoTAT والترخيص", "180 дней хранения и MoTAT")),
            ("otel", T("Otel", "Hotels", "الفنادق", "Отели"),
             T("Sıfır Atık & sezonluk akış", "Zero-Waste & seasonal peak", "صفر نفايات وذروة المواسم", "«Ноль отходов» и сезонность")),
            ("hastane", T("Hastane", "Hospitals", "المستشفيات", "Больницы"),
             T("Tıbbi atık & güvenli depo", "Medical waste & safe depot", "النفايات الطبية والمستودع", "Медотходы и безопасный склад")),
            ("okul", T("Okul", "Schools", "المدارس", "Школы"),
             T("Kampüs istasyonları & eğitim", "Campus stations & training", "محطات الفرز والتدريب", "Станции в кампусе и обучение")),
            ("site", T("Site", "Estates", "المجمّعات", "Комплексы"),
             T("Ortak alan & taşeron şartnamesi", "Shared areas & haulage spec", "المناطق المشتركة والمواصفة", "Общие зоны и ТЗ на вывоз")),
            ("belediye", T("Belediye", "Municipalities", "البلديات", "Муниципалитеты"),
             T("İhale şartnamesi & KPI", "Tender specs & contractor KPI", "كراسات المناقصة ومؤشرات الأداء", "Тендерные ТЗ и KPI")),
            ("santiye", T("Şantiye", "Construction", "مواقع البناء", "Стройки"),
             T("Hafriyat, yıkıntı & sevk kaydı", "C&D separation & haulage log", "مخلفات البناء وسجلات النقل", "Строительный лом и рейсы")),
            ("avm", T("AVM ve ofis", "Malls and offices", "المراكز والمكاتب", "ТЦ и офисы"),
             T("Çok kiracılı ayrıştırma & beyan", "Tenant sorting & declaration", "فرز المستأجرين والإقرار", "Арендаторы и декларация")),
        ):
            photo = SECTOR_PHOTO[sid]
            tiles.append(
                f'<li><a href="{L(lang, current, "sectors")}#{sid}">{picture(current, photo, "", sizes="(max-width:700px) 100vw, 25vw")}'
                f'<span class="sector-tile-body"><strong>{esc(title[lang])}</strong><small>{esc(sub[lang])}</small></span></a></li>'
            )

        ticker_sectors = [
            ("sanayi", T("Sanayi & OSB", "Industry & OIZ", "الصناعة", "Промзоны"), T("180 gün depolama sınırı ve MoTAT mutabakatı", "180-day storage limit & MoTAT reconciliation", "حد تخزين 180 يومًا ومطابقة MoTAT", "Лимит хранения 180 дней и сверка MoTAT")),
            ("belediye", T("Belediye", "Municipalities", "البلديات", "Муниципалитеты"), T("Ölçülebilir ihale şartnamesi ve yüklenici KPI", "Measurable tender specs & contractor KPIs", "مواصفات مناقصة قابلة للقياس ومؤشرات أداء", "Измеримые ТЗ тендеров и KPI подрядчика")),
            ("hastane", T("Hastane", "Hospitals", "المستشفيات", "Больницы"), T("Tıbbi atık ayrıştırma ve lisanslı bertaraf zinciri", "Medical waste sorting & licensed disposal chain", "فرز النفايات الطبية وسلسلة التخلص المرخّص", "Сортировка медотходов и лицензированный вывоз")),
            ("otel", T("Otel", "Hotels", "الفنادق", "Отели"), T("Sıfır Atık belgesi, bitkisel yağ ve sezonluk plan", "Zero-Waste file, cooking oil & seasonal planning", "شهادة صفر نفايات وزيت الطعام وخطة المواسم", "Сертификат «Ноль отходов», масла и сезонность")),
            ("santiye", T("Şantiye", "Construction", "مواقع البناء", "Стройки"), T("İnşaat-yıkıntı ayrıştırma ve taşeron şartnamesi", "C&D separation & subcontractor specifications", "فرز مخلفات البناء ومواصفات المقاولين", "Разделение стройотходов и ТЗ субподрядчикам")),
            ("avm", T("AVM & Ofis", "Malls & Offices", "المراكز والمكاتب", "ТЦ и офисы"), T("Çok kiracılı toplama noktaları ve yıllık beyan", "Multi-tenant sorting points & annual declaration", "نقاط جمع متعددة المستأجرين والإقرار السنوي", "Сбор у арендаторов и годовая декларация")),
            ("site", T("Site Yönetimi", "Estates", "المجمّعات السكنية", "Жилые комплексы"), T("Ortak alan Sıfır Atık düzeni ve taşeron kontrolü", "Common-area Zero-Waste layout & contractor checks", "ترتيب صفر نفايات للمجمّعات ومراقبة المقاول", "Схема «Ноль отходов» и контроль вывоза")),
            ("okul", T("Okul & Kampüs", "Schools & Campus", "المدارس والجامعات", "Школы и кампусы"), T("Eğitim kurumu Sıfır Atık dosyası ve ayrıştırma", "Campus Zero-Waste file & sorting stations", "ملف صفر نفايات للمدارس ومحطات الفرز", "Кампусное досье «Ноль отходов» и станции")),
        ]

        lbl_pause = T("Akışı duraklat", "Pause feed", "إيقاف التدفق", "Пауза ленты")
        lbl_play = T("Akışı devam ettir", "Resume feed", "استئناف التدفق", "Продолжить ленту")
        lbl_ticker = T("Genel sektörler bilgi bandı", "General sectors information ticker", "شريط معلومات القطاعات", "Информационная лента отраслей")
        eyebrow = T("Kurumsal Atık Yönetimi ve Çevre Mühendisliği", "Corporate Waste Management & Environmental Engineering", "إدارة النفايات المؤسسية والهندسة البيئية", "Корпоративное управление отходами и экологический инжиниринг")

        ticker_primary = "".join(
            f'<a class="ticker-item" href="{L(lang, current, "sectors")}#{sid}">'
            f'<span class="ticker-dot" aria-hidden="true"></span>'
            f'<strong>{esc(sname[lang])}</strong>'
            f'<span>{esc(sinfo[lang])}</span></a>'
            for sid, sname, sinfo in ticker_sectors
        )
        ticker_clone = "".join(
            f'<a class="ticker-item" href="{L(lang, current, "sectors")}#{sid}" tabindex="-1">'
            f'<span class="ticker-dot" aria-hidden="true"></span>'
            f'<strong>{esc(sname[lang])}</strong>'
            f'<span>{esc(sinfo[lang])}</span></a>'
            for sid, sname, sinfo in ticker_sectors
        )

        icon_pause = '<svg viewBox="0 0 20 20" aria-hidden="true"><rect x="5" y="4" width="3.5" height="12" rx="1" fill="currentColor"/><rect x="11.5" y="4" width="3.5" height="12" rx="1" fill="currentColor"/></svg>'
        icon_play = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 4.5l10 5.5-10 5.5z" fill="currentColor"/></svg>'

        return f"""
    <section class="hero-photo hero-home">
      <div class="hero-bg">{picture(current, "facility", PHOTO_ALT["facility"][lang], eager=True)}</div>
      <div class="wrap hero-simple">
        <div class="hero-main">
          <p class="hero-eyebrow"><span class="pulse-dot" aria-hidden="true"></span>{esc(eyebrow[lang])}</p>
          <h1>{esc(h1[lang])}</h1>
          <p class="position">{esc(position[lang])}</p>
          <div class="actions"><a class="btn" href="{L(lang, current, "assess")}">{esc(T("Teklif / Ön değerlendirme iste", "Request a proposal", "اطلب عرضًا أو تقييمًا", "Запросить предложение")[lang])}</a>
          <a class="btn btn-ghost" href="{L(lang, current, "contact")}">{esc(T("Uzmanla görüş", "Talk to a specialist", "تحدث مع مختص", "Поговорить со специалистом")[lang])}</a></div>
        </div>
      </div>
      <div class="sector-ticker" role="region" aria-label="{esc(lbl_ticker[lang])}" data-sector-ticker>
        <div class="wrap ticker-shell">
          <button type="button" class="ticker-toggle" data-ticker-toggle data-pause-label="{esc(lbl_pause[lang])}" data-play-label="{esc(lbl_play[lang])}" aria-label="{esc(lbl_pause[lang])}"><span data-icon-pause>{icon_pause}</span><span data-icon-play hidden>{icon_play}</span></button>
          <div class="ticker-viewport">
            <div class="ticker-track">
              <div class="ticker-group">{ticker_primary}</div>
              <div class="ticker-group ticker-clone" aria-hidden="true">{ticker_clone}</div>
            </div>
          </div>
        </div>
      </div>
    </section>
    <section class="scope-strip" aria-label="{esc(T("Hizmet kapsamı özeti", "Service scope summary", "ملخص نطاق الخدمة", "Сводка объёма услуг")[lang])}">
      <div class="wrap scope-grid">
        <article><strong>04</strong><span>{esc(T("Entegre Hizmet Aşaması: Şartname, danışmanlık, kurulum, ERP", "Integrated Stages: Spec, consultancy, deployment, ERP", "مراحل متكاملة: مواصفة، استشارة، تجهيز، ERP", "Этапа цикла: спецификация, консалтинг, внедрение, ERP")[lang])}</span></article>
        <article><strong>08</strong><span>{esc(T("Uzmanlık Sektörü: Sanayi, belediye, sağlık, turizm, yapı", "Core Sectors: Industry, municipal, health, hospitality, construction", "قطاعات متخصصة: صناعة، بلديات، صحة، فنادق، إنشاءات", "Отраслей: промышленность, муниципалитеты, медицина, стройка")[lang])}</span></article>
        <article><strong>EÇBS · MoTAT</strong><span>{esc(T("Atık Yönetimi ve Sıfır Atık mevzuatına tam uyum", "Full alignment with Waste & Zero-Waste regulations", "امتثال كامل للوائح إدارة النفايات وصفر نفايات", "Полное соответствие нормам обращения с отходами")[lang])}</span></article>
        <article><strong>4 {esc(T("Dil", "Languages", "لغات", "Языка")[lang])}</strong><span>{esc(T("Türkçe, İngilizce, Arapça (RTL) ve Rusça kurumsal destek", "Multilingual documentation in TR, EN, AR (RTL) and RU", "دعم مؤسسي بالتركية والإنجليزية والعربية والروسية", "Документация на турецком, английском, арабском и русском")[lang])}</span></article>
      </div>
    </section>
    <section class="section" id="hat"><div class="wrap">
      <div class="section-head"><p class="section-kicker">01</p><h2>{esc(T("Uçtan Uca Entegre Atık Yönetimi", "End-to-End Integrated Waste Management", "إدارة متكاملة للنفايات من البداية حتى التوثيق", "Комплексное управление отходами полного цикла")[lang])}</h2>
      <p>{esc(lede[lang])}</p></div>
      <ol class="rail">{''.join(rail)}</ol>
    </div></section>
    <section class="erp-showcase" id="erp-panel">
      <div class="wrap erp-showcase-grid">
        <div class="erp-showcase-copy">
          <p class="kicker">crmalmita.com · Almita ERP</p>
          <h2>{esc(T("Sahadaki her atık hareketi tek panelde izlenir", "Every waste movement on site, tracked on one panel", "كل حركة نفايات في الموقع تُتابع من لوحة واحدة", "Каждое движение отходов — на одной панели")[lang])}</h2>
          <p class="lede">{esc(T("Şartname ve saha operasyonlarını dağınık tablolara bırakmayın. Almita ERP atık modülü depolama sürelerini, lisans uyumluluğunu ve beyan taslağını tek ekranda birleştirir.", "Eliminate scattered spreadsheets across specifications and yard operations. Almita ERP consolidates storage deadlines, licence verification and declaration drafts on one control panel.", "لا تتركوا المواصفة والعمل الميداني في جداول متفرقة. تجمع وحدة النفايات في Almita ERP المدد ومطابقة الترخيص ومسودة الإقرار في لوحة تحكم واحدة.", "Откажитесь от разрозненных таблиц. Модуль Almita ERP объединяет сроки хранения, сверку лицензий и черновик декларации в единой панели управления.")[lang])}</p>
          <ul class="erp-check-list">
            <li>{esc(T("Tehlikeli atıkta 180 gün, tehlikesizde 1 yıl depolama geri sayımı", "180-day hazardous & 1-year non-hazardous temporary storage countdown", "عدّ تنازلي 180 يومًا للنفايات الخطرة وسنة لغير الخطرة", "Обратный отсчёт хранения: 180 дней для опасных, год для неопасных")[lang])}</li>
            <li>{esc(T("Alıcı tesis lisans kodu ve işlem kapsamı sevkiyat öncesi kontrolü", "Pre-dispatch receiver licence code & operation scope verification", "التحقق من رمز ترخيص المستلم ونطاق العملية قبل الشحن", "Проверка кода лицензии получателя и операции перед отгрузкой")[lang])}</li>
            <li>{esc(T("UATF / MoTAT mutabakatı ve yıllık beyan taslağı çıktısı", "UATF / MoTAT reconciliation and annual declaration draft export", "مطابقة UATF / MoTAT ومخرجات مسودة الإقرار السنوي", "Сверка UATF / MoTAT и выгрузка черновика годовой декларации")[lang])}</li>
          </ul>
          <div class="actions">
            <a class="btn" href="{L(lang, current, "erp")}">{esc(T("ERP modülünü incele", "Explore the ERP module", "استعرض وحدة ERP", "Изучить модуль ERP")[lang])}</a>
            <a class="btn btn-ghost" href="https://crmalmita.com" rel="noopener noreferrer">{esc(T("Demo talep et", "Request a demo", "اطلب عرضًا تجريبيًا", "Запросить демо")[lang])}</a>
          </div>
        </div>
        <div class="dash" aria-label="{esc(T("Örnek arayüz önizlemesi", "Sample interface preview", "معاينة واجهة نموذجية", "Пример интерфейса")[lang])}">
          <p class="dash-kicker">{esc(T("Almita ERP · Örnek Kontrol Paneli Önizlemesi", "Almita ERP · Sample Control Panel Preview", "Almita ERP · معاينة لوحة تحكم نموذجية", "Almita ERP · Пример панели управления")[lang])}</p>
          <div class="dash-grid">
            <article><p>{esc(T("Geçici depolama", "Temporary storage", "تخزين مؤقت", "Временное хранение")[lang])}</p><strong>42 {esc(T("gün", "days", "يومًا", "дн.")[lang])}</strong><p>{esc(T("Tehlikeli parti · FIFO", "Hazardous lot · FIFO", "دفعة خطرة · FIFO", "Опасная партия · FIFO")[lang])}</p><div class="meter" role="presentation"><span style="width:72%"></span></div></article>
            <article><p>{esc(T("Lisans kapsamı", "Licence scope", "نطاق الترخيص", "Объём лицензии")[lang])}</p><strong>{esc(T("Eşleşti", "Matched", "مطابق", "Совпало")[lang])}</strong><p>{esc(T("Atık kodu · İşlem türü", "Waste code · Operation", "رمز النفاية · العملية", "Код отхода · Операция")[lang])}</p><p class="dash-ok">{esc(T("Kapsam içi", "Inside scope", "ضمن النطاق", "В объёме")[lang])}</p></article>
            <article><p>{esc(T("Beyan durumu", "Declaration status", "حالة الإقرار", "Статус декларации")[lang])}</p><strong>{esc(T("Taslak", "Draft", "مسودة", "Черновик")[lang])}</strong><p>{esc(T("Dönem verisi · Onaya hazır", "Period data · Ready for review", "بيانات الفترة · جاهز للمراجعة", "Данные периода · Готово")[lang])}</p></article>
          </div>
        </div>
      </div>
    </section>
    <section class="section section-alt" id="neden"><div class="wrap">
      <div class="section-head"><p class="section-kicker">02</p><h2>{esc(T("Neden Almita Atık Yönetimi?", "Why Almita Waste Management?", "لماذا ألمیتا لإدارة النفايات؟", "Почему Almita?")[lang])}</h2></div>
      <div class="reason-grid">{''.join(cards)}</div>
    </div></section>
    <section class="section" id="surec"><div class="wrap">
      <div class="section-head"><p class="section-kicker">03</p><h2>{esc(T("Proje Metodolojimiz", "Our Project Methodology", "منهجية العمل والتنفيذ", "Методология работы")[lang])}</h2>
      <p>{esc(T("Her kurumun ihtiyacına göre tüm süreç uçtan uca işletilebileceği gibi, yalnızca ihale şartnamesi veya mevzuat etüdü aşamasında da bağımsız hizmet verilir.", "Each engagement adapts to your scope—from standalone tender specification drafting to full end-to-end deployment and ERP onboarding.", "تتكيّف كل مرحلة حسب احتياجكم، سواء لاقتصر نطاق العمل على إعداد المواصفة أم امتد للتنفيذ والتتبع الرقمي.", "Каждый проект адаптируется под задачу: от отдельной подготовки тендерного ТЗ до полного внедрения и ведения в ERP.")[lang])}</p></div>
      <ol class="steps timeline">{''.join(lis)}</ol>
    </div></section>
    <section class="section section-alt"><div class="wrap">
      <div class="section-head"><p class="section-kicker">04</p><h2>{esc(T("Hizmet Verdiğimiz Sektörler", "Sectors We Serve", "القطاعات التي نخدمها", "Отрасли, с которыми работаем")[lang])}</h2>
      <p>{esc(T("Farklı ölçek ve mevzuat rejimlerine sahip sekiz ana sektörde tesise özel atık yönetimi çözümleri kurguluyoruz.", "We engineer tailored waste management frameworks across eight core sectors with distinct operational and regulatory profiles.", "نصمّم حلول إدارة نفايات مخصّصة عبر ثمانية قطاعات رئيسية ذات متطلبات تشغيلية وتنظيمية متباينة.", "Разрабатываем отраслевые решения по управлению отходами в восьми ключевых секторах с разными нормативами.")[lang])}</p></div>
      <ul class="sector-tiles">{''.join(tiles)}</ul>
      <p><a class="btn" href="{L(lang, current, "sectors")}">{esc(T("Tüm sektör detaylarını incele", "Explore all sector details", "استعرض تفاصيل جميع القطاعات", "Все отрасли подробно")[lang])}</a></p>
    </div></section>
    <section class="section" id="model">
      <div class="wrap">
        <div class="section-head"><p class="section-kicker">05</p><h2>{esc(T("İş Birliği Modellerimiz", "Engagement Models", "نماذج التعاون والشراكة", "Форматы сотрудничества")[lang])}</h2>
        <p>{esc(T("Kurumsal yapınıza ve bütçe planlamanıza uygun üç esnek çalışma modeli sunuyoruz.", "Three structured engagement models aligned with your procurement process and operational governance.", "نقدّم ثلاثة نماذج مرنة للتعاون تتوافق مع هيكلكم التشغيلي وخطط المشتريات.", "Три структурированных формата сотрудничества под ваши закупочные и операционные задачи.")[lang])}</p></div>
        <div class="model-grid">
          <article><span class="card-index">Model 01</span><h3>{esc(T("Proje Bazlı Mühendislik", "Project-Based Engineering", "هندسة حسب المشروع", "Проектная работа")[lang])}</h3><p>{esc(T("Tek seferlik ihale teknik şartnamesi, atık yönetim planı veya saha ayrıştırma projesi. Teslimat: kapsam dokümanı, teknik şartname ve saha değerlendirme raporu.", "Targeted delivery of a single tender specification, waste management plan or sorting layout, complete with scope matrix and review report.", "تسليم محدّد لمواصفة مناقصة واحدة أو خطة إدارة نفايات أو مخطّط فرز ميداني مع مصفوفة النطاق وتقرير التقييم.", "Подготовка отдельной тендерной спецификации, плана обращения с отходами или схемы сортировки с отчётом об аудите.")[lang])}</p><a class="text-link" href="{L(lang, current, "assess")}">{esc(T("Teklif iste →", "Request proposal →", "اطلب عرضًا ←", "Запросить →")[lang])}</a></article>
          <article class="model-featured"><span class="card-index">Model 02</span><h3>{esc(T("Yıllık Mevzuat ve Operasyon Danışmanlığı", "Annual Compliance & Operations Advisory", "الاستشارات السنوية والامتثال", "Годовое сопровождение и консалтинг")[lang])}</h3><p>{esc(T("Yıllık atık beyan dönemi, geçici depolama süre limitleri ve Sıfır Atık belgelendirme dosyası yıl boyunca izlenir; resmî beyanlar tesisin kendi hesabından onaylanır.", "Year-round tracking of declaration windows, temporary storage thresholds and Zero-Waste documentation; official filings are submitted via the facility’s account.", "متابعة سنوية لنافذة الإقرار ومدد التخزين المؤقت وملف صفر نفايات؛ مع تقديم الإقرارات الرسمية عبر حساب المنشأة.", "Круглогодичный контроль сроков деклараций, лимитов хранения и досье «Ноль отходов»; подача — из кабинета предприятия.")[lang])}</p><a class="text-link" href="{L(lang, current, "assess")}">{esc(T("Teklif iste →", "Request proposal →", "اطلب عرضًا ←", "Запросить →")[lang])}</a></article>
          <article><span class="card-index">Model 03</span><h3>{esc(T("Anahtar Teslim Saha Kurulumu", "Turnkey Field Deployment", "التجهيز الميداني المتكامل", "Внедрение под ключ")[lang])}</h3><p>{esc(T("Saha içi toplama-ayrıştırma kurulumu, personel eğitimi ve Bakanlık lisanslı taşıma/geri kazanım firmalarıyla operasyonel koordinasyon yönetimi.", "On-site collection and sorting deployment, workforce training and end-to-end coordination with Ministry-licensed transport and recovery contractors.", "تركيب منظومة الجمع والفرز وتدريب الكوادر وتنسيق العمل مع شركات النقل والتدوير المرخّصة.", "Развёртывание инфраструктуры сбора и сортировки, обучение персонала и координация с лицензированными подрядчиками.")[lang])}</p><a class="text-link" href="{L(lang, current, "assess")}">{esc(T("Teklif iste →", "Request proposal →", "اطلب عرضًا ←", "Запросить →")[lang])}</a></article>
        </div>
      </div>
    </section>
    <section class="section section-alt" id="kaynak">
      <div class="wrap">
        <div class="section-head"><p class="section-kicker">06</p><h2>{esc(T("Kurumsal Bilgi Merkezi", "Procurement & Technical Resource Hub", "مركز المعرفة والموارد المؤسسية", "База знаний для специалистов")[lang])}</h2></div>
        <div class="resource-grid">
          <a href="{L(lang, current, "guide")}"><h3>{esc(T("Teknik Rehberler", "Technical Guides", "الأدلة الفنية", "Технические руководства")[lang])}</h3><p>{esc(T("İhale şartnamesi, yıllık beyan, geçici depolama süreleri ve Sıfır Atık seviyeleri.", "Detailed briefs on tender specs, annual declarations, storage limits and Zero-Waste levels.", "أدلة متخصصة حول المواصفات الفنية والإقرار السنوي والتخزين المؤقت ومستويات صفر نفايات.", "Материалы по спецификациям, годовой декларации, срокам хранения и уровням «Ноль отходов».")[lang])}</p></a>
          <a href="{L(lang, current, "lists")}"><h3>{esc(T("Denetim Kontrol Listeleri", "Audit Checklists", "قوائم التحقق والتدقيق", "Контрольные чек-листы")[lang])}</h3><p>{esc(T("Geçici depolama alanı ve teknik şartname hazırlığı için etkileşimli kontrol listeleri.", "Interactive operational checklists for temporary storage compliance and tender specification review.", "قوائم فحص تفاعلية لمناطق التخزين المؤقت ومراجعة كراسات المواصفات.", "Интерактивные чек-листы для проверки зон временного хранения и тендерных ТЗ.")[lang])}</p></a>
          <a href="{L(lang, current, "faq")}"><h3>{esc(T("Sık Sorulan Sorular", "Frequently Asked Questions", "الأسئلة الشائعة", "Частые вопросы")[lang])}</h3><p>{esc(T("Belgelendirme süreçleri, lisanslı taşıma koordinasyonu ve Almita ERP kapsamı hakkında net yanıtlar.", "Clear answers on certification governance, licensed transport coordination and Almita ERP scope.", "إجابات واضحة حول مسارات الاعتماد وتنسيق النقل المرخّص ونطاق وحدة Almita ERP.", "Чёткие ответы о порядке сертификации, работе с лицензиатами и возможностях Almita ERP.")[lang])}</p></a>
        </div>
      </div>
    </section>
    {finish(lang, current)}"""

    return dict(key="home", kind="page", title=T(
        "Almita Atık Yönetimi | Şartname, danışmanlık, uygulama, dijital takip",
        "Almita Waste Management | Specifications, consultancy, delivery, tracking",
        "ألمیتا لإدارة النفايات | مواصفات واستشارات وتنفيذ وتتبع",
        "Almita | Спецификации, консалтинг, внедрение и учёт отходов",
    ), description=T(
        "Şartnamesini yazıyoruz, sistemini kuruyoruz, sahada uyguluyoruz, ERP ile izliyoruz. İstanbul, Almita Danışmanlık.",
        "We write the specification, set up the system, run it on site and track it in the ERP. Istanbul, Almita Consulting.",
        "نكتب المواصفة ونبني النظام وننفّذه في الموقع ونتابعه في ERP. إسطنبول، استشارات ألمیتا.",
        "Пишем спецификацию, строим систему, ведём площадку и ведём учёт в ERP. Стамбул, Almita Consulting.",
    ), crumb=T("Ana sayfa", "Home", "الرئيسية", "Главная"), h1=h1, body=body)


def spec():
    h1 = T("Atık Yönetimi Teknik Şartnamesi", "Waste Management Technical Specifications", "المواصفات الفنية لإدارة النفايات", "Технические спецификации по отходам")
    lede = T(
        "İhale ve hizmet alımı dosyalarının teknik omurgasını oluşturuyoruz. Şartname; saha operasyonunu, lisans şartlarını ve ölçülebilir performans kriterlerini net biçimde tanımlar.",
        "Engineering the technical backbone of waste procurement files—defining field operations, licensing criteria and measurable contractor KPIs.",
        "نصوغ العمود الفني لملفات المناقصات والمشتريات: تحديد آلية العمل الميداني وشروط الترخيص ومعايير الأداء القابلة للقياس.",
        "Формируем техническую основу тендерной документации: регламент работ на площадке, требования к лицензиям и измеримые KPI подрядчика.",
    )
    toc = [
        T("Amaç, kapsam ve sorumluluk sınırları", "Purpose, scope and operational boundaries", "الغرض والنطاق وحدود المسؤولية", "Цель, объём и границы ответственности"),
        T("Teknik ve mevzuat tanımları", "Technical and regulatory definitions", "التعاريف الفنية والنظامية", "Технические и нормативные определения"),
        T("Dayanak mevzuat ve standartlar", "Legal basis and applicable standards", "السند النظامي والمعايير المطبّقة", "Нормативная база и стандарты"),
        T("Atık türleri, kodları ve tahmini akışlar", "Waste types, EWC codes and stream profiles", "أنواع النفايات ورموزها والتدفّقات", "Виды, коды и профили потоков отходов"),
        T("Toplama sıklığı, ekipman ve konteyner standartları", "Collection frequency, fleet and container standards", "وتيرة الجمع ومعايير المعدات والحاويات", "График вывоза, техника и стандарты тары"),
        T("Personel yetkinliği ve lisans şartları", "Personnel qualifications and licensing rules", "كفاءة الطاقم واشتراطات التراخيص", "Квалификация персонала и условия лицензий"),
        T("Kayıt, raporlama ve KPI performans kriterleri", "Records, reporting and measurable KPIs", "السجلات والتقارير ومؤشرات الأداء", "Учёт, отчётность и измеримые KPI"),
        T("İş sağlığı, güvenliği ve çevre önlemleri", "HSE, occupational safety and environmental controls", "الصحة والسلامة المهنية والضوابط البيئية", "Охрана труда, промбезопасность и экология"),
        T("Uygunsuzluk yönetimi ve cezai şart çerçevesi", "Non-conformity handling and penalty framework", "إدارة عدم المطابقة وإطار الجزاءات", "Работа с несоответствиями и санкции"),
        T("İşveren yükümlülükleri ve teknik ekler", "Employer responsibilities and technical annexes", "التزامات صاحب العمل والملاحق الفنية", "Обязанности заказчика и технические приложения"),
    ]

    def body(lang, current, page):
        items = "".join(f"<li>{esc(item[lang])}</li>" for item in toc)
        who = [
            T("Atık hizmeti alımı yapan sanayi ve ticaret işletmeleri", "Industrial and commercial enterprises procuring waste services", "المؤسسات الصناعية والتجارية التي تشتري خدمات النفايات", "Промышленные и коммерческие предприятия"),
            T("Organize Sanayi Bölgesi (OSB) yönetimleri", "Organized Industrial Zone (OIZ) directorates", "إدارات المناطق الصناعية المنظمة", "Управления организованных промзон"),
            T("Belediyeler ve kamu idareleri", "Municipalities and public administrations", "البلديات والهيئات العامة", "Муниципалитеты и ведомства"),
            T("Büyük ölçekli site ve karma proje yönetimleri", "Large-scale residential and mixed-use estate managements", "إدارات المجمّعات السكنية والمشاريع المتكاملة", "Управляющие компании жилых и деловых комплексов"),
            T("Hastane, sağlık yerleşkesi ve otel grupları", "Hospital groups, healthcare campuses and hotel chains", "المستشفيات والمجمّعات الصحية والفنادق", "Медицинские центры и гостиничные сети"),
            T("Yüklenici seçimi ve ihale süreci yürüten tüm kurumlar", "Organizations managing contractor selection and RFQs", "جميع الجهات التي تدير مناقصات اختيار المقاولين", "Заказчики, проводящие тендеры и выбор подрядчиков"),
        ]
        return f"""{hero(page, lang, current, T("Hizmet · Teknik Şartname", "Service · Technical Specifications", "خدمة · المواصفات الفنية", "Услуга · Спецификации")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">
      <div class="pso">
        <article><h2>{esc(T("Sorun", "Challenge", "التحدي", "Проблема")[lang])}</h2><p>{esc(T("Kapsamı belirsiz ihale dosyalarında teklifler aynı hizmet standardını fiyatlamaz ve sözleşme sürecinde anlaşmazlık doğar.", "Vague tender scopes prevent apples-to-apples bid comparisons and create disputes during contract execution.", "تمنع كراسات المناقصات الغامضة مقارنة العروض على أساس موحّد وتولّد خلافات أثناء التنفيذ.", "Размытое ТЗ не позволяет сравнивать заявки на равных и ведёт к спорам при исполнении.")[lang])}</p></article>
        <article><h2>{esc(T("Çözüm", "Solution", "الحل", "Решение")[lang])}</h2><p>{esc(T("Atık kodları, toplama sıklığı, lisans kapsamı ve ölçülebilir raporlama maddeleri tek bir teknik şartnamede birleştirilir.", "Waste codes, frequencies, licensing criteria and measurable reporting clauses are unified in one technical specification.", "تُدمج رموز النفايات وتواتر الجمع ونطاق التراخيص ومعايير التقارير القابلة للقياس في مواصفة فنية واحدة.", "Коды отходов, график, лицензии и измеримая отчётность объединяются в одной технической спецификации.")[lang])}</p></article>
        <article><h2>{esc(T("Sonuç", "Outcome", "النتيجة", "Результат")[lang])}</h2><p>{esc(T("Satın alma birimleri teklifleri şeffaf biçimde karşılaştırır; saha denetimleri sözleşme kriterleriyle birebir izlenir.", "Procurement teams evaluate bids transparently and monitor contractor performance against contract clauses.", "تقارن إدارات المشتريات العروض بشفافية وتراقب الأداء الميداني وفق بنود العقد.", "Отдел закупок прозрачно сравнивает предложения, а контроль на площадке идёт строго по договору.")[lang])}</p></article>
      </div>
      <p>{esc(T("Teknik şartname, idarenin veya tesisin yükleniciden beklediği hizmet kalitesini ve çevre güvenliğini tanımlayan temel belgedir. Eksik teknik tarif hem maliyet kontrolünü zayıflatır hem de mevzuat riskini artırır.", "A technical specification defines the operational standard and environmental compliance expected from the contractor. Incomplete scope definitions weaken cost control and expose the facility to regulatory risk.", "تمثّل المواصفة الفنية الوثيقة الأساسية التي تحدّد مستوى الجودة والسلامة البيئية المطلوبة من المقاول، ويؤدّي نقصها إلى ضعف ضبط التكلفة وارتفاع المخاطر التنظيمية.", "Техническая спецификация задаёт стандарт качества и экологической безопасности подрядчика. Пробелы в описании ослабляют контроль затрат и повышают нормативные риски.")[lang])}</p>
      <h2 id="kim">{esc(T("Kimler İçin Hazırlanır?", "Who It Is Built For", "لمن تُعدّ المواصفة؟", "Для кого разрабатывается")[lang])}</h2>
      <ul>{''.join(f'<li>{esc(x[lang])}</li>' for x in who)}</ul>
      <h2 id="icerik">{esc(T("Şartname Kapsamı", "Core Specification Sections", "نطاق المواصفة الفنية", "Основные разделы спецификации")[lang])}</h2>
      <ul>
        <li>{esc(T("Hizmet kapsamı, tesis sınırları ve operasyon sorumluluk matrisi", "Service scope, facility boundaries and responsibility matrix", "نطاق الخدمة وحدود المنشأة ومصفوفة المسؤوليات", "Объём услуг, границы объекта и матрица ответственности")[lang])}</li>
        <li>{esc(T("Atık Yönetimi Yönetmeliği ve ilgili alt mevzuata uygun hukuki dayanak çerçevesi", "Regulatory alignment with the Waste Management Regulation and sector rules", "الإطار النظامي المتوافق مع لائحة إدارة النفايات واللوائح القطاعية", "Нормативная привязка к регламенту обращения с отходами")[lang])}</li>
        <li>{esc(T("Yürürlükteki atık listesinden tesis akışına özel seçilmiş atık kodları", "Facility-specific waste codes selected from the official waste catalogue", "رموز النفايات المختارة بدقة من القائمة الرسمية وفق تدفّق المنشأة", "Актуальные коды отходов, подобранные под поток предприятия")[lang])}</li>
        <li>{esc(T("Konteyner kapasiteleri, ekipman standartları ve toplama sıklığı planı", "Container capacities, equipment standards and collection frequency schedule", "سعات الحاويات ومعايير المعدات وجدول وتيرة الجمع", "Ёмкость контейнеров, стандарты техники и график вывоза")[lang])}</li>
        <li>{esc(T("Bakanlık çevre lisans kapsamı ve taşıyıcı yetki doğrulama koşulları", "Ministry environmental licence scope and carrier authorization requirements", "اشتراطات التراخيص البيئية وتأهيل الناقلين المعتمدين", "Требования к экологическим лицензиям и допуску перевозчиков")[lang])}</li>
        <li>{esc(T("Raporlama formatı, KPI performans göstergeleri ve uygunsuzluk yaptırımları", "Reporting format, KPI metrics and non-conformity sanction framework", "تنسيق التقارير ومؤشرات الأداء وإطار معالجة المخالفات", "Формат отчётности, KPI и рамка санкций за нарушения")[lang])}</li>
      </ul>
      <h2 id="toc">{esc(T("Örnek Teknik Şartname Yapısı", "Sample Specification Structure", "هيكل نموذجي للمواصفة الفنية", "Типовая структура спецификации")[lang])}</h2>
      <p class="fine">{esc(T("Aşağıdaki başlık sırası, kurumsal atık hizmeti alımlarında uyguladığımız standart teknik şartname mimarisini gösterir.", "The outline below illustrates the standard technical specification architecture we deploy for institutional tenders.", "يوضح التسلسل التالي البنية القياسية لكراسات المواصفات الفنية التي نعتمدها في المشتريات المؤسسية.", "Ниже приведена стандартная архитектура разделов, применяемая при подготовке корпоративных тендеров.")[lang])}</p>
      <ol class="toc">{items}</ol>
      <h2 id="erp">{esc(T("Ölçülebilir Performans ve Almita ERP Uyumu", "Measurable Performance & Almita ERP Alignment", "الأداء القابل للقياس والتوافق مع Almita ERP", "Измеримые KPI и интеграция с Almita ERP")[lang])}</h2>
      <p>{esc(T("Şartnamedeki performans ve raporlama kriterlerini, Almita ERP atık modülünün veri alanlarıyla aynı yapıda kurguluyoruz: toplama sıklığı, eksik tur, kontaminasyon oranı, teslim edilen miktar ve beyan dönemi. Böylece sözleşmedeki yükümlülükler dijital kayıtlarla doğrudan izlenir. Resmî beyanlar tesisin kendi Bakanlık hesabından gerçekleştirilir.", "We align contractual KPIs directly with Almita ERP data fields—collection rounds, missed pickups, contamination, handover quantities and declaration cycles—ensuring full traceability. Official Ministry filings remain under the facility’s own portal account.", "نربط مؤشرات الأداء التعاقدية مباشرة بحقول Almita ERP من حيث الجولات ونسب الخلط وكميات التسليم وفترات الإقرار؛ وتُقدَّم الإقرارات الرسمية عبر حساب المنشأة.", "Договорные KPI выстраиваются в единой структуре с полями Almita ERP: рейсы, пропуски, смешение, объём сдачи и отчётные периоды. Официальные декларации подаёт сама площадка.")[lang])}</p>
      <div class="note"><p>{esc(T("İdari şartname, sözleşme hukuku ve ihale mevzuatı değerlendirmesi kurumun kendi hukuk ve satın alma birimleri tarafından yürütülür; Almita teknik şartname mimarisini hazırlar.", "Administrative tender documents and contract law reviews remain with the client’s legal and procurement teams; Almita engineers the technical specification.", "تتولى الإدارات القانونية والمشتريات لدى العميل الشروط الإدارية وصياغة العقود، بينما تعدّ ألمیتا المواصفة الفنية المتكاملة.", "Административная часть и юридическая экспертиза остаются за службами заказчика; Almita разрабатывает техническую часть.")[lang])}</p></div>
      <h2>{esc(T("İlgili Çözümler", "Related Solutions", "حلول ذات صلة", "Связанные решения")[lang])}</h2>
      <p><a href="{L(lang, current, "consult")}">{esc(T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг")[lang])}</a> · <a href="{L(lang, current, "erp")}">Almita ERP</a> · <a href="{L(lang, current, "guide_spec")}">{esc(T("Teknik Şartname Rehberi", "Specification Guide", "دليل المواصفات", "Руководство по ТЗ")[lang])}</a></p>
    </article>
    {aside(lang, '<ol><li><a href="#kim">' + esc(T("Hedef Kurumlar", "Target Organizations", "الجهات المستهدفة", "Для кого")[lang]) + '</a></li><li><a href="#icerik">' + esc(T("Kapsam", "Scope", "النطاق", "Содержание")[lang]) + '</a></li><li><a href="#toc">' + esc(T("Bölüm Yapısı", "Structure", "الهيكل", "Структура")[lang]) + '</a></li><li><a href="#erp">' + esc(T("ERP Uyumu", "ERP Alignment", "توافق ERP", "Интеграция с ERP")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Şartname Talebi Oluştur", "Request a Specification", "اطلب إعداد مواصفة", "Заказать спецификацию")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="spec", kind="service", service_name=h1, h1=h1, crumb=T("Şartname", "Specifications", "المواصفات", "Спецификации"),
                title=T("Atık Yönetimi Teknik Şartnamesi | Almita Atık Yönetimi", "Waste Technical Specifications | Almita Waste Management", "المواصفات الفنية لإدارة النفايات | ألمیتا", "Технические спецификации по отходам | Almita"),
                description=T(
                    "Toplama, taşıma, geri kazanım ve bertaraf ihaleleri için ölçülebilir, Almita ERP ile uyumlu teknik şartname hazırlama hizmeti.",
                    "Measurable technical specifications for waste collection, transport, recovery and disposal tenders aligned with Almita ERP.",
                    "إعداد مواصفات فنية قابلة للقياس لمناقصات الجمع والنقل والاسترجاع والتخلص متوافقة مع Almita ERP.",
                    "Разработка измеримых технических спецификаций для тендеров на сбор, перевозку, переработку и удаление с учётом в Almita ERP.",
                ), body=body)


def consult():
    h1 = T("Atık Yönetimi ve Mevzuat Danışmanlığı", "Waste Management & Regulatory Consultancy", "استشارات إدارة النفايات والامتثال", "Экологический консалтинг по отходам")
    lede = T(
        "Atık yönetim planı, yıllık beyan hazırlığı, Sıfır Atık belgelendirme dosyası, yerinde teknik etüt ve kurum içi eğitim süreçlerini tesisinize özel kurguluyoruz.",
        "Tailored waste management plans, annual declaration readiness, Zero-Waste certification files, on-site audits and operational training.",
        "خطط إدارة النفايات، وجاهزية الإقرار السنوي، وملفات شهادة صفر نفايات، والتدقيق الميداني، والتدريب المؤسسي المفصّل لمنشأتكم.",
        "Планы обращения с отходами, подготовка к годовым декларациям, досье «Ноль отходов», аудит площадки и обучение персонала.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("Hizmet · Mevzuat Danışmanlığı", "Service · Regulatory Consultancy", "خدمة · الاستشارات التنظيمية", "Услуга · Консалтинг")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">
      <div class="pso">
        <article><h2>{esc(T("Sorun", "Challenge", "التحدي", "Проблема")[lang])}</h2><p>{esc(T("Beyan takvimleri, geçici depolama süreleri ve Sıfır Atık belgeleri dağınık kaldığında denetimlerde ciddi risk oluşur.", "Fragmented declaration schedules, storage tracking and Zero-Waste records create compliance exposure during inspections.", "يؤدّي تشتّت مواعيد الإقرار ومدد التخزين وسجلات صفر نفايات إلى مخاطر عالية أثناء التفتيش.", "Разрозненные сроки деклараций, хранения и документы «Ноль отходов» создают риски при проверках.")[lang])}</p></article>
        <article><h2>{esc(T("Çözüm", "Solution", "الحل", "Решение")[lang])}</h2><p>{esc(T("Tesisinizin atık envanterine özel yönetim planı, saha inceleme raporu ve ekip eğitimleri eksiksiz hazırlanır.", "We build a custom waste plan, field compliance review and staff training around your site’s actual waste streams.", "نعدّ خطة إدارة مخصّصة لجرد نفاياتكم وتقرير مراجعة ميدانية وتدريبًا متكاملًا للكوادر.", "Формируем план, отчёт аудита и программу обучения строго под фактические отходы вашего предприятия.")[lang])}</p></article>
        <article><h2>{esc(T("Sonuç", "Outcome", "النتيجة", "Результат")[lang])}</h2><p>{esc(T("Tüm yükümlülükler takvime bağlanır; kurumunuz yetkili idareye resmî başvuruları güvenle tamamlar.", "Every obligation is mapped to a clear calendar so your organization submits official applications with full readiness.", "تصبح جميع الالتزامات مضبوطة زمنيًا وتُقدَّم الطلبات الرسمية للجهات المختصة بجاهزية تامة.", "Все обязанности привязаны к календарю, а официальные заявки подаются с полной готовностью.")[lang])}</p></article>
      </div>
      <h2 id="plan">{esc(T("Endüstriyel ve Kurumsal Atık Yönetim Planı", "Facility Waste Management Plan", "خطة إدارة النفايات للمنشآت", "План управления отходами объекта")[lang])}</h2>
      <p>{esc(T("Kaynakta ayrıştırma noktalarını, geçici depolama standartlarını, lisanslı teslim süreçlerini ve kayıt disiplinini tesisinize özel dokümante ediyoruz. Mevcut bir teknik şartname varsa plan aynı terminoloji ve KPI yapısıyla bütünleştirilir.", "We document source separation points, temporary storage standards, licensed handover workflows and recordkeeping protocols tailored to your facility and aligned with your technical specifications.", "نوثّق نقاط الفرز من المصدر ومعايير التخزين المؤقت والتسليم المرخّص ونظام السجلات بما ينسجم مع مواصفاتكم الفنية.", "Документируем точки раздельного сбора, стандарты временного хранения, передачу лицензиатам и порядок учёта в связке с вашими ТЗ.")[lang])}</p>
      <h2 id="beyan">{esc(T("Yıllık Beyan ve Geçici Depolama Yönetimi", "Annual Declarations & Temporary Storage", "الإقرار السنوي وإدارة التخزين المؤقت", "Годовые декларации и временное хранение")[lang])}</h2>
      <p>{esc(T("Atık Yönetimi Yönetmeliği’nin 9. maddesi uyarınca bir önceki yılın atık beyan formu her yıl ocak ayından mart ayı sonuna kadar Bakanlık çevrimiçi uygulamasında onaylanır ve çıktısı beş yıl muhafaza edilir. 13. madde gereği tıbbi atıklar hariç tehlikeli atıklar en fazla altı ay, tehlikesiz atıklar en fazla bir yıl geçici depolanabilir.", "Under Article 9 of the Waste Management Regulation, annual declarations open in January, close at the end of March and must be retained for five years. Under Article 13, excluding medical waste, hazardous waste may be stored temporarily for up to six months and non-hazardous waste for up to one year.", "بموجب المادة 9 من لائحة إدارة النفايات يُعتمد الإقرار السنوي بين يناير ونهاية مارس ويُحفظ خمس سنوات؛ وبموجب المادة 13 يُخزّن الخطِر مؤقتًا 6 أشهر كحد أقصى وغير الخطِر سنة واحدة باستثناء الطبية.", "По статье 9 регламента об отходах декларация подаётся с января до конца марта и хранится пять лет; по статье 13, кроме медотходов, опасные отходы хранятся до 6 месяцев, неопасные — до 1 года.")[lang])}</p>
      <h2 id="sifir">{esc(T("Sıfır Atık Belgelendirme Hazırlığı", "Zero-Waste Certification Readiness", "التأهيل لشهادة صفر نفايات", "Подготовка к сертификации «Ноль отходов»")[lang])}</h2>
      <p>{esc(T("Temel, gümüş, altın ve platin belge seviyeleri için gerekli saha koşullarını ve dokümantasyon dosyasını başvuruya hazır hâle getiriyoruz. Mevzuat uyarınca üst seviye başvurular temel belgeden 24 ay sonra yapılır; resmî belge il müdürlükleri tarafından düzenlenir.", "We prepare both field infrastructure and compliance dossiers for Basic, Silver, Gold and Platinum Zero-Waste levels. Higher-tier applications follow 24 months after the basic certificate, with official certificates issued by Provincial Directorates.", "نجهّز البنية الميدانية وملف الامتثال لمستويات صفر نفايات الأربعة، مع استيفاء مهلة 24 شهرًا للمستويات العليا قبل التقديم للجهة المختصة.", "Готовим площадку и досье для всех четырёх уровней сертификации «Ноль отходов»; заявки на повышенный уровень подаются через 24 месяца после базового.")[lang])}</p>
      <h2 id="diger">{esc(T("Uzmanlık Kapsamındaki Diğer Alanlar", "Additional Advisory Domains", "مجالات استشارية إضافية", "Дополнительные направления")[lang])}</h2>
      <ul>
        <li>{esc(T("Tehlikeli atık, ambalaj atığı, atık yağ, tıbbi atık ve inşaat-yıkıntı atıkları için mevzuata özel ayrıştırma rejimleri", "Stream-specific compliance workflows for hazardous, packaging, waste oil, medical and construction wastes", "أنظمة فرز مخصّصة للنفايات الخطرة والتغليف والزيوت والطبية ومخلفات البناء", "Специализированные схемы для опасных отходов, упаковки, масел, мед- и стройотходов")[lang])}</li>
        <li>{esc(T("ÇED taahhütleri ve çevre izin süreçlerinin atık yönetimi operasyonlarıyla entegrasyonu", "Alignment of EIA commitments and environmental permits with daily waste operations", "ربط التزامات تقييم الأثر البيئي والتصاريح البيئية بالعمليات اليومية للنفايات", "Увязка обязательств ОВОС и экоразрешений с операционным учётом отходов")[lang])}</li>
        <li>{esc(T("MoTAT tehlikeli atık sevkiyat süreçlerinin saha ve kayıt düzeniyle uyumlu kurgulanması", "Field and record alignment with MoTAT hazardous waste shipment tracking workflows", "ضبط إجراءات الشحن الميداني والسجلات مع نظام تتبع النفايات الخطرة MoTAT", "Синхронизация отгрузок и учёта с системой контроля опасных отходов MoTAT")[lang])}</li>
        <li>{esc(T("İç denetim simülasyonları, eksiklik giderme planları ve personele özel operasyonel eğitimler", "Internal compliance audit simulations, corrective action plans and operational staff training", "محاكاة التدقيق الداخلي وخطط المعالجة وبرامج التدريب الميداني للكوادر", "Внутренние аудиты готовности, планы корректирующих мер и инструктажи персонала")[lang])}</li>
      </ul>
      <div class="note"><p>{esc(T("Danışmanlık hizmetlerimiz teknik ve operasyonel hazırlık kapsamındadır; resmî denetim ve belgelendirme yetkisi ilgili Bakanlık ve İl Müdürlüklerine aittir.", "Our consultancy covers technical and operational readiness; official inspections and certificate issuance remain the mandate of competent public authorities.", "تغطي استشاراتنا الجاهزية الفنية والتشغيلية؛ بينما تبقى صلاحية التفتيش وإصدار الشهادات للجهات الحكومية المختصة.", "Консалтинг охватывает техническую и операционную готовность; официальные проверки и выдача сертификатов относятся к компетенции госорганов.")[lang])}</p></div>
    </article>
    {aside(lang, '<ol><li><a href="#plan">' + esc(T("Yönetim Planı", "Waste Plan", "خطة الإدارة", "План обращения")[lang]) + '</a></li><li><a href="#beyan">' + esc(T("Beyan ve Depolama", "Declarations", "الإقرار والتخزين", "Декларации")[lang]) + '</a></li><li><a href="#sifir">' + esc(T("Sıfır Atık", "Zero Waste", "صفر نفايات", "Ноль отходов")[lang]) + '</a></li><li><a href="#diger">' + esc(T("Diğer Alanlar", "Other Scope", "مجالات أخرى", "Другие темы")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Danışmanlık Talebi Oluştur", "Request Consultancy", "اطلب استشارة", "Заказать консалтинг")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="consult", kind="service", service_name=h1, h1=h1, crumb=T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг"),
                title=T("Atık Yönetimi ve Mevzuat Danışmanlığı | Almita", "Waste Management Consultancy | Almita", "استشارات إدارة النفايات | ألمیتا", "Консалтинг по отходам | Almita"),
                description=T(
                    "Atık yönetim planı, yıllık beyan hazırlığı, Sıfır Atık dosyası, yerinde teknik etüt ve ekip eğitimleri.",
                    "Waste management plans, annual declaration readiness, Zero-Waste files, on-site audits and staff training.",
                    "خطط إدارة النفايات وجاهزية الإقرار السنوي وملفات صفر نفايات والتدقيق الميداني والتدريب.",
                    "Планы обращения с отходами, подготовка к декларациям, досье «Ноль отходов», выездные аудиты и обучение.",
                ), body=body)


def impl():
    h1 = T("Anahtar Teslim Saha Kurulumu ve Uygulama", "Turnkey Field Deployment & Operations", "التجهيز والتنفيذ الميداني المتكامل", "Полевое внедрение под ключ")
    lede = T(
        "Kaynakta toplama ve ayrıştırma altyapısını kuruyor, Sıfır Atık yerleşim standartlarını sahaya uyguluyor ve lisanslı bertaraf koordinasyonunu yönetiyoruz.",
        "We deploy source-sorting infrastructure, establish Zero-Waste site layouts and manage end-to-end coordination with licensed recovery partners.",
        "نؤسّس البنية التحتية للجمع والفرز من المصدر، ونطبّق معايير صفر نفايات ميدانيًا، وندير التنسيق مع الشركات المرخّصة.",
        "Развёртываем инфраструктуру раздельного сбора, внедряем схему «Ноль отходов» на объекте и координируем лицензированный вывоз.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("Hizmet · Saha Uygulama", "Service · Field Deployment", "خدمة · التنفيذ الميداني", "Услуга · Внедрение")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">
      <div class="pso">
        <article><h2>{esc(T("Sorun", "Challenge", "التحدي", "Проблема")[lang])}</h2><p>{esc(T("Kağıt üzerinde kalan planlar sahada doğru konteyner yerleşimine ve düzenli sevkiyat disiplinine dönüşmez.", "Plans left on paper fail to translate into clear sorting stations and reliable haulage routines on site.", "الخطط التي تبقى على الورق لا تتحوّل إلى محطات فرز واضحة وانضباط فعلي في التسليم.", "Планы на бумаге не превращаются в рабочие точки сбора и чёткий график вывоза без полевого внедрения.")[lang])}</p></article>
        <article><h2>{esc(T("Çözüm", "Solution", "الحل", "Решение")[lang])}</h2><p>{esc(T("Saha yerleşimi, personel eğitimi ve lisanslı firma koordinasyonu tek bir uygulama ekibi tarafından devreye alınır.", "Site layout, crew training and licensed contractor coordination are executed together by one engineering team.", "يتولّى فريق واحد تنفيذ الترتيب الميداني وتدريب الطاقم وتنسيق الشركات المرخّصة.", "Схему площадок, обучение персонала и координацию лицензиатов запускает единая команда.")[lang])}</p></article>
        <article><h2>{esc(T("Sonuç", "Outcome", "النتيجة", "Результат")[lang])}</h2><p>{esc(T("Saha operasyonu ile dijital kayıt birebir örtüşür; taşıma ve bertaraf yetkili lisanslı firmalarla şeffaf yürür.", "Field reality matches digital records while licensed carriers handle transport and recovery transparently.", "يتطابق الواقع الميداني مع السجلات الرقمية بينما تتولّى الجهات المرخّصة النقل والتدوير بشفافية.", "Фактическая работа на площадке совпадает с цифровым учётом при прозрачном взаимодействии с лицензиатами.")[lang])}</p></article>
      </div>
      <h2 id="kur">{esc(T("Sahada Kurduğumuz Altyapı", "On-Site Infrastructure Scope", "نطاق التجهيز الميداني", "Что развёртываем на объекте")[lang])}</h2>
      <ul>
        <li>{esc(T("Atık türüne göre kaynakta toplama noktaları ve iç lojistik akışı", "Source-level collection stations and internal waste logistics flow", "نقاط الجمع من المصدر وتدفّق اللوجستيات الداخلية للنفايات", "Станции раздельного сбора и внутренняя логистика потоков")[lang])}</li>
        <li>{esc(T("Geçici depolama alanlarının mevzuata uygun fiziksel düzeni ve etiketleme sistemi", "Compliant physical zoning and regulatory labelling for temporary storage areas", "التخطيط الفيزيائي ونظام الترميز لمناطق التخزين المؤقت وفق اللوائح", "Оснащение и маркировка зон временного хранения по требованиям норм")[lang])}</li>
        <li>{esc(T("Sıfır Atık yerleşimi: renk kodlu yönlendirme, istasyon konumlandırma ve birim sorumlulukları", "Zero-Waste deployment: colour-coded signage, station placement and zone ownership", "تجهيز صفر نفايات: التوجيه اللوني وتوزيع المحطات ومسؤوليات الأقسام", "Схема «Ноль отходов»: цветовая навигация, расстановка и зоны ответственности")[lang])}</li>
        <li>{esc(T("Saha personelinin günlük operasyon talimatları ve uygulamalı iş başı eğitimleri", "Daily SOPs and hands-on operational training for site cleaning and facility teams", "تعليمات التشغيل اليومية والتدريب العملي لفرق الموقع والنظافة", "Ежедневные регламенты и практическое обучение персонала площадки")[lang])}</li>
      </ul>
      <p>{esc(T("Ekipman ve konteyner seçimleri marka bağımsız olarak tesisinizin atık hacmi, alan mimarisi ve güvenlik gereksinimlerine göre belirlenir.", "Equipment and container specifications are selected independently based on your waste volumes, spatial layout and safety requirements.", "يتم اختيار المعدات والحاويات باستقلالية تامة وفق أحجام النفايات ومساحة المنشأة ومعايير السلامة.", "Оборудование и тара подбираются независимо — под фактические объёмы, планировку и требования безопасности.")[lang])}</p>
      <h2 id="lisans">{esc(T("Lisanslı Taşıma ve Bertaraf Koordinasyonu", "Licensed Carrier & Recovery Coordination", "تنسيق النقل والتخلص المرخّص", "Координация лицензированного вывоза")[lang])}</h2>
      <p>{esc(T("Atıkların taşınması, geri kazanımı ve bertarafı Çevre, Şehircilik ve İklim Değişikliği Bakanlığı’ndan lisanslı kuruluşlar tarafından gerçekleştirilir. Almita; teslim koşullarının şartnameye uygunluğunu denetler, lisans kapsamlarını doğrular ve iki taraflı kantar/UATF mutabakatını yönetir.", "Licensed firms carry out transport, recovery and disposal. Almita oversees handover compliance against contract specifications, verifies licence scopes and reconciles weighbridge and UATF records.", "تتولّى الشركات المرخّصة النقل والاسترجاع والتخلص، بينما تشرف ألمیتا على مطابقة التسليم والتحقق من التراخيص ومطابقة القيود.", "Вывоз, переработку и утилизацию выполняют лицензированные компании. Almita контролирует соответствие ТЗ, проверяет лицензии и сверяет весовые и UATF-документы.")[lang])}</p>
      <div class="note"><p>{esc(T("Anahtar teslim modelimiz; saha kurulumu, operasyonel standartlaştırma, eğitim ve lisanslı çözüm ortağı koordinasyonunu kapsar.", "Our turnkey model encompasses physical setup, operational standardization, training and licensed-partner coordination.", "يشمل نموذجنا المتكامل التجهيز الميداني وتوحيد معايير التشغيل والتدريب وتنسيق الشركاء المرخّصين.", "Формат «под ключ» объединяет оснащение площадок, стандартизацию процессов, обучение и координацию лицензированных подрядчиков.")[lang])}</p></div>
    </article>
    {aside(lang, '<ol><li><a href="#kur">' + esc(T("Saha Altyapısı", "Infrastructure", "البنية التحتية", "Инфраструктура")[lang]) + '</a></li><li><a href="#lisans">' + esc(T("Lisanslı Koordinasyon", "Coordination", "التنسيق المرخّص", "Координация")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Saha Keşfi Planla", "Schedule a Site Review", "جدول معاينة ميدانية", "Запланировать аудит")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="impl", kind="service", service_name=h1, h1=h1, crumb=T("Uygulama", "Delivery", "التنفيذ", "Внедрение"),
                title=T("Anahtar Teslim Atık Yönetimi Uygulaması | Almita", "Turnkey Waste Management Deployment | Almita", "التجهيز والتنفيذ الميداني للنفايات | ألمیتا", "Полевое внедрение под ключ | Almita"),
                description=T(
                    "Kaynakta toplama ve ayrıştırma kurulumu, Sıfır Atık yerleşimi, personel eğitimi ve lisanslı firma koordinasyonu.",
                    "On-site sorting infrastructure, Zero-Waste layout deployment, staff training and licensed carrier coordination.",
                    "تأسيس منظومة الجمع والفرز وترتيب صفر نفايات وتدريب الفرق وتنسيق الشركات المرخّصة.",
                    "Оснащение раздельного сбора, схема «Ноль отходов», обучение персонала и координация лицензиатов.",
                ), body=body)


def erp():
    h1 = T("Almita ERP Atık Yönetimi Modülü", "Almita ERP Waste Management Module", "وحدة إدارة النفايات في Almita ERP", "Модуль управления отходами Almita ERP")
    lede = T(
        "Geçici depolama sürelerini, alıcı lisans kapsamını ve yıllık beyan taslaklarını tek yönetim panelinde izleyin. Canlı demo talepleri crmalmita.com üzerinden alınmaktadır.",
        "Monitor temporary storage limits, receiver licence scopes and annual declaration drafts from one unified control panel. Live demos are available via crmalmita.com.",
        "راقبوا مدد التخزين المؤقت ونطاق تراخيص المستلمين ومسودات الإقرار السنوي من لوحة تحكم واحدة. يُطلب العرض الحي عبر crmalmita.com.",
        "Контролируйте сроки временного хранения, соответствие лицензий и черновики деклараций в единой панели управления. Демо доступно на crmalmita.com.",
    )
    core = [
        (T("Geçici Depolama Süre Sayacı", "Storage Countdown Engine", "عدّاد مدة التخزين المؤقت", "Таймер временного хранения"),
         T("Tehlikeli atıklarda 180 gün, tehlikesiz atıklarda 1 yıl yasal sınırı parti bazında geri sayar; kritik partiler öncelikli sıralanır.", "Counts down the 180-day hazardous and 1-year non-hazardous statutory limits by lot, surfacing oldest batches first.", "يعدّ تنازليًا مهلة 180 يومًا للنفايات الخطرة وسنة لغير الخطرة حسب الدفعة مع إبراز الدفعات الأقدم.", "Отсчитывает 180 дней для опасных и 1 год для неопасных отходов по партиям, выделяя старые партии.")),
        (T("Lisans Kapsamı Doğrulama", "Licence Scope Verification", "التحقق من نطاق الترخيص", "Контроль объёма лицензии"),
         T("Sevkiyat öncesinde alıcı tesisin çevre lisansında ilgili atık kodunun ve işlem türünün yer alıp almadığını otomatik denetler.", "Automatically validates before dispatch whether the receiving facility’s licence covers the waste code and treatment operation.", "يتحقق تلقائيًا قبل الشحن من تغطية ترخيص المنشأة المستلمة لرمز النفاية ونوع المعالجة.", "Автоматически проверяет до отгрузки наличие кода отхода и операции в лицензии получателя.")),
        (T("UATF ve MoTAT Mutabakatı", "UATF & MoTAT Reconciliation", "مطابقة UATF وMoTAT", "Сверка UATF и MoTAT"),
         T("Sevkiyat fişleri ile MoTAT dışa aktarım kayıtlarını eşleştirir, eksik veya tutarsız kalemleri raporlar.", "Reconciles transport manifests with MoTAT export logs and highlights discrepancies for rapid resolution.", "يطابق مستندات النقل مع مخرجات MoTAT ويرصد أي فروق أو نواقص للمعالجة الفورية.", "Сопоставляет накладные с выгрузками MoTAT и выявляет расхождения до закрытия периода.")),
        (T("Beyan Taslağı ve Yükümlülük Takvimi", "Declaration Drafts & Compliance Calendar", "مسودة الإقرار وتقويم الالتزامات", "Декларации и календарь обязанностей"),
         T("Yıllık atık beyanı taslaklarını ve yaklaşan mevzuat tarihlerini tek operasyon takviminde birleştirir.", "Consolidates annual declaration drafts and recurring statutory deadlines inside one compliance calendar.", "يجمع مسودات الإقرار السنوي ومواعيد الالتزامات الدورية في تقويم تشغيلي واحد.", "Объединяет черновики годовых деклараций и регулярные нормативные сроки в одном календаре.")),
        (T("Konteyner, QR ve Toplama Rotaları", "Containers, QR & Collection Routes", "الحاويات وQR ومسارات الجمع", "Контейнеры, QR и маршруты"),
         T("Saha kaplarının QR envanterini, doluluk oranlarını ve günlük toplama rotalarını tek noktadan yönetir.", "Manages QR-tagged bin inventories, fill-level logs and daily collection routing across sites.", "يدير جرد الحاويات عبر رموز QR ومستويات الامتلاء وجداول مسارات الجمع اليومية.", "Управляет учётом баков по QR, уровнем заполнения и графиками ежедневных маршрутов.")),
    ]
    later = [
        (T("ESG ve Sürdürülebilirlik Raporlama", "ESG & Sustainability Breakdown", "تقارير ESG والاستدامة", "Разрезы ESG и устойчивости"),
         T("GRI 306, ESRS E5 ve Scope 3 Kategori 5 standartlarına hazır atık ve bertaraf kırılım tabloları.", "Structured waste and disposal breakdowns aligned with GRI 306, ESRS E5 and Scope 3 Category 5.", "تقسيمات جاهزة للنفايات والتخلص متوافقة مع GRI 306 وESRS E5 والنطاق 3 الفئة 5.", "Готовые разрезы отходов и способов обращения для GRI 306, ESRS E5 и Scope 3 категории 5.")),
        (T("Akıllı Sensör ve Kantar Entegrasyonu", "Sensor, Weighbridge & Dynamic Routing", "تكامل المستشعرات والقبّان", "Датчики, весы и маршрутизация"),
         T("Doluluk sensörleri, dinamik rota optimizasyonu, kantar fişleri ve yüklenici hakediş takibi.", "IoT fill-level telemetry, dynamic route optimization, weighbridge tickets and contractor billing checks.", "ربط مستشعرات الامتلاء والمسار الديناميكي وتذاكر القبّان ومستخلصات المقاولين.", "Телеметрия заполнения, динамические маршруты, весовые акты и сверка расчётов с подрядчиком.")),
        (T("Sıfır Atık ve GEKAP Analitiği", "Zero-Waste & GEKAP Reporting", "تحليلات صفر نفايات وGEKAP", "Аналитика «Ноль отходов» и GEKAP"),
         T("Aylık Sıfır Atık performans özeti, ambalaj geri kazanım oranları ve GEKAP beyan desteği.", "Monthly Zero-Waste KPI summaries, packaging recovery analytics and GEKAP reporting breakdowns.", "ملخصات شهرية لصفر نفايات وتحليلات استرجاع التغليف وتفصيل إقرار GEKAP.", "Ежемесячные сводки «Ноль отходов», учёт упаковки и выгрузки для GEKAP.")),
    ]
    rows = [
        (T("Veri Bütünlüğü", "Data Integrity", "تكامل البيانات", "Целостность данных"), T("Çoklu dosya ve e-postalara dağılır.", "Scattered across spreadsheets and emails.", "مشتّتة بين ملفات وجداول متفرقة.", "Разбросано по файлам и письмам."), T("Parti bazlı tek merkezi atık sicili.", "Unified lot-level waste ledger.", "سجل مركزي موحّد لكل دفعة وتدفّق.", "Единый централизованный реестр по партиям.")),
        (T("Depolama Süreleri", "Storage Deadlines", "مدد التخزين", "Сроки хранения"), T("Manuel kontrol edilir, gözden kaçabilir.", "Tracked manually with high risk of misses.", "تُتابع يدويًا مع احتمالية السهو.", "Ручной контроль с риском просрочки."), T("Giriş tarihinden otomatik geri sayım ve uyarı.", "Automated countdown from entry date.", "عدّ تنازلي تلقائي وتنبيهات مبكرة.", "Автоматический отсчёт от даты поступления.")),
        (T("Lisans Kontrolü", "Licence Checks", "فحص التراخيص", "Проверка лицензий"), T("Sözleşme eklerinde pasif belge olarak kalır.", "Buried in static contract annexes.", "تبقى في ملاحق العقود دون فحص نشط.", "Хранится в приложениях без контроля."), T("Sevkiyat öncesi kod ve işlem uyumu doğrulaması.", "Pre-dispatch code and operation check.", "مطابقة الرمز والعملية قبل كل شحنة.", "Проверка кода и операции перед отгрузкой.")),
        (T("UATF / MoTAT", "UATF / MoTAT", "UATF / MoTAT", "UATF / MoTAT"), T("Dönem sonunda manuel eşleştirilir.", "Manually reconciled at period close.", "تُطابق يدويًا في نهاية الفترة.", "Сверяется вручную в конце периода."), T("Otomatik CSV mutabakatı ve fark raporu.", "Automated CSV matching and gap flags.", "مطابقة CSV آلية وكشف الفروق فورًا.", "Автоматическая сверка CSV и список расхождений.")),
        (T("Denetim ve Rapor", "Audit & Reporting", "التدقيق والتقارير", "Отчётность"), T("Her denetimde sıfırdan hazırlanır.", "Rebuilt from scratch for every audit.", "يُعاد بناؤه من الصفر عند كل تفتيش.", "Собирается с нуля к каждой проверке."), T("Tek tıkla denetime hazır dönemsel döküm.", "One-click audit-ready period export.", "استخراج تقارير جاهزة للتدقيق بضغطة زر.", "Выгрузка готовых отчётов из единой базы.")),
    ]

    def body(lang, current, page):
        shots = [
            T("Geçici Depolama Geri Sayım Paneli", "Temporary Storage Countdown View", "لوحة العدّ التنازلي للتخزين المؤقت", "Панель отсчёта временного хранения"),
            T("Alıcı Lisans Kapsamı Matrisi", "Receiver Licence Scope Matrix", "مصفوفة نطاق ترخيص المستلم", "Матрица проверки лицензий"),
            T("Yıllık Beyan Taslağı Ekranı", "Annual Declaration Draft View", "شاشة مسودة الإقرار السنوي", "Экран черновика декларации"),
        ]
        shot = "".join(
            f'<figure class="shot"><strong>{esc(T("Arayüz Önizlemesi", "Interface Preview", "معاينة الواجهة", "Превью экрана")[lang])}</strong><p>{esc(s[lang])}</p><figcaption class="fine">{esc(T("Canlı ürün ekran görüntüleri crmalmita.com demo ortamında sunulmaktadır.", "Live product screens are showcased during the crmalmita.com walkthrough.", "تُعرض الشاشات الحية ضمن العرض التوضيحي على crmalmita.com.", "Живые экраны демонстрируются на презентации crmalmita.com.")[lang])}</figcaption></figure>'
            for s in shots
        )
        trs = "".join(
            f"<tr><th scope='row'>{esc(a[lang])}</th><td>{esc(b[lang])}</td><td>{esc(c[lang])}</td></tr>"
            for a, b, c in rows
        )
        return f"""{hero(page, lang, current, "crmalmita.com · Almita ERP", lede[lang])}
    <div class="wrap layout"><article class="prose">
      <p>{esc(T("Geçici depolama günleri, alıcı lisans doğrulamaları ve yıllık beyan taslakları dağınık tablolar yerine tek bir kurumsal kontrol panelinde yönetilir.", "Temporary storage clocks, licence validations and annual declaration drafts are managed in one corporate workspace instead of fragmented spreadsheets.", "تُدار أيام التخزين المؤقت ومطابقة التراخيص ومسودات الإقرارات في مساحة عمل مؤسسية واحدة بدل الجداول المبعثرة.", "Сроки хранения, проверка лицензий и черновики деклараций ведутся в едином корпоративном пространстве вместо разрозненных таблиц.")[lang])}</p>
      <div class="dash" aria-label="{esc(T("Örnek kontrol paneli önizlemesi", "Sample control panel preview", "معاينة لوحة تحكم نموذجية", "Пример панели управления")[lang])}">
        <p class="dash-kicker">{esc(T("Almita ERP · Örnek Kontrol Paneli Önizlemesi", "Almita ERP · Sample Control Panel Preview", "Almita ERP · معاينة لوحة تحكم نموذجية", "Almita ERP · Пример панели управления")[lang])}</p>
        <div class="dash-grid">
          <article><p>{esc(T("Geçici depolama", "Temporary storage", "تخزين مؤقت", "Временное хранение")[lang])}</p><strong>42 {esc(T("gün", "days", "يومًا", "дн.")[lang])}</strong><p>{esc(T("Tehlikeli parti · FIFO", "Hazardous lot · FIFO", "دفعة خطرة · FIFO", "Опасная партия · FIFO")[lang])}</p><div class="meter" role="presentation"><span style="width:72%"></span></div></article>
          <article><p>{esc(T("Lisans kapsamı", "Licence scope", "نطاق الترخيص", "Объём лицензии")[lang])}</p><strong>{esc(T("Eşleşti", "Matched", "مطابق", "Совпало")[lang])}</strong><p>{esc(T("Atık kodu · İşlem türü", "Waste code · Operation", "رمز النفاية · العملية", "Код отхода · Операция")[lang])}</p><p class="dash-ok">{esc(T("Kapsam içi", "Inside scope", "ضمن النطاق", "В объёме")[lang])}</p></article>
          <article><p>{esc(T("Beyan durumu", "Declaration status", "حالة الإقرار", "Статус декларации")[lang])}</p><strong>{esc(T("Taslak", "Draft", "مسودة", "Черновик")[lang])}</strong><p>{esc(T("Dönem verisi · Onaya hazır", "Period data · Ready for review", "بيانات الفترة · جاهز للمراجعة", "Данные периода · Готово")[lang])}</p></article>
        </div>
      </div>
      <h2 id="core">{esc(T("Mevcut Modül Yetkinlikleri", "Core Capabilities Available Today", "القدرات المتاحة اليوم في الوحدة", "Ключевые возможности модуля")[lang])}</h2>
      <div class="feature-grid">{feature_cards(core, CORE_ICONS, lang)}</div>
      <h2 id="later">{esc(T("Geliştirme Yol Haritası", "Product Roadmap", "خارطة التطوير القادمة", "Дорожная карта развития")[lang])}</h2>
      <p>{esc(T("Planlanan ileri analitik ve saha telemetri modülleri aşamalı olarak devreye alınmaktadır.", "Advanced analytics and field telemetry extensions are being rolled out across upcoming releases.", "تُفعَّل وحدات التحليلات المتقدمة والقياس الميداني تباعًا في الإصدارات القادمة.", "Расширенные аналитические и телеметрические функции внедряются поэтапно.")[lang])}</p>
      <div class="feature-grid">{feature_cards(later, LATER_ICONS, lang)}</div>
      <h2 id="excel">{esc(T("Geleneksel Tablo Takibi vs. Almita ERP", "Spreadsheets vs. Almita ERP", "الجداول التقليدية مقابل Almita ERP", "Таблицы и Almita ERP")[lang])}</h2>
      <div class="table-wrap"><table><caption>{esc(T("Operasyonel kontrol, mevzuat uyumu ve denetim hazırlığı karşılaştırması.", "Operational comparison across compliance tracking, data integrity and audit readiness.", "مقارنة تشغيلية في الامتثال وتكامل البيانات والجاهزية للتدقيق.", "Сравнение операционного контроля, точности данных и готовности к проверкам.")[lang])}</caption>
        <thead><tr><th>{esc(T("Süreç Başlığı", "Process Area", "مجال العملية", "Процесс")[lang])}</th><th>Excel</th><th>Almita ERP</th></tr></thead>
        <tbody>{trs}</tbody></table></div>
      <h2 id="shots">{esc(T("Ürün Arayüzü Modülleri", "Product Interface Views", "واجهات المنتج", "Экраны продукта")[lang])}</h2>
      <p class="fine">{esc(T("Canlı sistem ekranları ve tesisinize özel senaryo kurgusu crmalmita.com demo oturumunda paylaşılmaktadır.", "Full interactive interface walkthroughs are provided during your crmalmita.com live demo session.", "تُعرض الشاشات التفاعلية الكاملة خلال جلسة العرض المباشر عبر crmalmita.com.", "Полная демонстрация интерфейсов проводится на живой презентации crmalmita.com.")[lang])}</p>
      <div class="shot-grid">{shot}</div>
      <p><a class="btn" href="https://crmalmita.com" rel="noopener noreferrer">{esc(T("Canlı Demo Talep Et", "Request a Live Demo", "اطلب عرضًا مباشرًا", "Запросить живое демо")[lang])}</a></p>
    </article>
    {aside(lang, '<ol><li><a href="#core">' + esc(T("Mevcut Yetkinlikler", "Core Features", "القدرات الحالية", "Функции модуля")[lang]) + '</a></li><li><a href="#later">' + esc(T("Yol Haritası", "Roadmap", "خارطة الطريق", "Дорожная карта")[lang]) + '</a></li><li><a href="#excel">' + esc(T("ERP Karşılaştırması", "Comparison", "مقارنة", "Сравнение")[lang]) + '</a></li><li><a href="#shots">' + esc(T("Arayüz Modülleri", "Interface Views", "الواجهات", "Экраны")[lang]) + '</a></li></ol>', "https://crmalmita.com", "crmalmita.com · Demo")}
    </div>{finish(lang, current)}"""

    return dict(key="erp", kind="software", h1=h1, crumb=T("ERP modülü", "ERP module", "وحدة ERP", "Модуль ERP"),
                title=T("Almita ERP Atık Yönetimi Modülü | Almita", "Almita ERP Waste Module | Almita", "وحدة نفايات Almita ERP | ألمیتا", "Модуль отходов Almita ERP | Almita"),
                description=T(
                    "Geçici depolama geri sayımı, alıcı lisans kontrolü, UATF/MoTAT mutabakatı, yükümlülük takvimi ve konteyner yönetimi.",
                    "Storage countdowns, licence scope validation, UATF/MoTAT reconciliation, compliance calendar and route tracking.",
                    "عدّ التخزين ومطابقة التراخيص ومطابقة UATF/MoTAT وتقويم الالتزامات وإدارة الحاويات.",
                    "Таймеры хранения, проверка лицензий, сверка UATF/MoTAT, календарь обязанностей и учёт контейнеров.",
                ), body=body)



CORE_ICONS = [
    '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 10v7l4 2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    '<svg viewBox="0 0 32 32"><path d="M8 15V8h6l2 3h8v12H8z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 20h16" stroke="currentColor" stroke-width="2"/></svg>',
    '<svg viewBox="0 0 32 32"><path d="M7 8h18v12H7z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M11 24h10M16 20v4M10 12h5M10 16h8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    '<svg viewBox="0 0 32 32"><rect x="6" y="7" width="20" height="18" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M6 12h20M12 7v5" stroke="currentColor" stroke-width="2"/></svg>',
    '<svg viewBox="0 0 32 32"><path d="M6 22c4-8 6-8 10 0s6 8 10 0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="11" cy="12" r="2.2" fill="currentColor"/><circle cx="21" cy="12" r="2.2" fill="currentColor"/></svg>',
]
LATER_ICONS = [
    '<svg viewBox="0 0 32 32"><path d="M6 24V10l10-5 10 5v14" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 24v-6h8v6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="3" fill="currentColor"/><path d="M16 6v3M16 23v3M6 16h3M23 16h3M8.5 8.5l2 2M21.5 21.5l2 2M23.5 8.5l-2 2M10.5 21.5l-2 2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    '<svg viewBox="0 0 32 32"><path d="M8 22c2-6 4-9 8-9s6 3 8 9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 6v7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
]

def feature_cards(items, icons, lang):
    parts = []
    for (title, text), icon in zip(items, icons):
        parts.append(
            f'<article class="feature-card"><span class="ico" aria-hidden="true">{icon}</span>'
            f'<h3>{esc(title[lang])}</h3><p>{esc(text[lang])}</p></article>'
        )
    return "".join(parts)


def sectors():
    h1 = T("Sektörlere Göre Atık Yönetimi Çözümleri", "Sector-Specific Waste Management Solutions", "حلول إدارة النفايات حسب القطاع", "Отраслевые решения по управлению отходами")
    lede = T(
        "Her sektörün atık profili, mevzuat eşikleri ve saha dinamikleri farklıdır. Sekiz ana sektörde uçtan uca şartname, danışmanlık ve dijital takip mimarisi sunuyoruz.",
        "Each sector carries distinct waste profiles, regulatory thresholds and operational demands. We deliver integrated specifications, consultancy and digital tracking across eight core sectors.",
        "لكل قطاع تدفّقات نفايات وعُتبات نظامية ومتطلبات تشغيلية خاصة؛ ونقدّم حلولًا متكاملة للمواصفات والاستشارات والتتبع عبر ثمانية قطاعات رئيسية.",
        "Каждая отрасль отличается составом отходов, нормативными порогами и условиями работы. Мы выстраиваем спецификации, консалтинг и цифровой учёт для восьми ключевых секторов.",
    )
    rows = [
        ("sanayi", T("Sanayi ve OSB’ler", "Industry & Organized Industrial Zones", "الصناعة والمناطق الصناعية المنظمة", "Промышленность и промзоны"),
         T("Proses atıkları, üretim ambalajları, endüstriyel atık yağlar, tehlikeli kimyasal kalıntılar ve metal hurda akışları.", "Process residues, industrial packaging, waste oils, hazardous chemical streams and metal scrap.", "مخلفات العمليات الإنتاجية والتغليف الصناعي والزيوت المستعملة والنفايات الكيميائية الخطرة والخردة.", "Технологические остатки, тара, отработанные масла, опасные химические отходы и металлолом."),
         T("Yıllık atık beyanı, geçici depolama süre takibi ve lisanslı teslim zorunludur. Aylık 1.000 kg ve üzeri tehlikeli atıkta İl Müdürlüğü geçici depolama izni gerekir.", "Annual declarations, temporary storage limits and licensed handovers apply; facilities generating ≥1,000 kg/month of hazardous waste require a provincial storage permit.", "تُطبَّق التزامات الإقرار السنوي ومهل التخزين والتسليم المرخّص؛ وعند توليد 1000 كغ شهريًا فأكثر من الخطِر يلزم إذن تخزين مؤقت.", "Обязательны годовая декларация, контроль сроков и сдача лицензиатам; от 1000 кг/мес опасных отходов нужно разрешение на хранение."),
         T("Tehlikeli/tehlikesiz saha ayrıştırma projesi, teknik şartname hazırlığı ve Almita ERP’de 180 gün geri sayım kontrolü.", "Hazardous/non-hazardous site zoning, contractor technical specifications and 180-day storage countdown tracking in Almita ERP.", "تخطيط مناطق الفرز، وصياغة المواصفة الفنية، وتتبع عدّاد الـ 180 يومًا ولوائح التراخيص عبر Almita ERP.", "Разметка зон сортировки, тендерная спецификация и контроль 180-дневного срока хранения в Almita ERP.")),
        ("otel", T("Oteller ve Turizm Tesisleri", "Hotels & Hospitality Resorts", "الفنادق والمنشآت السياحية", "Отели и курортные комплексы"),
         T("Ambalaj atıkları, mutfak ve gıda organikleri, bitkisel atık yağlar ile kat hizmetlerinden çıkan karışık atık akışları.", "Packaging streams, kitchen organics, used cooking oil and housekeeping waste across peak occupancy.", "نفايات التغليف والمخلفات العضوية للمطابخ وزيت القلي المستعمل وتدفّقات الغرف والضيافة.", "Упаковка, пищевые отходы кухни, отработанное фритюрное масло и отходы номерного фонда."),
         T("2021 Sıfır Atık değişikliği uyarınca 250 oda ve üzeri konaklama tesisleri üst seviye belge kapsamındadır; diğer tesisler Ek-1 takvimine göre değerlendirilir.", "Under the 2021 Zero-Waste amendment, lodging facilities with 250+ rooms fall under higher-tier certification; smaller sites follow Annex 1 schedules.", "بموجب تعديل صفر نفايات 2021 تخضع المنشآت الفندقية من 250 غرفة فأكثر للمستوى الأعلى للشهادة، بينما تُقيَّم الأصغر وفق جدول الملحق 1.", "По поправке 2021 года отели от 250 номеров подлежат повышенному уровню «Ноль отходов»; меньшие объекты оцениваются по Приложению 1."),
         T("Arka alan ve mutfak ayrıştırma kurulumu, sezonluk toplama şartnamesi, ekip eğitimi ve aylık Sıfır Atık veri disiplini.", "Back-of-house sorting setup, seasonal collection specifications, staff training and monthly Zero-Waste reporting.", "تجهيز نقاط الفرز الخلفية، وإعداد مواصفات الجمع الموسمي، وتدريب الطواقم وضبط تقارير صفر نفايات الشهرية.", "Оснащение хоззон, сезонные ТЗ на вывоз, обучение персонала и ежемесячный учёт «Ноль отходов».")),
        ("hastane", T("Hastaneler ve Sağlık Kurumları", "Hospitals & Healthcare Campuses", "المستشفيات والمؤسسات الصحية", "Больницы и медицинские центры"),
         T("Enfeksiyöz ve kesici-delici tıbbi atıklar, tehlikeli laboratuvar/eczane kimyasalları, ambalaj ve genel nitelikli atıklar.", "Infectious and sharps medical waste, hazardous lab/pharmacy streams, clean packaging and general waste.", "النفايات الطبية المعدية والحادة، والكيماويات المخبرية والصيدلانية الخطرة، والتغليف والنفايات العامة.", "Инфекционные и острые медотходы, опасные отходы лабораторий и аптек, упаковка и общие потоки."),
         T("Tıbbi atıklar genel geçici depolama sürelerinin dışındadır; doğrudan Tıbbi Atıkların Kontrolü Yönetmeliği hükümlerine göre yönetilir.", "Medical waste sits outside standard 6-month/1-year rules and is governed strictly by the Medical Waste Control Regulation.", "تخضع النفايات الطبية لأحكام لائحة التحكم بالنفايات الطبية المستقلة ولا تندرج ضمن مهل التخزين المؤقت العامة.", "Медицинские отходы регулируются отдельным профильным регламентом и не подпадают под общие сроки 6 месяцев и 1 года."),
         T("Bölüm bazlı ayrıştırma protokolleri, güvenli geçici depo düzeni, personel eğitimi ve lisanslı bertaraf ihale şartnamesi.", "Department-level segregation protocols, secure depot layout, staff training and licensed disposal tender specifications.", "بروتوكولات الفرز حسب الأقسام، وتنظيم المستودع المؤقت الآمن، وتدريب الطاقم ومواصفات التخلص المرخّص.", "Протоколы сортировки по отделениям, безопасные склады, инструктаж персонала и ТЗ на лицензированный вывоз.")),
        ("okul", T("Okullar ve Üniversiteler", "Schools & University Campuses", "المدارس والجامعات", "Школы и университеты"),
         T("Kağıt, ambalaj, yemekhane organik atıkları ile teknik atölye ve laboratuvarlardan kaynaklanan özel atıklar.", "Paper, packaging, cafeteria organics plus specialized residues from technical workshops and laboratories.", "الورق والتغليف ونفايات المطاعم العضوية إضافة إلى مخلفات الورش والمختبرات العلمية.", "Бумага, упаковка, органика столовых, а также специализированные отходы мастерских и лабораторий."),
         T("2021 değişikliği üniversiteleri üst seviye Sıfır Atık belgesi yükümlüleri arasında sayar; okullar Ek-1 geçiş takvimine göre ele alınır.", "The 2021 regulation names universities among higher-tier Zero-Waste certificate obligors; schools follow the Annex 1 rollout schedule.", "تُعدّ الجامعات ضمن الجهات الملزَمة بشهادة المستوى الأعلى لصفر نفايات، فيما تُتابع المدارس وفق جدول الملحق 1.", "По регламенту 2021 года вузы обязаны получать повышенный уровень «Ноль отходов»; школы идут по графику Приложения 1."),
         T("Fakülte ve bina bazlı Sıfır Atık istasyonları, sorumlu atamaları, farkındalık eğitimleri ve dijital veri konsolidasyonu.", "Building-wide Zero-Waste station design, unit ownership, campus training and consolidated compliance records.", "تصميم محطات صفر نفايات للمباني، وتحديد مسؤولي الوحدات، والتدريب وتوحيد سجلات الامتثال.", "Станции «Ноль отходов» по корпусам, распределение ответственности, обучение и единый учёт.")),
        ("site", T("Site ve Konut Yönetimleri", "Residential Estates & Complexes", "إدارات المجمّعات السكنية", "Жилые комплексы и УК"),
         T("Evsel ambalajlar, organik atıklar, hacimli eşya atıkları ve bakım-onarım kaynaklı inşaat kalıntıları.", "Household packaging, organics, bulky household items and maintenance-related minor debris.", "نفايات التغليف المنزلي والمخلفات العضوية والنفايات كبيرة الحجم ومخلفات الصيانة والترميم.", "Бытовая упаковка, органика, крупногабаритные отходы и мелкий строительный мусор после ремонта."),
         T("Konut siteleri ölçeğine göre belediye toplama sistemiyle entegre veya müstakil Sıfır Atık belgesi yükümlülüklerine tabidir.", "Depending on scale, residential estates integrate with municipal collection or fall under dedicated Zero-Waste certification thresholds.", "تخضع المجمّعات السكنية، تبعًا لحجمها، لنظام الجمع البلدي أو لمتطلبات شهادة صفر نفايات المستقلة وفق الملحق النافذ.", "В зависимости от масштаба ЖК интегрируются с муниципальным вывозом либо оформляют собственный сертификат «Ноль отходов»."),
         T("Ortak alan atık noktalarının kurulumu, sakin bilgilendirme materyalleri ve taşeron toplama hizmet şartnamesi.", "Common-area collection point design, resident guidance signage and contractor service specifications.", "تأسيس نقاط الجمع في المناطق المشتركة، ولوحات إرشاد السكان، وكراسة مواصفات مقاولي الجمع.", "Оснащение общих точек сбора, памятки для жителей и техническое задание для подрядчика по вывозу.")),
        ("belediye", T("Belediyeler ve Kamu İdareleri", "Municipalities & Public Authorities", "البلديات والهيئات العامة", "Муниципалитеты и госорганы"),
         T("Kentsel evsel atıklar, ayrı toplanan ambalajlar, aktarma istasyonu ve bertaraf hizmet alımı süreçleri.", "Municipal solid waste, source-separated packaging, transfer operations and disposal service procurement.", "النفايات البلدية، والتغليف المفروز من المصدر، ومحطات التحويل وعقود خدمات الجمع والتخلص.", "ТКО, раздельный сбор упаковки, перегрузочные станции и закупка услуг по вывозу и утилизации."),
         T("2021 değişikliği il belediyelerini ve nüfusu 50.000’in üzerindeki ilçe belediyelerini üst seviye Sıfır Atık belgesi kapsamında konumlandırır.", "The 2021 amendment places provincial and >50,000-population district municipalities under higher-tier Zero-Waste certification.", "تُعدّ بلديات المحافظات وبلديات الأقضية فوق 50 ألف نسمة ملزَمة بشهادة المستوى الأعلى وفق تعديل 2021.", "Поправка 2021 года относит областные муниципалитеты и районы от 50 000 жителей к повышенному уровню сертификации."),
         T("Ölçülebilir KPI’lar içeren ihale teknik şartnamesi, araç-ekipman standartları ve yüklenici performans raporlama modeli.", "KPI-driven tender specifications, fleet/equipment standards and structured contractor performance reporting.", "كراسات مواصفات فنية بمؤشرات أداء قابلة للقياس، ومعايير المركبات والمعدات ونموذج مراقبة أداء المقاولين.", "Тендерные ТЗ с измеримыми KPI, требования к автопарку и регулярная отчётность подрядчиков.")),
        ("santiye", T("İnşaat ve Altyapı Şantiyeleri", "Construction & Infrastructure Sites", "مواقع البناء والبنية التحتية", "Строительные площадки"),
         T("Hafriyat toprağı, inşaat ve yıkıntı atıkları, şantiye ambalajları, boya-kimyasal kalıntıları ve hurda metaller.", "Excavation soil, construction and demolition debris, site packaging, coating residues and scrap metal.", "تربة الحفر، ومخلفات البناء والهدم، وتغليف الموقع، وبقايا الدهانات والكيماويات، والخردة المعدنية.", "Вынутый грунт, строительный и демонтажный лом, упаковка, остатки ЛКМ и металлолом."),
         T("Hafriyat ve inşaat-yıkıntı atıkları için belediye taşıma-kabul belgesi ve yetkili taşıyıcı izinleri ayrı mevzuat rejimiyle denetlenir.", "Excavation and C&D streams follow dedicated municipal haulage-acceptance permits and authorized carrier controls.", "تخضع تربة الحفر ومخلفات البناء لوثائق النقل والقبول البلدية وتصاريح الناقلين المعتمدين وفق لائحتها الخاصة.", "Грунт и строительные отходы контролируются по отдельному регламенту с муниципальными разрешениями на перевозку и приёмку."),
         T("Şantiye taşeron şartnamesi, geçici ayrıştırma sahası yerleşimi, tehlikeli kalıntı izolasyonu ve sevk kayıt disiplini.", "Subcontractor tender clauses, temporary sorting yard layout, hazardous residue isolation and dispatch logging.", "مواصفات المقاولين الفرعيين، وتخطيط ساحة الفرز المؤقتة، وعزل المخلفات الخطرة وضبط سجلات النقل.", "ТЗ для субподрядчиков, разметка площадки сортировки, изоляция опасных остатков и журнал рейсов.")),
        ("avm", T("AVM ve İş Merkezleri", "Shopping Malls & Business Plazas", "المراكز التجارية وأبراج المكاتب", "ТЦ и бизнес-центры"),
         T("Mağaza ambalajları, yeme-içme katı organikleri, ofis kağıtları, bitkisel yağlar ve elektronik atıklar.", "Retail packaging, food-court organics, office paper, used cooking oil and e-waste streams.", "تغليف المتاجر، والنفايات العضوية لردهات الطعام، وورق المكاتب، والزيوت المستعملة، والنفايات الإلكترونية.", "Торговая упаковка, органика фудкортов, офисная бумага, масла и электроника."),
         T("Alışveriş merkezleri 2021 değişikliği kapsamında üst seviye Sıfır Atık belgesi yükümlüleri arasındadır; plazalar ortak yönetimle belgelenebilir.", "Shopping malls fall under higher-tier Zero-Waste certification; multi-tenant office plazas may certify under shared management.", "تخضع مراكز التسوق للمستوى الأعلى للشهادة، ويمكن لمجمّعات المكاتب المشتركة التقدّم ضمن إدارة موحّدة.", "ТЦ обязаны получать повышенный уровень «Ноль отходов»; бизнес-центры могут сертифицироваться через единую УК."),
         T("Kiracı ve mağaza teslim kuralları, ortak alan istasyon yerleşimi, hizmet alımı şartnamesi ve merkezi beyan takibi.", "Tenant handover rules, common-area station design, contractor tender specs and centralized declaration tracking.", "ضوابط تسليم المستأجرين، وترتيب محطات المناطق المشتركة، ومواصفات عقود الخدمة والمتابعة المركزية للإقرار.", "Регламент сдачи для арендаторов, оснащение общих зон, ТЗ подрядчикам и централизованный учёт.")),
    ]

    def body(lang, current, page):
        blocks = []
        sector_cta = T("Bu sektör için ön değerlendirme iste →", "Request assessment for this sector →", "اطلب تقييمًا لهذا القطاع ←", "Запросить оценку для отрасли →")
        for idx, (sid, title, wastes, duties, help_) in enumerate(rows, start=1):
            photo = SECTOR_PHOTO[sid]
            blocks.append(f"""<section id="{sid}" class="sector-card">
        <div class="sector-card-head">
          <div class="sector-card-media">{picture(current, photo, title[lang], sizes="(max-width:800px) 100vw, 320px", eager=(idx == 1))}</div>
          <div class="sector-card-title"><p class="card-index">0{idx}</p><h2>{esc(title[lang])}</h2></div>
        </div>
        <div class="sector-pillars">
          <div class="pillar"><h3>{esc(T("Tipik Atık Akışı", "Typical Waste Streams", "تدفّقات النفايات", "Типичные отходы")[lang])}</h3><p>{esc(wastes[lang])}</p></div>
          <div class="pillar"><h3>{esc(T("Mevzuat Odağı", "Regulatory Focus", "التركيز التنظيمي", "Нормативный фокус")[lang])}</h3><p>{esc(duties[lang])}</p></div>
          <div class="pillar pillar-accent"><h3>{esc(T("Almita Çözümü", "Almita Solution", "حل ألمیتا", "Решение Almita")[lang])}</h3><p>{esc(help_[lang])}</p></div>
        </div>
        <div class="sector-card-foot"><a class="text-link" href="{L(lang, current, "assess")}">{esc(sector_cta[lang])}</a></div>
      </section>""")
        nav = "".join(f'<li><a href="#{sid}">{esc(title[lang])}</a></li>' for sid, title, *_ in rows)
        jump = "".join(f'<a href="#{sid}">{esc(title[lang])}</a>' for sid, title, *_ in rows)
        return f"""{hero(page, lang, current, T("Sektörel Uzmanlık", "Sector Expertise", "الخبرة القطاعية", "Отраслевая экспертиза")[lang], lede[lang])}
    <nav class="sector-jump" aria-label="{esc(UI_ON(lang))}"><div class="wrap sector-jump-list">{jump}</div></nav>
    <div class="wrap layout"><div class="sector-stack">{''.join(blocks)}</div>
    <aside class="aside"><h2>{esc(UI_ON(lang))}</h2><ul>{nav}</ul><a class="btn" href="{L(lang, current, "assess")}">{esc(T("Ön Değerlendirme Talep Et", "Request Assessment", "اطلب تقييمًا أوّليًا", "Запросить оценку")[lang])}</a></aside>
    </div>{finish(lang, current)}"""

    return dict(key="sectors", kind="page", h1=h1, crumb=T("Sektörler", "Sectors", "القطاعات", "Отрасли"),
                title=T("Sektörlere Göre Atık Yönetimi | Almita Atık Yönetimi", "Sector Waste Management Solutions | Almita", "حلول النفايات حسب القطاع | ألمیتا", "Отраслевые решения | Almita"),
                description=T(
                    "Sanayi, OSB, otel, hastane, okul, site, belediye, şantiye ve AVM’ler için mevzuat ve atık yönetimi çözümleri.",
                    "Sector-specific waste management frameworks for industry, hotels, hospitals, schools, estates, municipalities and malls.",
                    "حلول إدارة النفايات للمصانع والفنادق والمستشفيات والمدارس والمجمّعات السكنية والبلديات والمراكز التجارية.",
                    "Отраслевые решения для промышленности, отелей, больниц, школ, ЖК, муниципалитетов, строек и ТЦ.",
                ), body=body)


def UI_ON(lang):
    from engine import UI
    return UI["on_this"][lang]


def esg():
    h1 = T("ESG ve Sürdürülebilirlik Atık Verisi", "ESG & Sustainability Waste Data", "بيانات النفايات لتقارير ESG والاستدامة", "Данные об отходах для ESG-отчётности")
    lede = T(
        "Kurumsal atık verilerinizi GRI 306, ESRS E5 ve Scope 3 raporlama standartlarının istediği doğrulanabilir kırılımlara hazır hâle getiriyoruz.",
        "Structuring your facility waste records into auditable splits aligned with GRI 306, ESRS E5 and Scope 3 reporting frameworks.",
        "نهيّئ بيانات النفايات المؤسسية بالتقسيمات المعتمدة لتقارير الاستدامة وفق معايير GRI 306 وESRS E5 والنطاق 3.",
        "Структурируем данные об отходах в проверяемых разрезах для отчётности по стандартам GRI 306, ESRS E5 и Scope 3.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, "GRI 306 · ESRS E5 · Scope 3", lede[lang])}
    <div class="wrap layout"><article class="prose">
      <p>{esc(T("GRI 306 standardı; üretilen, geri kazanıma yönlendirilen ve bertaraf edilen atıkları tehlikeli/tehlikesiz ve tesis içi/dışı kırılımlarında talep eder. ESRS E5 kaynak çıkışlarını, Sera Gazı Protokolü Scope 3 Kategori 5 ise operasyonel atıkların bertaraf yöntemine göre emisyon etkisini esas alır. CSRD ve KGK sürdürülebilirlik raporlama kapsamındaki kurumlar tedarik zinciri ve tesis verilerini bu kırılımda sunmak durumundadır.", "GRI 306 requires generated, diverted and disposed waste split by hazard class and on-site/off-site treatment. ESRS E5 tracks resource outflows, while GHG Protocol Scope 3 Category 5 accounts for operational waste by treatment method—supporting both CSRD and local sustainability disclosures.", "يتطلّب معيار GRI 306 تفصيل النفايات المتولّدة والمحوَّلة والمُوجَّهة للتخلص حسب الخطورة والموقع، بينما يركّز ESRS E5 والنطاق 3 الفئة 5 على طرق المعالجة لدعم تقارير CSRD والاستدامة.", "Стандарт GRI 306 требует детализации образованных, переработанных и удалённых отходов, а ESRS E5 и Scope 3 категории 5 учитывают потоки ресурсов и методы утилизации для отчётности CSRD.")[lang])}</p>
      <h2 id="ne">{esc(T("Raporlama Hazırlık Kapsamımız", "Data Preparation Deliverables", "نطاق تجهيز البيانات", "Что мы подготавливаем")[lang])}</h2>
      <ul>
        <li>{esc(T("Atık türü, tehlike sınıfı, tesis içi/dışı ayrımı ve geri kazanım-bertaraf yöntemi kırılımları", "Structured splits by waste code, hazard classification, location and recovery/disposal method", "تقسيمات دقيقة حسب النوع وفئة الخطورة والموقع وطريقة الاسترجاع أو التخلص", "Разрезы по видам, классу опасности, месту и методу переработки/удаления")[lang])}</li>
        <li>{esc(T("Dönemsel tonaj toplamları, UATF/kantar mutabakatı ve lisanslı alıcı tesis eşleştirmesi", "Period tonnage totals, manifest reconciliation and licensed receiving facility mapping", "إجماليات الفترات ومطابقة مستندات النقل وربط المنشآت المستلمة المرخّصة", "Итоговые объёмы за период, сверка накладных и привязка к лицензиатам")[lang])}</li>
        <li>{esc(T("Sürdürülebilirlik raporlarına doğrudan aktarılabilir denetim izli veri tabloları", "Audit-trailed summary tables ready for sustainability disclosures (excluding third-party assurance)", "جداول ملخصة جاهزة للإدراج في تقارير الاستدامة مع مسار تدقيق واضح", "Сводные таблицы с прослеживаемостью для включения в нефинансовую отчётность")[lang])}</li>
      </ul>
      <p>{esc(T("Danışmanlık ekibimiz mevcut atık verilerinizi bugün bu kırılımlarda yapılandırır. Almita ERP’de ise bugünkü çekirdek kayıt ve beyan taslağı modülüne ek olarak otomatik ESG kırılım tabloları yol haritasında yer almaktadır.", "Our advisory team structures your waste datasets in these reporting splits today, while automated ESG breakdowns are on the Almita ERP roadmap alongside current storage and declaration modules.", "يرتّب فريق الاستشارات بياناتكم بهذه التقسيمات اليوم، فيما تتضمن خارطة طريق Almita ERP جداول ESG آلية إلى جانب لوحات التتبع الحالية.", "Наша команда структурирует эти разрезы уже сегодня, а автоматические таблицы ESG включены в дорожную карту Almita ERP.")[lang])}</p>
      <p><a href="{L(lang, current, "erp")}">Almita ERP</a> · <a href="{L(lang, current, "consult")}">{esc(T("Mevzuat Danışmanlığı", "Regulatory Consultancy", "الاستشارات التنظيمية", "Консалтинг")[lang])}</a></p>
    </article>
    {aside(lang, '<ol><li><a href="#ne">' + esc(T("Hazırlık Kapsamı", "Deliverables", "نطاق التجهيز", "Состав данных")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("ESG Raporlama Talebi", "Request ESG Data Setup", "اطلب تجهيز بيانات ESG", "Заказать подготовку ESG")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="esg", kind="service", service_name=h1, h1=h1, crumb=T("ESG", "ESG", "ESG", "ESG"),
                title=T("ESG ve Sürdürülebilirlik Atık Verisi | Almita", "ESG & Sustainability Waste Data | Almita", "بيانات النفايات لـ ESG | ألمیتا", "Данные об отходах для ESG | Almita"),
                description=T(
                    "Kurumsal atık verilerini GRI 306, ESRS E5 ve Scope 3 Kategori 5 raporlama standartlarına uygun kırılımlarda hazırlıyoruz.",
                    "Structuring corporate waste data for GRI 306, ESRS E5 and Scope 3 Category 5 sustainability reporting.",
                    "تجهيز بيانات النفايات المؤسسية وفق متطلبات GRI 306 وESRS E5 والنطاق 3 الفئة 5.",
                    "Подготовка данных об отходах в разрезах GRI 306, ESRS E5 и Scope 3 категории 5.",
                ), body=body)


def pages_a():
    return [home(), spec(), consult(), impl(), erp(), sectors(), esg()]

