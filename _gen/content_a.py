"""Home, services, sectors, ESG."""

from engine import T, esc
from shared import L, SECTOR_PHOTO, aside, finish, hero, picture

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
        "Atık yönetimini şartnameden kayda kadar kuruyoruz.",
        "Waste management, from the specification to the record.",
        "نبني إدارة النفايات من المواصفة حتى السجل.",
        "Выстраиваем управление отходами: от спецификации до учёта.",
    )
    lede = T(
        "Almita Atık Yönetimi, Almita Danışmanlık’ın atık yönetimi markasıdır. Belediye, OSB, sanayi, hastane, otel, okul, site ve şantiye işlerinde aynı hattı kullanırız.",
        "Almita Atık Yönetimi is the waste brand of Almita Danışmanlık (Almita Consulting). Municipalities, industrial zones, plants, hospitals, hotels, schools, estates and construction sites use the same line of work.",
        "ألمیتا لإدارة النفايات هي علامة ألمیتا دانیشمانلك (Almita Consulting). نستخدم الخط نفسه مع البلديات والمناطق الصناعية والمصانع والمستشفيات والفنادق والمدارس والمجمّعات والمواقع الإنشائية.",
        "Almita Atık Yönetimi — марка отходов компании Almita Danışmanlık (Almita Consulting). Один и тот же контур для муниципалитетов, ОСБ, заводов, больниц, отелей, школ, жилых комплексов и строек.",
    )
    position = T(
        "Şartnamesini yazıyoruz, sistemini kuruyoruz, sahada uyguluyoruz, ERP ile izliyoruz.",
        "We write the specification, set up the system, run it on site, and track it in the ERP.",
        "نكتب المواصفة، ونبني النظام، وننفّذه في الموقع، ونتابعه في نظام ERP.",
        "Пишем спецификацию, выстраиваем систему, ведём её на площадке и отслеживаем в ERP.",
    )
    steps = [
        T("Ön görüşme", "First conversation", "لقاء أوّلي", "Первый разговор"),
        T("Saha keşfi", "Site walk", "جولة في الموقع", "Обход площадки"),
        T("Şartname veya plan", "Specification or plan", "مواصفة أو خطة", "Спецификация или план"),
        T("Kurulum ve eğitim", "Installation and training", "تركيب وتدريب", "Монтаж и обучение"),
        T("ERP’ye aktarım", "Handover into the ERP", "نقل إلى ERP", "Перенос в ERP"),
        T("Periyodik izleme ve raporlama", "Periodic monitoring and reporting", "متابعة وتقارير دورية", "Периодический контроль и отчёты"),
    ]
    step_text = [
        T("Tesis türü, atık ve alım mı işletme mi olduğu ayrılır.", "We separate the type of site, the wastes, and whether this is a procurement or an operation.", "نفرّق نوع المنشأة والنفايات: شراء خدمة أم تشغيل.", "Разделяем тип площадки, отходы и задачу: закупка или эксплуатация."),
        T("Atık nerede doğuyor, nerede bekliyor, nereye çıkıyor.", "Where waste starts, where it waits, and where it leaves.", "أين تنشأ النفاية وأين تنتظر وأين تغادر.", "Где отход возникает, где ждёт и откуда уходит."),
        T("Teknik şartname, atık yönetim planı veya sıfır atık düzeni.", "A technical specification, a waste plan, or a zero-waste layout.", "مواصفة فنية أو خطة نفايات أو ترتيب صفر نفايات.", "Техническая спецификация, план отходов или схема «ноль отходов»."),
        T("Toplama, ayrıştırma ve sorumluluk sahada oturur.", "Collection, sorting and responsibility are set on site.", "يُثبَّت الجمع والفرز والمسؤولية في الموقع.", "Сбор, сортировка и ответственность закрепляются на площадке."),
        T("Kayıt, beyan taslağı ve süreler Almita ERP modülüne işlenir.", "Records, a declaration draft and durations go into the Almita ERP module.", "تُدخل السجلات ومسودة الإقرار والمدد في وحدة ERP.", "Записи, черновик декларации и сроки заносятся в модуль ERP."),
        T("Rapor ritmi sürer. Resmî beyanı tesis kendi sisteminden verir.", "The reporting rhythm continues. The facility files the official declaration itself.", "يستمر إيقاع التقارير. الإقرار الرسمي تقدّمه المنشأة من نظامها.", "Ритм отчётности сохраняется. Официальную декларацию подаёт сама площадка."),
    ]
    reasons = [
        (T("Metin ile saha aynı atığı anlatır", "The text and the yard name the same waste", "النص والساحة يسمّيان النفاية نفسها", "Текст и площадка называют один и тот же отход"),
         T("Şartname, plan ve günlük işletme ayrı kalarak birbirini yalanlamasın.", "The specification, the plan and daily work should not contradict each other.", "لا يجوز أن تناقض المواصفة والخطة والعمل اليومي بعضها.", "Спецификация, план и ежедневная работа не должны спорить друг с другом.")),
        (T("Mevzuat, tesisin akışına göre", "The rules, read against the site", "النظام يُقرأ على تدفّق المنشأة", "Нормы читаются по потоку площадки"),
         T("Atık Yönetimi Yönetmeliği, Sıfır Atık Yönetmeliği, beyan ve MoTAT genel liste olarak değil, oluşan atığa göre ele alınır.", "The Waste Management Regulation, the Zero Waste Regulation, declarations and MoTAT are applied to the wastes you actually produce.", "تُطبَّق لائحة إدارة النفايات ولائحة صفر نفايات والإقرارات وMoTAT على النفايات التي تنتجونها فعلًا.", "Положение об отходах, положение о нулевых отходах, декларации и MoTAT применяются к тем отходам, которые у вас реально есть.")),
        (T("Lisansın yerini tutmayız", "We do not stand in for a licence", "لا نحلّ محل الترخيص", "Мы не подменяем лицензию"),
         T("Toplama, taşıma ve geri kazanım, lisansı olan firmalarla yürür. Biz kapsamı, düzeni ve koordinasyonu kurarız.", "Collection, transport and recovery run through licensed firms. We set the scope, the layout and the coordination.", "الجمع والنقل والاسترجاع تجري عبر شركات مرخّصة. نحن نضع النطاق والترتيب والتنسيق.", "Сбор, перевозка и переработка идут через лицензированные фирмы. Мы задаём объём, схему и координацию.")),
        (T("Kayıt ayrı bir araçtır", "The record is a separate tool", "السجل أداة مستقلة", "Учёт — отдельный инструмент"),
         T("Kayıtlar tek yerde durur ve şartnamedeki terimlerle aynı dili konuşur.", "Records stay in one place and use the same terms as the specification.", "تبقى السجلات في مكان واحد وتتكلم لغة المواصفة نفسها.", "Записи лежат в одном месте и говорят на языке спецификации.")),
    ]

    def body(lang, current, page):
        rails = [
            ("01", T("Şartname yazma", "Technical specifications", "كتابة المواصفات", "Технические спецификации"),
             T("Toplama, taşıma, geri kazanım ve bertaraf alımının teknik metni.", "The technical text for collection, transport, recovery and disposal contracts.", "النص الفني لعقود الجمع والنقل والاسترجاع والتخلص.", "Технический текст договоров на сбор, перевозку, переработку и удаление."),
             "spec", T("Şartnameyi aç", "Open specifications", "افتح المواصفات", "К спецификациям")),
            ("02", T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг"),
             T("Plan, beyan, sıfır atık dosyası, inceleme ve eğitim.", "Plans, declarations, the zero-waste file, reviews and training.", "الخطة والإقرار وملف صفر نفايات والفحص والتدريب.", "План, декларации, досье «ноль отходов», осмотр и обучение."),
             "consult", T("Danışmanlığı aç", "Open consultancy", "افتح الاستشارات", "К консалтингу")),
            ("03", T("Uygulama", "Turnkey delivery", "التنفيذ", "Внедрение"),
             T("Toplama düzeni, sıfır atık yerleşimi, lisanslı firma koordinasyonu.", "The collection layout, zero-waste setup, and coordination of licensed firms.", "ترتيب الجمع وترتيب صفر نفايات وتنسيق الشركات المرخّصة.", "Схема сбора, схема «ноль отходов» и координация лицензиатов."),
             "impl", T("Uygulamayı aç", "Open delivery", "افتح التنفيذ", "К внедрению")),
            ("04", T("Dijital takip", "Digital tracking", "تتبع رقمي", "Цифровой учёт"),
             T("Kayıt, beyan taslağı, depolama süresi ve lisans kapsamı Almita ERP’de.", "Records, a declaration draft, storage time and licence scope in Almita ERP.", "السجلات ومسودة الإقرار ومدة التخزين ونطاق الترخيص في ERP.", "Записи, черновик декларации, срок хранения и объём лицензии в ERP."),
             "erp", T("Modülü aç", "Open the module", "افتح الوحدة", "К модулю")),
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
        for sid, title, *_rest in (
            ("sanayi", T("Sanayi ve OSB", "Industry and OSB", "الصناعة", "Промышленность")),
            ("otel", T("Otel", "Hotels", "فنادق", "Отели")),
            ("hastane", T("Hastane", "Hospitals", "مستشفيات", "Больницы")),
            ("okul", T("Okul", "Schools", "مدارس", "Школы")),
            ("site", T("Site", "Estates", "مجمّعات", "Комплексы")),
            ("belediye", T("Belediye", "Municipalities", "بلديات", "Муниципалитеты")),
            ("santiye", T("Şantiye", "Construction", "مواقع بناء", "Стройки")),
            ("avm", T("AVM ve ofis", "Malls and offices", "مراكز ومكاتب", "ТЦ и офисы")),
        ):
            photo = SECTOR_PHOTO[sid]
            tiles.append(
                f'<li><a href="{L(lang, current, "sectors")}#{sid}">{picture(current, photo, "", sizes="(max-width:700px) 100vw, 25vw")}<span>{esc(title[lang])}</span></a></li>'
            )
        return f"""
    <section class="hero-photo">
      <div class="hero-bg">{picture(current, "bales", T("Geri kazanım tesisinde balyalanmış karton", "Baled cardboard at a recovery facility", "كرتون مكبوس في منشأة استرجاع", "Кипы картона на установке переработки")[lang], eager=True)}</div>
      <div class="wrap hero-photo-copy">
      <h1>{esc(h1[lang])}</h1>
      <p class="position">{esc(position[lang])}</p>
      <ul class="value-row">
        <li>{esc(T("Uyum", "Compliance", "امتثال", "Соответствие")[lang])}</li>
        <li>{esc(T("Riskin azalması", "Lower risk", "خفض المخاطر", "Ниже риск")[lang])}</li>
        <li>{esc(T("Maliyet kontrolü", "Cost control", "ضبط التكلفة", "Контроль затрат")[lang])}</li>
        <li>{esc(T("Denetime hazır dosya", "Audit-ready file", "ملف جاهز للتدقيق", "Досье к проверке")[lang])}</li>
      </ul>
      <div class="actions"><a class="btn" href="{L(lang, current, "assess")}">{esc(T("Teklif / Ön değerlendirme iste", "Request a proposal", "اطلب عرضًا أو تقييمًا", "Запросить предложение")[lang])}</a>
      <a class="btn btn-ghost" href="{L(lang, current, "contact")}">{esc(T("Uzmanla görüş", "Talk to a specialist", "تحدث مع مختص", "Поговорить со специалистом")[lang])}</a></div>
      </div>
    </section>
    <section class="trust-band" aria-label="TODO">
      <div class="wrap">
        <p class="todo-inline"><strong>TODO.</strong> {esc(T("Referans logoları, ölçülmüş sonuçlar ve sertifikalar doğrulanmadan yayınlanmaz.", "Logos, measured results and certificates are not published until they are verified.", "لا تُنشر الشعارات والنتائج المقاسة والشهادات قبل التحقق.", "Логотипы, измеренные результаты и сертификаты не публикуются до проверки.")[lang])}</p>
        <ul class="logo-wall">
          <li>TODO</li><li>TODO</li><li>TODO</li><li>TODO</li><li>TODO</li><li>TODO</li>
        </ul>
        <ul class="stat-band">
          <li><strong>TODO</strong><span>{esc(T("Tamamlanan şartname", "Specifications delivered", "مواصفات مُسلَّمة", "Сданные спецификации")[lang])}</span></li>
          <li><strong>TODO</strong><span>{esc(T("İzlenen tesis", "Sites monitored", "منشآت متابعة", "Площадки на контроле")[lang])}</span></li>
          <li><strong>TODO</strong><span>{esc(T("Denetim dosyası", "Audit files", "ملفات تدقيق", "Досье к проверке")[lang])}</span></li>
          <li><strong>TODO</strong><span>{esc(T("Sertifika", "Certificates", "شهادات", "Сертификаты")[lang])}</span></li>
        </ul>
      </div>
    </section>
    <section class="section" id="hat"><div class="wrap">
      <div class="section-head"><p class="section-kicker">01</p><h2>{esc(T("Dört iş, tek hat", "Four kinds of work, one line", "أربعة أعمال، خط واحد", "Четыре работы, одна линия")[lang])}</h2>
      <p>{esc(lede[lang])}</p></div>
      <ol class="rail">{''.join(rail)}</ol>
    </div></section>
    <section class="section section-alt" id="neden"><div class="wrap">
      <div class="section-head"><p class="section-kicker">02</p><h2>{esc(T("Neden bu hat", "Why this line", "لماذا هذا الخط", "Зачем эта линия")[lang])}</h2></div>
      <div class="reason-grid">{''.join(cards)}</div>
    </div></section>
    <section class="section" id="surec"><div class="wrap">
      <div class="section-head"><p class="section-kicker">03</p><h2>{esc(T("Nasıl çalışıyoruz", "How we work", "كيف نعمل", "Как мы работаем")[lang])}</h2>
      <p>{esc(T("Her iş altı adımın hepsini kullanmaz. İhale dosyası şartnamede kalabilir.", "Not every job uses all six steps. A tender file may stop at the specification.", "ليس كل عمل يستخدم الخطوات الست. قد يتوقف ملف المناقصة عند المواصفة.", "Не каждая работа проходит все шесть шагов. Тендерное досье может остановиться на спецификации.")[lang])}</p></div>
      <ol class="steps timeline">{''.join(lis)}</ol>
    </div></section>
    <section class="section section-alt"><div class="wrap">
      <div class="section-head"><p class="section-kicker">04</p><h2>{esc(sectors[lang])}</h2>
      <p>{esc(T("Müşteri listesi yayınlamıyoruz. Aşağıdakiler hizmeti kurduğumuz kurum türleridir.", "We do not publish a client list. These are the kinds of organisations the work is built for.", "لا ننشر قائمة عملاء. هذه أنواع الجهات التي بُني لها العمل.", "Список клиентов мы не публикуем. Ниже типы организаций, для которых собрана услуга.")[lang])}</p></div>
      <ul class="persona-row">
        <li><a href="{L(lang, current, "sectors")}#sanayi">{esc(T("Sanayi / OSB", "Industry / OSB", "صناعة / منطقة منظمة", "Промышленность / ОСБ")[lang])}</a></li>
        <li><a href="{L(lang, current, "sectors")}#belediye">{esc(T("Belediye", "Municipality", "بلدية", "Муниципалитет")[lang])}</a></li>
        <li><a href="{L(lang, current, "sectors")}#otel">{esc(T("Otel ve hastane", "Hotel and hospital", "فندق ومستشفى", "Отель и больница")[lang])}</a></li>
        <li><a href="{L(lang, current, "sectors")}#avm">{esc(T("Site ve AVM", "Estate and mall", "مجمّع ومركز تجاري", "Комплекс и ТЦ")[lang])}</a></li>
      </ul>
      <ul class="sector-tiles">{''.join(tiles)}</ul>
      <p><a class="btn" href="{L(lang, current, "sectors")}">{esc(sectors[lang])}</a></p>
    </div></section>
    <section class="section" id="model">
      <div class="wrap">
        <div class="section-head"><p class="section-kicker">05</p><h2>{esc(T("Nasıl satın alınır", "How you buy", "كيف تشتري", "Как заказывают")[lang])}</h2>
        <p>{esc(T("Üç çalışma biçimi. İhale dosyası da, yıllık izleme de, saha kurulumu da aynı hatta oturur.", "Three ways to engage. A tender file, a yearly watch, and a site installation sit on the same line.", "ثلاث طرق للعمل. ملف المناقصة والمتابعة السنوية وتركيب الموقع على الخط نفسه.", "Три формата. Тендерное досье, годовое сопровождение и монтаж на площадке — на одной линии.")[lang])}</p></div>
        <div class="model-grid">
          <article><h3>{esc(T("Proje bazlı", "By project", "حسب المشروع", "По проекту")[lang])}</h3><p>{esc(T("Tek şartname, tek plan veya tek kurulum. Çıktı: metin, kapsam özeti ve tur notları.", "One specification, one plan, or one installation. You receive the text, a scope summary and review notes.", "مواصفة واحدة أو خطة أو تركيب. تستلم النص وملخص النطاق وملاحظات الجولة.", "Одна спецификация, один план или один монтаж. На выходе текст, сводка объёма и заметки.")[lang])}</p></article>
          <article><h3>{esc(T("Yıllık danışmanlık", "Yearly consultancy", "استشارة سنوية", "Годовой консалтинг")[lang])}</h3><p>{esc(T("Beyan penceresi, depolama süresi ve sıfır atık dosyası yıl boyunca izlenir. Resmî beyanı tesis girer.", "The declaration window, storage clock and zero-waste file are watched through the year. The facility files the official declaration.", "تُتابع نافذة الإقرار ومدة التخزين وملف صفر نفايات طوال السنة. المنشأة تدخل الإقرار الرسمي.", "Окно декларации, срок хранения и досье «ноль отходов» ведём весь год. Официальную декларацию подаёт площадка.")[lang])}</p></article>
          <article><h3>{esc(T("Anahtar teslim", "Turnkey", "تنفيذ متكامل", "Под ключ")[lang])}</h3><p>{esc(T("Toplama düzeni, eğitim ve lisanslı firma koordinasyonu. Taşıma lisansı bizde değildir.", "Collection layout, training and coordination of licensed firms. We do not hold the transport licence.", "ترتيب الجمع والتدريب وتنسيق الشركات المرخّصة. ترخيص النقل ليس لدينا.", "Схема сбора, обучение и координация лицензиатов. Лицензии на перевозку у нас нет.")[lang])}</p></article>
        </div>
      </div>
    </section>
    <section class="section section-alt" id="kaynak">
      <div class="wrap">
        <div class="section-head"><p class="section-kicker">06</p><h2>{esc(T("Satın alma dosyasına kaynak", "Material for the procurement file", "مادة لملف الشراء", "Материал для закупочного досье")[lang])}</h2></div>
        <div class="resource-grid">
          <a href="{L(lang, current, "guide")}"><h3>{esc(T("Rehber", "Guides", "الدليل", "Справочник")[lang])}</h3><p>{esc(T("Şartname, beyan, geçici depolama ve sıfır atık seviyeleri.", "Specification, declaration, temporary storage and zero-waste levels.", "المواصفة والإقرار والتخزين ومستويات صفر نفايات.", "Спецификация, декларация, хранение и уровни «ноль отходов».")[lang])}</p></a>
          <a href="{L(lang, current, "lists")}"><h3>{esc(T("Kontrol listeleri", "Checklists", "قوائم التحقق", "Списки")[lang])}</h3><p>{esc(T("Depolama alanı ve şartname kontrolü. PDF henüz yok.", "Storage area and specification checks. PDFs are not uploaded yet.", "فحص التخزين والمواصفة. ملفات PDF ليست هنا بعد.", "Проверка хранения и спецификации. PDF ещё нет.")[lang])}</p></a>
          <a href="{L(lang, current, "faq")}"><h3>{esc(T("Sık sorulan sorular", "FAQ", "أسئلة شائعة", "Вопросы")[lang])}</h3><p>{esc(T("Belgeyi kim verir, taşımayı kim yapar, ERP ne yapmaz.", "Who issues the certificate, who transports, what the ERP does not do.", "من يصدر الشهادة ومن ينقل وماذا لا يفعل ERP.", "Кто выдаёт сертификат, кто возит, чего ERP не делает.")[lang])}</p></a>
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
    h1 = T("Atık yönetimi şartnamesi", "Technical specifications for waste contracts", "مواصفات إدارة النفايات", "Технические спецификации по отходам")
    lede = T(
        "İhale veya satın alma dosyasının teknik omurgasını yazarız. Metin, işi sahada nasıl yapılacağını, hangi lisansın aranacağını ve hangi raporun ölçüleceğini tanımlar.",
        "We write the technical core of a procurement file: how the job is done on site, which licence is required, and which report is measurable.",
        "نكتب العمود الفني لملف الشراء: كيف يُنجز العمل في الموقع، وأي ترخيص يُشترط، وأي تقرير يُقاس.",
        "Пишем техническую основу закупочного досье: как работа идёт на площадке, какая лицензия нужна и какой отчёт измеряется.",
    )
    toc = [
        T("Amaç, kapsam ve sınır", "Purpose, scope and boundary", "الغرض والنطاق والحد", "Цель, объём и граница"),
        T("Tanımlar", "Definitions", "التعاريف", "Определения"),
        T("Dayanak mevzuat", "Legal basis", "السند النظامي", "Нормативная основа"),
        T("Atık türleri ve kodları", "Waste types and codes", "أنواع النفايات ورموزها", "Виды и коды отходов"),
        T("Toplama sıklığı ve ekipman", "Collection frequency and equipment", "وتيرة الجمع والمعدات", "Частота сбора и оборудование"),
        T("Personel ve lisans şartları", "Crew and licence conditions", "الطاقم وشروط الترخيص", "Персонал и условия лицензии"),
        T("Kayıt, raporlama ve performans kriterleri", "Records, reporting and performance criteria", "السجلات والتقارير ومعايير الأداء", "Учёт, отчётность и критерии исполнения"),
        T("İş sağlığı ve çevre", "Health, safety and environment", "الصحة والسلامة والبيئة", "Охрана труда и среда"),
        T("Uygunsuzluk ve cezai şartlar", "Non-conformity and penalties", "عدم المطابقة والجزاءات", "Несоответствие и санкции"),
        T("İşverenin kendi yükümlülükleri ve ekler", "The employer’s own duties, and annexes", "واجبات صاحب العمل والملاحق", "Обязанности заказчика и приложения"),
    ]

    def body(lang, current, page):
        items = "".join(f"<li>{esc(item[lang])}</li>" for item in toc)
        who = [
            T("Atık hizmeti satın alan işletmeler", "Businesses buying a waste service", "المنشآت التي تشتري خدمة نفايات", "Предприятия, закупающие услугу по отходам"),
            T("OSB yönetimleri", "Management of organized industrial zones", "إدارات المناطق الصناعية المنظمة", "Управления организованных промзон"),
            T("Belediyeler", "Municipalities", "البلديات", "Муниципалитеты"),
            T("Site yönetimleri", "Estate management", "إدارات المجمّعات السكنية", "Управляющие жилых комплексов"),
            T("Hastaneler ve oteller", "Hospitals and hotels", "المستشفيات والفنادق", "Больницы и отели"),
            T("Yüklenici seçen idare ve işverenler", "Authorities and employers hiring a contractor", "الجهات وأصحاب العمل الذين يختارون مقاولًا", "Заказчики, которые выбирают подрядчика"),
        ]
        return f"""{hero(page, lang, current, T("Hizmet", "Service", "خدمة", "Услуга")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">
      <div class="pso">
        <article><h2>{esc(T("Sorun", "Problem", "المشكلة", "Проблема")[lang])}</h2><p>{esc(T("Atık işi ihale dosyasında belirsiz kalırsa teklifler aynı işi fiyatlamaz.", "If the waste job stays vague in the tender file, bids do not price the same work.", "إن بقي عمل النفايات غامضًا في ملف المناقصة فالعروض لا تسعّر العمل نفسه.", "Если работа по отходам в тендере размыта, заявки оценивают не одну работу.")[lang])}</p></article>
        <article><h2>{esc(T("Çözüm", "Solution", "الحل", "Решение")[lang])}</h2><p>{esc(T("Kod, sıklık, lisans ve ölçülebilir rapor aynı teknik şartnamede yazılır.", "Code, frequency, licence and a measurable report are written in one technical specification.", "يُكتب الرمز والوتيرة والترخيص والتقرير القابل للقياس في مواصفة فنية واحدة.", "Код, частота, лицензия и измеримый отчёт пишутся в одной спецификации.")[lang])}</p></article>
        <article><h2>{esc(T("Sonuç", "Outcome", "النتيجة", "Результат")[lang])}</h2><p>{esc(T("Satın alma karşılaştırabilir. Kayıt, şartnamedeki kriterle aynı dili konuşur.", "Procurement can compare. The record uses the same language as the criteria in the specification.", "يستطيع الشراء المقارنة. السجل يتكلم لغة معايير المواصفة.", "Закупка может сравнивать. Запись говорит на языке критериев спецификации.")[lang])}</p></article>
      </div>
      <p>{esc(T("Şartname, idarenin veya tesisin işi nasıl tarif ettiğidir. Eksik kapsam eksik teklif ve sonradan uyuşmazlık doğurur.", "The specification is how the authority or the plant describes the job. A thin scope produces thin bids and later disputes.", "المواصفة هي وصف الجهة أو المنشأة للعمل. النطاق الناقص يُنتج عروضًا ناقصة وخلافًا لاحقًا.", "Спецификация — это то, как заказчик описывает работу. Узкий объём даёт узкие заявки и поздние споры.")[lang])}</p>
      <h2 id="kim">{esc(T("Kimler için", "Who it is for", "لمن", "Для кого")[lang])}</h2>
      <ul>{''.join(f'<li>{esc(x[lang])}</li>' for x in who)}</ul>
      <h2 id="icerik">{esc(T("Tipik içerik", "What we usually put in it", "المحتوى المعتاد", "Обычное содержание")[lang])}</h2>
      <ul>
        <li>{esc(T("Kapsam ve işin sınırı", "Scope and the edge of the job", "النطاق وحدّ العمل", "Объём и граница работы")[lang])}</li>
        <li>{esc(T("Dayanak: Atık Yönetimi Yönetmeliği ve işe giren diğer düzenlemeler", "The basis: the Waste Management Regulation and the other rules that actually apply", "السند: لائحة إدارة النفايات وما ينطبق فعلًا من أنظمة أخرى", "Основа: положение об отходах и те иные нормы, которые реально применимы")[lang])}</li>
        <li>{esc(T("Atık kodları, yürürlükteki atık listesinden seçilerek", "Waste codes, chosen from the waste list in force", "رموز النفايات مختارة من القائمة النافذة", "Коды отходов, выбранные из действующего перечня")[lang])}</li>
        <li>{esc(T("Ekipman, toplama sıklığı ve saha düzeni", "Equipment, collection frequency and the site layout", "المعدات ووتيرة الجمع وترتيب الموقع", "Оборудование, частота сбора и схема площадки")[lang])}</li>
        <li>{esc(T("Lisans ve yetki şartları", "Licence and authorisation conditions", "شروط الترخيص والصلاحية", "Условия лицензии и допуска")[lang])}</li>
        <li>{esc(T("Raporlama, performans kriterleri ve cezai şart çerçevesi", "Reporting, performance criteria and the frame for penalties", "التقارير ومعايير الأداء وإطار الجزاء", "Отчётность, критерии исполнения и рамка санкций")[lang])}</li>
      </ul>
      <h2 id="toc">{esc(T("Örnek içindekiler", "Sample table of contents", "نموذج فهرس", "Образец оглавления")[lang])}</h2>
      <p class="fine">{esc(T("Bu liste gerçek bir ihale dosyası değildir. Başlıkların sırasını gösterir.", "This list is not a real tender file. It shows the order of headings.", "هذه القائمة ليست ملف مناقصة حقيقيًا. تُظهر ترتيب العناوين.", "Это не реальное тендерное досье. Показан порядок разделов.")[lang])}</p>
      <ol class="toc">{items}</ol>
      <h2 id="erp">{esc(T("Kriter ölçülebilir olsun", "Make the criteria measurable", "لتكن المعايير قابلة للقياس", "Чтобы критерии измерялись")[lang])}</h2>
      <p>{esc(T("Şartnamedeki performans ve raporlama kriterlerini, Almita ERP atık modülünün tuttuğu alanlarla aynı dilde yazarız: toplama sıklığı, eksik tur, karışım, teslim miktarı, beyan dönemi. Böylece sözleşme metni ile kayıt aynı ölçüyü gösterir. Beyanı tesis, Bakanlık ekranına kendi hesabından girer.", "We write the performance and reporting criteria in the same language as the fields in the Almita ERP waste module: collection frequency, missed rounds, contamination, handed-over quantity, declaration period. The contract and the record then show the same measure. The facility files the declaration from its own account on the Ministry screen.", "نكتب معايير الأداء والتقارير بلغة الحقول نفسها في وحدة نفايات ERP: وتيرة الجمع والجولات الناقصة والخلط وكمية التسليم وفترة الإقرار. عندها يُظهر العقد والسجل المقياس نفسه. تدخل المنشأة الإقرار من حسابها في شاشة الوزارة.", "Критерии исполнения и отчётности пишем на языке полей модуля отходов ERP: частота сбора, пропущенные рейсы, смешение, сданное количество, период декларации. Договор и запись тогда показывают одну меру. Декларацию площадка вносит со своего счёта на экране министерства.")[lang])}</p>
      <div class="note"><p>{esc(T("İdari şartname, sözleşme taslağı ve hukuk incelemesi idarenin kendi biriminin işidir. Biz teknik şartnameyi hazırlarız. Bu sayfa hukuki mütalaa değildir.", "The administrative specification, the draft contract and the legal review belong to the authority’s own team. We prepare the technical specification. This page is not a legal opinion.", "المواصفة الإدارية ومسودة العقد والمراجعة القانونية من عمل فريق الجهة. نحن نُعد المواصفة الفنية. هذه الصفحة ليست رأيًا قانونيًا.", "Административная спецификация, проект договора и юридическая проверка — дело команды заказчика. Мы готовим техническую спецификацию. Эта страница не юридическое заключение.")[lang])}</p></div>
      <h2>{esc(T("İlgili", "Related", "ذات صلة", "Связанное")[lang])}</h2>
      <p><a href="{L(lang, current, "consult")}">{esc(T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг")[lang])}</a> · <a href="{L(lang, current, "erp")}">ERP</a> · <a href="{L(lang, current, "guide_spec")}">{esc(T("Rehber yazı", "Guide", "مقال الدليل", "Статья")[lang])}</a></p>
    </article>
    {aside(lang, '<ol><li><a href="#kim">' + esc(T("Kimler için", "Who it is for", "لمن", "Для кого")[lang]) + '</a></li><li><a href="#icerik">' + esc(T("İçerik", "Contents", "المحتوى", "Содержание")[lang]) + '</a></li><li><a href="#toc">' + esc(T("İçindekiler", "Outline", "الفهرس", "Оглавление")[lang]) + '</a></li><li><a href="#erp">' + esc(T("Ölçülebilir kriter", "Measurable criteria", "معيار قابل للقياس", "Измеримый критерий")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Şartname için yazın", "Write about a specification", "اكتب عن مواصفة", "Написать о спецификации")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="spec", kind="service", service_name=h1, h1=h1, crumb=T("Şartname", "Specifications", "المواصفات", "Спецификации"),
                title=T("Atık yönetimi şartnamesi | Almita Atık Yönetimi", "Waste specifications | Almita Waste Management", "مواصفات إدارة النفايات | ألمیتا", "Спецификации по отходам | Almita"),
                description=T(
                    "Toplama, taşıma, geri kazanım ve bertaraf alımları için teknik şartname. Performans kriterleri ERP kaydıyla aynı dilde yazılır.",
                    "Technical specifications for collection, transport, recovery and disposal. Performance criteria use the same language as the ERP record.",
                    "مواصفات فنية لعقود الجمع والنقل والاسترجاع والتخلص. معايير الأداء بلغة سجل ERP نفسها.",
                    "Технические спецификации на сбор, перевозку, переработку и удаление. Критерии совпадают с языком учёта ERP.",
                ), body=body)


def consult():
    h1 = T("Atık yönetimi danışmanlığı", "Waste management consultancy", "استشارات إدارة النفايات", "Консалтинг по отходам")
    lede = T(
        "Plan, beyan düzeni, sıfır atık dosyası, yerinde inceleme ve eğitim. Yükümlülüğü tesisin kendi atığına göre ayırırız.",
        "The plan, the declaration rhythm, the zero-waste file, an on-site review and training. Duties are separated against the site’s own waste.",
        "الخطة وإيقاع الإقرار وملف صفر نفايات والفحص في الموقع والتدريب. نفصل الواجبات حسب نفاية المنشأة نفسها.",
        "План, ритм деклараций, досье «ноль отходов», осмотр площадки и обучение. Обязанности отделяем по фактическим отходам.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("Hizmet", "Service", "خدمة", "Услуга")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">
      <div class="pso">
        <article><h2>{esc(T("Sorun", "Problem", "المشكلة", "Проблема")[lang])}</h2><p>{esc(T("Beyan, depolama süresi ve sıfır atık dosyası dağınık kalırsa denetimde cevap gecikir.", "If the declaration, the storage clock and the zero-waste file stay scattered, an audit waits for answers.", "إن بقيت الإقرارات ومدة التخزين وملف صفر نفايات مبعثرة تأخر الجواب في التدقيق.", "Если декларация, срок хранения и досье разъехались, проверка ждёт ответов.")[lang])}</p></article>
        <article><h2>{esc(T("Çözüm", "Solution", "الحل", "Решение")[lang])}</h2><p>{esc(T("Plan, inceleme ve eğitim tesisin kendi atığına göre yazılır. Belgeyi biz vermeyiz.", "The plan, the review and the training are written for the site’s own waste. We do not issue the certificate.", "تُكتب الخطة والفحص والتدريب لنفاية المنشأة. لا نصدر الشهادة.", "План, осмотр и обучение пишем под отходы площадки. Сертификат не выдаём.")[lang])}</p></article>
        <article><h2>{esc(T("Sonuç", "Outcome", "النتيجة", "Результат")[lang])}</h2><p>{esc(T("Yükümlülük görünür olur. Resmî başvuruyu tesis, yetkili idareye kendi hesabından yapar.", "The duty becomes visible. The facility files the official application from its own account.", "يصبح الواجب ظاهرًا. تقدّم المنشأة الطلب الرسمي من حسابها.", "Обязанность становится видимой. Официальную заявку площадка подаёт со своего счёта.")[lang])}</p></article>
      </div>
      <h2 id="plan">{esc(T("Atık yönetim planı", "Waste management plan", "خطة إدارة النفايات", "План управления отходами")[lang])}</h2>
      <p>{esc(T("Kaynakta ayrıştırma, geçici depolama, lisanslı teslim ve kayıt düzenini tesise göre yazarız. Plan, şartname varsa onunla aynı terimleri kullanır.", "We write source separation, temporary storage, licensed handover and the record pattern for that site. If a specification exists, the plan uses its terms.", "نكتب الفرز من المصدر والتخزين المؤقت والتسليم المرخّص ونمط السجل لتلك المنشأة. إن وُجدت مواصفة استخدمنا مصطلحاتها.", "Пишем раздельный сбор, временное хранение, лицензированную сдачу и порядок записей под площадку. Если спецификация есть, план берёт её термины.")[lang])}</p>
      <h2 id="beyan">{esc(T("Beyan ve geçici depolama", "Declarations and temporary storage", "الإقرار والتخزين المؤقت", "Декларации и временное хранение")[lang])}</h2>
      <p>{esc(T("Atık Yönetimi Yönetmeliği’nin 9. maddesi, önceki yılın atık beyan formunun her yıl ocak ayından başlayarak en geç mart ayı sonuna kadar Bakanlığın çevrimiçi uygulamasında doldurulmasını, onaylanmasını ve çıktısının beş yıl saklanmasını ister. 13. madde, tıbbi atık hariç, tehlikeli atığın geçici depolamada en fazla altı ay, tehlikesizin en fazla bir yıl kalmasını söyler. Ayrıntı rehber yazılardadır.", "Article 9 of the Waste Management Regulation requires the previous year’s waste declaration to be completed in the Ministry’s online system from January and no later than the end of March, then kept for five years. Article 13 says that, medical waste aside, hazardous waste stays in temporary storage for at most six months and non-hazardous waste for at most one year. The guides carry the detail.", "تلزم المادة 9 من لائحة إدارة النفايات بتعبئة إقرار السنة السابقة في التطبيق الإلكتروني للوزارة من كانون الثاني/يناير وحتى نهاية آذار/مارس كحد أقصى، وحفظ النسخة خمس سنوات. تقول المادة 13، باستثناء النفايات الطبية، إن النفاية الخطرة تبقى في التخزين المؤقت ستة أشهر كحد أقصى وغير الخطرة سنة كحد أقصى. التفاصيل في مقالات الدليل.", "Статья 9 положения об отходах требует заполнить декларацию за прошлый год в онлайн-системе министерства с января и не позднее конца марта и хранить копию пять лет. Статья 13: кроме медицинских отходов, опасные хранят временно не дольше шести месяцев, неопасные — не дольше года. Подробности в справочнике.")[lang])}</p>
      <h2 id="sifir">{esc(T("Sıfır Atık Belgesi", "Zero Waste Certificate", "شهادة صفر نفايات", "Сертификат «Ноль отходов»")[lang])}</h2>
      <p>{esc(T("Belgeyi biz vermeyiz. Başvurudan önce saha koşullarını ve dosyayı hazırlarız. Seviyeler temel, gümüş, altın ve platindir. Üst seviyeye başvuru, temel belgenin alınmasından yirmi dört ay sonra yapılır. Ayrıntı ilgili rehberdedir.", "We do not issue the certificate. Before an application we prepare the site and the file. The levels are basic, silver, gold and platinum. An application for a higher level is made twenty-four months after the basic certificate. The guide has the detail.", "لا نصدر الشهادة. قبل الطلب نجهّز الموقع والملف. المستويات: أساسي وفضي وذهبي وبلاتيني. يُقدَّم طلب المستوى الأعلى بعد أربعة وعشرين شهرًا من الشهادة الأساسية. التفاصيل في الدليل.", "Сертификат выдаём не мы. До заявки готовим площадку и досье. Уровни: базовый, серебро, золото, платина. Заявка на высший уровень подаётся через двадцать четыре месяца после базового. Подробности в справочнике.")[lang])}</p>
      <h2 id="diger">{esc(T("Başka başlıklar", "Other headings", "عناوين أخرى", "Другие темы")[lang])}</h2>
      <ul>
        <li>{esc(T("Tehlikeli atık, ambalaj atığı, atık yağ, tıbbi atık, inşaat ve yıkıntı atığı: hangisi oluşuyorsa o rejim konuşulur.", "Hazardous waste, packaging waste, waste oils, medical waste, construction and demolition waste: we discuss the regime that matches what you produce.", "النفايات الخطرة ونفايات التغليف وزيوت النفايات والنفايات الطبية ونفايات البناء والهدم: نناقش النظام الذي يطابق ما تنتجون.", "Опасные отходы, упаковка, отработанные масла, медицинские и строительные отходы: обсуждаем тот режим, который совпадает с фактом.")[lang])}</li>
        <li>{esc(T("ÇED ve çevre izinleri, atık işiyle kesiştiği yerde dosyaya bağlanır.", "EIA and environmental permits are tied into the file where they meet the waste work.", "تقييم الأثر البيئي وتراخيص البيئة تُربط بالملف حيث تلتقي بعمل النفايات.", "ОВОС и экологические разрешения связываем с досье там, где они встречаются с отходами.")[lang])}</li>
        <li>{esc(T("MoTAT, tehlikeli atık sevkiyatının izlendiği mobil sistemdir. ERP resmî sisteme kendiliğinden yazmaz.", "MoTAT is the mobile system that tracks hazardous-waste shipments. The ERP does not write into the official system by itself.", "MoTAT هو النظام الجوّال الذي يُتابع شحنات النفايات الخطرة. لا يكتب ERP في النظام الرسمي من تلقاء نفسه.", "MoTAT — мобильная система учёта перевозок опасных отходов. ERP сам в официальную систему не пишет.")[lang])}</li>
        <li>{esc(T("Yerinde inceleme resmî denetim değildir. Eğitim, sabit bir sertifika programı değildir.", "An on-site review is not an official inspection. Training is not a fixed certificate programme.", "الفحص في الموقع ليس تفتيشًا رسميًا. التدريب ليس برنامج شهادة ثابتًا.", "Осмотр площадки — не официальная проверка. Обучение — не фиксированная программа сертификата.")[lang])}</li>
      </ul>
      <div class="note"><p>{esc(T("Bu sayfa hukuki mütalaa değildir. Yükümlülük faaliyete ve güncel metne göre değişir.", "This page is not a legal opinion. Duties change with the activity and the current text.", "هذه الصفحة ليست رأيًا قانونيًا. تتغيّر الواجبات بحسب النشاط والنص النافذ.", "Эта страница не юридическое заключение. Обязанности зависят от деятельности и действующего текста.")[lang])}</p></div>
    </article>
    {aside(lang, '<ol><li><a href="#plan">' + esc(T("Plan", "Plan", "الخطة", "План")[lang]) + '</a></li><li><a href="#beyan">' + esc(T("Beyan", "Declaration", "الإقرار", "Декларация")[lang]) + '</a></li><li><a href="#sifir">' + esc(T("Sıfır atık", "Zero waste", "صفر نفايات", "Ноль отходов")[lang]) + '</a></li><li><a href="#diger">' + esc(T("Diğer", "Other", "أخرى", "Другое")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Danışmanlık için yazın", "Write about consultancy", "اكتب عن الاستشارة", "Написать о консалтинге")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="consult", kind="service", service_name=h1, h1=h1, crumb=T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг"),
                title=T("Atık yönetimi danışmanlığı | Almita", "Waste consultancy | Almita", "استشارات النفايات | ألمیتا", "Консалтинг по отходам | Almita"),
                description=T(
                    "Atık yönetim planı, beyan düzeni, sıfır atık dosyası, yerinde inceleme ve eğitim. Belgeyi biz vermeyiz.",
                    "Waste plans, declaration rhythm, zero-waste files, on-site reviews and training. We do not issue the certificate.",
                    "خطط النفايات وإيقاع الإقرار وملفات صفر نفايات والفحص والتدريب. لا نصدر الشهادة.",
                    "Планы отходов, ритм деклараций, досье «ноль отходов», осмотр и обучение. Сертификат выдаём не мы.",
                ), body=body)


def impl():
    h1 = T("Anahtar teslim uygulama", "Turnkey delivery", "تنفيذ متكامل", "Внедрение под ключ")
    lede = T(
        "Toplama ve ayrıştırma düzenini kurar, sıfır atık yerleşimini oturtur, lisanslı firmalarla bağlantıyı yürütürüz.",
        "We install collection and sorting, set the zero-waste layout, and keep the link with licensed firms.",
        "نركّب الجمع والفرز، ونثبّت ترتيب صفر نفايات، ونُبقي الصلة بالشركات المرخّصة.",
        "Ставим сбор и сортировку, закрепляем схему «ноль отходов» и держим связь с лицензиатами.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("Hizmet", "Service", "خدمة", "Услуга")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">
      <div class="pso">
        <article><h2>{esc(T("Sorun", "Problem", "المشكلة", "Проблема")[lang])}</h2><p>{esc(T("Plan rafta kalırsa toplama noktaları ve teslim ritmi kurulmaz.", "If the plan stays on a shelf, collection points and the handover rhythm are never built.", "إن بقيت الخطة على الرف لا تُبنى نقاط الجمع ولا إيقاع التسليم.", "Если план остаётся на полке, точки сбора и ритм сдачи не появляются.")[lang])}</p></article>
        <article><h2>{esc(T("Çözüm", "Solution", "الحل", "Решение")[lang])}</h2><p>{esc(T("Yerleşim, eğitim ve lisanslı firma koordinasyonu aynı ekipte yürür.", "Layout, training and coordination of licensed firms run with the same team.", "الترتيب والتدريب وتنسيق الشركات المرخّصة تسير مع الفريق نفسه.", "Схема, обучение и координация лицензиатов идут одной командой.")[lang])}</p></article>
        <article><h2>{esc(T("Sonuç", "Outcome", "النتيجة", "Результат")[lang])}</h2><p>{esc(T("Saha ile kayıt aynı atığı anlatır. Taşıma yetkisi lisanslı firmada kalır.", "The yard and the record describe the same waste. The authority to transport stays with the licensed firm.", "الساحة والسجل يصفان النفاية نفسها. صلاحية النقل تبقى عند الشركة المرخّصة.", "Площадка и запись описывают один отход. Право перевозить остаётся у лицензиата.")[lang])}</p></article>
      </div>
      <h2 id="kur">{esc(T("Sahada kurduklarımız", "What we install", "ما نركّبه", "Что ставим")[lang])}</h2>
      <ul>
        <li>{esc(T("Toplama noktaları ve ayrıştırma akışı", "Collection points and the sorting flow", "نقاط الجمع وتدفّق الفرز", "Точки сбора и поток сортировки")[lang])}</li>
        <li>{esc(T("Geçici depolama alanının düzeni", "The layout of temporary storage", "ترتيب منطقة التخزين المؤقت", "Схема зоны временного хранения")[lang])}</li>
        <li>{esc(T("Sıfır atık yerleşimi: yer, yönlendirme, sorumluluk", "Zero-waste placement: where, signage, responsibility", "ترتيب صفر نفايات: المكان والتوجيه والمسؤولية", "Схема «ноль отходов»: место, указатели, ответственность")[lang])}</li>
        <li>{esc(T("Personelin günlük iş tarifi ve eğitim", "A description of the daily job, and training", "وصف العمل اليومي والتدريب", "Описание ежедневной работы и обучение")[lang])}</li>
      </ul>
      <p>{esc(T("Belirli bir kutu markası satmayız. Ekipman atığa ve alana göre birlikte seçilir.", "We do not sell a particular bin brand. Equipment is chosen with you for the waste and the space.", "لا نبيع ماركة حاويات بعينها. تُختار المعدات معكم حسب النفاية والمساحة.", "Конкретную марку контейнеров не продаём. Оборудование выбираем вместе под отход и место.")[lang])}</p>
      <h2 id="lisans">{esc(T("Lisanslı koordinasyon", "Licensed coordination", "تنسيق مرخّص", "Лицензированная координация")[lang])}</h2>
      <p>{esc(T("Taşıma ve bertaraf, lisansı olan firmayladır. Almita o firmanın yerine taşıyıcı gibi davranmaz. Teslim koşullarını ve kaydın iki tarafta aynı kalmasını koordine eder.", "Transport and disposal sit with the licensed firm. Almita does not act as the carrier in its place. We coordinate handover conditions and the habit of one record on both sides.", "النقل والتخلص عند الشركة المرخّصة. لا تتصرّف ألمیتا كأنها الناقل بدلًا منها. ننسّق شروط التسليم وبقاء السجل واحدًا عند الطرفين.", "Перевозка и удаление — у лицензированной фирмы. Almita не действует вместо неё как перевозчик. Координируем условия сдачи и одну запись с обеих сторон.")[lang])}</p>
      <div class="note"><p>{esc(T("“Anahtar teslim” burada saha düzeni, kurulum, işletme ve koordinasyon demektir.", "“Turnkey” here means the layout, the installation, the operation and the coordination.", "«متكامل» هنا يعني الترتيب والتركيب والتشغيل والتنسيق.", "«Под ключ» здесь значит схема, монтаж, эксплуатация и координация.")[lang])}</p></div>
    </article>
    {aside(lang, '<ol><li><a href="#kur">' + esc(T("Kurulum", "Installation", "التركيب", "Монтаж")[lang]) + '</a></li><li><a href="#lisans">' + esc(T("Lisans", "Licence", "الترخيص", "Лицензия")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Saha için yazın", "Write about a site", "اكتب عن موقع", "Написать о площадке")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="impl", kind="service", service_name=h1, h1=h1, crumb=T("Uygulama", "Delivery", "التنفيذ", "Внедрение"),
                title=T("Anahtar teslim atık yönetimi | Almita", "Turnkey waste management | Almita", "تنفيذ متكامل للنفايات | ألمیتا", "Внедрение управления отходами | Almita"),
                description=T(
                    "Toplama ve ayrıştırma kurulumu, sıfır atık yerleşimi, lisanslı toplama ve taşıma koordinasyonu.",
                    "Installation of collection and sorting, zero-waste layout, coordination of licensed collection and transport.",
                    "تركيب الجمع والفرز وترتيب صفر نفايات وتنسيق الجمع والنقل المرخّصين.",
                    "Монтаж сбора и сортировки, схема «ноль отходов», координация лицензированного сбора и перевозки.",
                ), body=body)


def erp():
    h1 = T("Almita ERP Atık Yönetimi Modülü", "Almita ERP waste module", "وحدة النفايات في Almita ERP", "Модуль отходов Almita ERP")
    lede = T(
        "Depolama süresini, lisans kapsamını ve beyan taslağını tek ekranda görün. Demo crmalmita.com adresinden istenir.",
        "See storage time, licence scope and the declaration draft on one screen. Request a demo at crmalmita.com.",
        "شاهدوا مدة التخزين ونطاق الترخيص ومسودة الإقرار في شاشة واحدة. يُطلب العرض من crmalmita.com.",
        "Срок хранения, объём лицензии и черновик декларации — на одном экране. Демо запрашивают на crmalmita.com.",
    )
    core = [
        (T("Depolama süresi", "Storage clock", "مدة التخزين", "Срок хранения"),
         T("Tehlikeli atıkta 180 gün, tehlikesizde bir yıl geri sayılır. En eski parti önce görünür.", "Hazardous waste counts down 180 days, non-hazardous waste one year. The oldest lot shows first.", "يُعدّ 180 يومًا للخطِر وسنة لغير الخطِر. تظهر الدفعة الأقدم أولًا.", "Опасные отходы — 180 дней, неопасные — год. Старая партия видна первой.")),
        (T("Lisans kapsamı", "Licence scope", "نطاق الترخيص", "Объём лицензии"),
         T("Alıcının lisansında kod veya işlem yoksa sevkiyat işaretlenir.", "A shipment is flagged when the receiver’s licence lacks the code or the operation.", "تُعلَّم الشحنة إن خلا ترخيص المستلم من الرمز أو العملية.", "Отгрузка помечается, если в лицензии получателя нет кода или операции.")),
        (T("UATF ve MoTAT", "UATF and MoTAT", "UATF وMoTAT", "UATF и MoTAT"),
         T("UATF numarası ile MoTAT dökümü yan yana gelir. Beyanı Bakanlık ekranına siz girersiniz.", "The UATF number sits beside the MoTAT export. You file the declaration on the Ministry screen.", "يأتي رقم UATF بجانب كشف MoTAT. أنتم تدخلون الإقرار في شاشة الوزارة.", "Номер UATF стоит рядом с выгрузкой MoTAT. Декларацию в экран министерства вносите вы.")),
        (T("Beyan ve takvim", "Declaration and calendar", "الإقرار والتقويم", "Декларация и календарь"),
         T("Yıllık beyan taslağı ve yükümlülük tarihleri aynı listede durur.", "The annual declaration draft and the obligation dates stay on one list.", "مسودة الإقرار السنوي وتواريخ الالتزام في قائمة واحدة.", "Черновик годовой декларации и даты обязанностей — в одном списке.")),
        (T("Konteyner ve rota", "Containers and routes", "الحاويات والمسارات", "Контейнеры и маршруты"),
         T("Kap kaydı, QR ve doluluk; toplama planı ve günlük rota.", "Bin records, a QR code and fill level; the collection plan and the day’s route.", "سجل الحاوية وQR ونسبة الامتلاء؛ خطة الجمع ومسار اليوم.", "Учёт бака, QR и заполнение; план сбора и маршрут дня.")),
    ]
    later = [
        (T("ESG tablosu", "ESG table", "جدول ESG", "Таблица ESG"),
         T("GRI 306, ESRS E5 ve Scope 3 kategori 5 için atık kırılımı.", "Waste splits for GRI 306, ESRS E5 and Scope 3 category 5.", "تقسيم النفايات لـ GRI 306 وESRS E5 والفئة 5 من النطاق 3.", "Разрезы отходов для GRI 306, ESRS E5 и Scope 3 категории 5.")),
        (T("Saha verisi", "Field data", "بيانات الميدان", "Полевые данные"),
         T("Sensör doluluğu, dinamik rota, kantar ve hakediş.", "Sensor fill level, a dynamic route, the weighbridge and progress payments.", "امتلاء المستشعر والمسار الديناميكي والقبّان والمستخلص.", "Заполнение с датчика, динамический маршрут, весы и акты.")),
        (T("Sıfır atık ve GEKAP", "Zero waste and GEKAP", "صفر نفايات وGEKAP", "Ноль отходов и GEKAP"),
         T("Aylık sıfır atık özeti, ambalaj ve GEKAP dökümü.", "A monthly zero-waste summary, packaging and the GEKAP breakdown.", "ملخص شهري لصفر نفايات والتغليف وتفصيل GEKAP.", "Месячная сводка «ноль отходов», упаковка и расшифровка GEKAP.")),
    ]
    rows = [
        (T("Kayıt", "Record", "السجل", "Запись"), T("Dosya ve tablolara dağılır.", "Spread across files and sheets.", "يتوزع على ملفات وجداول.", "Разъезжается по файлам и таблицам."), T("Tek atık akışı ve parti.", "One waste stream and lot.", "تدفّق واحد ودفعة واحدة.", "Один поток и одна партия.")),
        (T("Süre", "Time", "المدة", "Срок"), T("Elle takip edilir, kaçar.", "Tracked by hand, and missed.", "تُتابع يدويًا وتفوت.", "Считают вручную и пропускают."), T("Giriş tarihinden geri sayım.", "A countdown from the entry date.", "عدّ من تاريخ الدخول.", "Отсчёт от даты поступления.")),
        (T("Lisans", "Licence", "الترخيص", "Лицензия"), T("Sözleşme ekinde kalır.", "Stays in a contract annex.", "يبقى في ملحق العقد.", "Остаётся в приложении к договору."), T("Kod ve işlem kapsamda mı diye bakar.", "Checks the code and the operation against the scope.", "يفحص الرمز والعملية في النطاق.", "Сверяет код и операцию с объёмом.")),
        (T("UATF", "UATF", "UATF", "UATF"), T("E-posta ile eşleştirilir.", "Matched by email.", "تُطابق بالبريد.", "Сверяют письмами."), T("CSV mutabakatı ve fark listesi.", "CSV reconciliation and a list of gaps.", "مطابقة CSV وقائمة الفروق.", "Сверка CSV и список расхождений.")),
        (T("Rapor", "Report", "التقرير", "Отчёт"), T("Her dönem yeniden kurulur.", "Rebuilt every period.", "يُبنى من جديد كل فترة.", "Каждый период собирают заново."), T("Aynı kayıttan döküm.", "An extract from the same record.", "كشف من السجل نفسه.", "Выгрузка из той же записи.")),
    ]

    def body(lang, current, page):
        shots = [
            T("Geçici depolama geri sayımı", "Temporary-storage countdown", "عدّ التخزين المؤقت", "Отсчёт временного хранения"),
            T("Lisans kapsamı", "Licence scope", "نطاق الترخيص", "Объём лицензии"),
            T("Beyan taslağı", "Declaration draft", "مسودة الإقرار", "Черновик декларации"),
        ]
        shot = "".join(
            f'<figure class="shot"><strong>TODO</strong><p>{esc(s[lang])}</p><figcaption class="fine">{esc(T("TODO: crmalmita.com ekran görüntüsü eklenecek.", "TODO: a crmalmita.com screenshot will be added.", "TODO: ستُضاف لقطة من crmalmita.com.", "TODO: скриншот crmalmita.com будет добавлен.")[lang])}</figcaption></figure>'
            for s in shots
        )
        trs = "".join(
            f"<tr><th scope='row'>{esc(a[lang])}</th><td>{esc(b[lang])}</td><td>{esc(c[lang])}</td></tr>"
            for a, b, c in rows
        )
        return f"""{hero(page, lang, current, "crmalmita.com", lede[lang])}
    <div class="wrap layout"><article class="prose">
      <p>{esc(T("Depolama günü, lisans eşleşmesi ve beyan taslağı dağılmış tabloların yerine tek panelde durur.", "Storage days, the licence match and the declaration draft sit on one panel instead of scattered sheets.", "أيام التخزين ومطابقة الترخيص ومسودة الإقرار في لوحة واحدة بدل الجداول المبعثرة.", "Дни хранения, совпадение лицензии и черновик декларации — на одной панели вместо разрозненных таблиц.")[lang])}</p>
      <div class="dash" aria-label="{esc(T("Örnek arayüz, gerçek tesis verisi değildir", "Example interface, not live facility data", "واجهة مثال وليست بيانات منشأة حقيقية", "Пример интерфейса, не данные реальной площадки")[lang])}">
        <p class="dash-kicker">{esc(T("Örnek arayüz · gerçek tesis verisi değildir", "Example interface · not live facility data", "واجهة مثال · ليست بيانات منشأة حقيقية", "Пример интерфейса · не данные реальной площадки")[lang])}</p>
        <div class="dash-grid">
          <article><p>{esc(T("Geçici depolama", "Temporary storage", "تخزين مؤقت", "Временное хранение")[lang])}</p><strong>42 {esc(T("gün", "days", "يومًا", "дн.")[lang])}</strong><p>{esc(T("Tehlikeli parti · FIFO", "Hazardous lot · FIFO", "دفعة خطرة · FIFO", "Опасная партия · FIFO")[lang])}</p><div class="meter" role="presentation"><span style="width:72%"></span></div></article>
          <article><p>{esc(T("Lisans kapsamı", "Licence scope", "نطاق الترخيص", "Объём лицензии")[lang])}</p><strong>{esc(T("Eşleşti", "Matched", "مطابق", "Совпало")[lang])}</strong><p>{esc(T("Örnek kod · örnek işlem", "Example code · example operation", "رمز مثال · عملية مثال", "Пример кода · пример операции")[lang])}</p><p class="dash-ok">{esc(T("Kapsam içi", "Inside scope", "ضمن النطاق", "В объёме")[lang])}</p></article>
          <article><p>{esc(T("Beyan durumu", "Declaration status", "حالة الإقرار", "Статус декларации")[lang])}</p><strong>{esc(T("Taslak", "Draft", "مسودة", "Черновик")[lang])}</strong><p>{esc(T("Önceki yıl · henüz girilmedi", "Previous year · not filed yet", "السنة السابقة · لم يُدخل بعد", "Прошлый год · ещё не подано")[lang])}</p></article>
        </div>
      </div>
      <h2 id="core">{esc(T("Bugün ekranda", "On the screen today", "على الشاشة اليوم", "На экране сегодня")[lang])}</h2>
      <div class="feature-grid">{feature_cards(core, CORE_ICONS, lang)}</div>
      <h2 id="later">{esc(T("Sıradaki sürüm", "Next release", "الإصدار التالي", "Следующая версия")[lang])}</h2>
      <p>{esc(T("Bu başlıklar yol haritasında. Demo bugünkü ekran içindir.", "These items are on the roadmap. The demo is of the screen available today.", "هذه العناوين في خارطة الطريق. العرض لشاشة اليوم.", "Эти пункты в дорожной карте. Демо — экран, который есть сегодня.")[lang])}</p>
      <div class="feature-grid">{feature_cards(later, LATER_ICONS, lang)}</div>
      <h2 id="excel">{esc(T("Excel ile / Almita ERP ile", "With a spreadsheet / with Almita ERP", "بجدول / بـ Almita ERP", "В таблице / в Almita ERP")[lang])}</h2>
      <div class="table-wrap"><table><caption>{esc(T("Karşılaştırma niteliklidir; ölçülmüş bir yüzde yoktur.", "The comparison is qualitative. There is no measured percentage.", "المقارنة وصفية. لا توجد نسبة مقيسة.", "Сравнение качественное. Измеренного процента нет.")[lang])}</caption>
        <thead><tr><th>{esc(T("Konu", "Topic", "الموضوع", "Тема")[lang])}</th><th>Excel</th><th>Almita ERP</th></tr></thead>
        <tbody>{trs}</tbody></table></div>
      <h2 id="shots">{esc(T("Ürün ekranları", "Product screens", "شاشات المنتج", "Экраны продукта")[lang])}</h2>
      <p class="fine">{esc(T("TODO: crmalmita.com ürün ekran görüntüleri eklenecek. Yukarıdaki panel örnektir.", "TODO: product screenshots from crmalmita.com will be added. The panel above is an example.", "TODO: ستُضاف لقطات المنتج من crmalmita.com. اللوحة أعلاه مثال.", "TODO: скриншоты продукта с crmalmita.com будут добавлены. Панель выше — пример.")[lang])}</p>
      <div class="shot-grid">{shot}</div>
      <p><a class="btn" href="https://crmalmita.com" rel="noopener noreferrer">{esc(T("Demo talep et", "Request a demo", "اطلب عرضًا تجريبيًا", "Запросить демо")[lang])}</a></p>
    </article>
    {aside(lang, '<ol><li><a href="#core">' + esc(T("Bugün ekranda", "On screen today", "على الشاشة اليوم", "На экране сегодня")[lang]) + '</a></li><li><a href="#later">' + esc(T("Sıradaki sürüm", "Next release", "الإصدار التالي", "Следующая версия")[lang]) + '</a></li><li><a href="#excel">' + esc(T("Karşılaştırma", "Comparison", "مقارنة", "Сравнение")[lang]) + '</a></li><li><a href="#shots">' + esc(T("Ekranlar", "Screens", "الشاشات", "Экраны")[lang]) + '</a></li></ol>', "https://crmalmita.com", "crmalmita.com")}
    </div>{finish(lang, current)}"""

    return dict(key="erp", kind="software", h1=h1, crumb=T("ERP modülü", "ERP module", "وحدة ERP", "Модуль ERP"),
                title=T("Almita ERP Atık Yönetimi Modülü | Almita", "Almita ERP waste module | Almita", "وحدة نفايات Almita ERP | ألمیتا", "Модуль отходов Almita ERP | Almita"),
                description=T(
                    "Geçici depolama geri sayımı, lisans kapsamı, UATF/MoTAT mutabakatı, yükümlülük takvimi, konteyner ve rota. Demo: crmalmita.com.",
                    "Storage countdown, licence scope, UATF/MoTAT reconciliation, an obligation calendar, containers and routes. Demo: crmalmita.com.",
                    "عدّ التخزين ونطاق الترخيص ومطابقة UATF/MoTAT وتقويم الالتزامات والحاويات والمسارات. العرض: crmalmita.com.",
                    "Отсчёт хранения, объём лицензии, сверка UATF/MoTAT, календарь, контейнеры и маршруты. Демо: crmalmita.com.",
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
    h1 = T("Sektörler", "Sectors", "القطاعات", "Отрасли")
    lede = T(
        "Tipik atık, sık düşen yükümlülük ve bizim hattımız. Liste müşteri adı içermez. Ek-1 ve benzeri listelerin güncel hali yönetmelikten kontrol edilir.",
        "Typical wastes, the duties that often apply, and our line of work. There are no client names. Current annex lists are checked in the regulation.",
        "النفايات المعتادة والواجبات التي تقع غالبًا وخطّنا. لا أسماء عملاء. قوائم الملاحق النافذة تُراجع في اللائحة.",
        "Типичные отходы, частые обязанности и наша линия. Имён клиентов нет. Актуальные приложения сверяют с положением.",
    )
    rows = [
        ("sanayi", T("Sanayi ve OSB", "Industry and organized zones", "الصناعة والمناطق المنظمة", "Промышленность и промзоны"),
         T("Proses artığı, ambalaj, atık yağ, bazen tehlikeli atık ve hurda.", "Process waste, packaging, waste oil, sometimes hazardous waste and scrap.", "نفايات العملية والتغليف وزيوت النفايات وأحيانًا نفايات خطرة وخردة.", "Технологические отходы, упаковка, масла, иногда опасные отходы и лом."),
         T("Beyan, geçici depolama süresi, lisanslı teslim. Tehlikeli atık aylık binin üzerindeyse geçici depolama izni gündeme gelir.", "The declaration, the storage clock, licensed handover. Above a thousand kilograms of hazardous waste a month, a temporary-storage permit comes into view.", "الإقرار وساعة التخزين والتسليم المرخّص. فوق ألف كيلوغرام شهريًا من الخطِر يظهر ترخيص التخزين المؤقت.", "Декларация, срок хранения, лицензированная сдача. Свыше тысячи килограммов опасных отходов в месяц встаёт разрешение на временное хранение."),
         T("Şartname, plan ve ERP’de kod ile süre.", "A specification, a plan, and codes plus durations in the ERP.", "مواصفة وخطة ورمز ومدة في ERP.", "Спецификация, план, коды и сроки в ERP.")),
        ("otel", T("Otel", "Hotels", "الفنادق", "Отели"),
         T("Ambalaj, organik, atık yağ, bazen tehlikeli küçük akımlar.", "Packaging, organics, waste oil, sometimes small hazardous streams.", "تغليف وعضوي وزيوت نفايات وأحيانًا تدفّقات خطرة صغيرة.", "Упаковка, органика, масла, иногда небольшие опасные потоки."),
         T("2021 değişikliği, 250 oda ve üstü konaklamayı üst seviye sıfır atık belgesi yükümlüleri arasında sayar. Daha küçük tesisler Ek-1’e göre ayrıca bakılır.", "The 2021 amendment counts lodging with 250 rooms or more among those obliged to hold a higher-level zero-waste certificate. Smaller sites are checked against Annex 1 separately.", "تعديل 2021 يعدّ مرافق المبيت ذات 250 غرفة فأكثر بين الملتزمة بشهادة صفر نفايات من مستوى أعلى. المنشآت الأصغر تُراجع وفق الملحق 1 على حدة.", "Поправка 2021 года относит средства размещения от 250 номеров к обязанным иметь сертификат «ноль отходов» более высокого уровня. Меньшие объекты сверяют с приложением 1 отдельно."),
         T("Yerleşim, eğitim ve aylık veri disiplini.", "Layout, training and a monthly data rhythm.", "الترتيب والتدريب وانضباط البيانات الشهرية.", "Схема, обучение и месячный ритм данных.")),
        ("hastane", T("Hastane", "Hospitals", "المستشفيات", "Больницы"),
         T("Tıbbi atık, ambalaj, tehlikeli kimyasal ve genel atık bir arada.", "Medical waste, packaging, hazardous chemicals and general waste together.", "نفايات طبية وتغليف وكيماويات خطرة ونفايات عامة معًا.", "Медицинские отходы, упаковка, опасная химия и общие отходы вместе."),
         T("Tıbbi atığın süresi Atık Yönetimi Yönetmeliği’ndeki altı ay ve bir yıl kuralının dışındadır; kendi yönetmeliği uygulanır.", "Medical-waste timing sits outside the six-month and one-year rule of the Waste Management Regulation; its own regulation applies.", "مدة النفايات الطبية خارج قاعدة الأشهر الستة والسنة في لائحة إدارة النفايات؛ تُطبَّق لائحتها.", "Срок медицинских отходов вне правила шести месяцев и года; действует своё положение."),
         T("Ayrı akış, geçici alan ve lisanslı teslim şartnamesi.", "Separate streams, a temporary area, and a specification for licensed handover.", "تدفّقات منفصلة ومنطقة مؤقتة ومواصفة تسليم مرخّص.", "Раздельные потоки, временная зона и спецификация лицензированной сдачи.")),
        ("okul", T("Okul ve üniversite", "Schools and universities", "المدارس والجامعات", "Школы и университеты"),
         T("Ambalaj, kâğıt, organik, atölye ve laboratuvar artığı.", "Packaging, paper, organics, workshop and laboratory residues.", "تغليف وورق وعضوي ومخلّفات مشغل ومختبر.", "Упаковка, бумага, органика, остатки мастерских и лабораторий."),
         T("2021 metni üniversiteleri üst seviye sıfır atık belgesi yükümlüleri arasında anar. Okullar Ek-1 takvimine göre ele alınır.", "The 2021 text names universities among those obliged to hold a higher-level zero-waste certificate. Schools are read against the Annex 1 timetable.", "يذكر نص 2021 الجامعات بين الملتزمة بشهادة المستوى الأعلى. المدارس تُقرأ وفق جدول الملحق 1.", "Текст 2021 года называет университеты среди обязанных иметь сертификат более высокого уровня. Школы читают по графику приложения 1."),
         T("Birim sorumluluğu, eğitim ve kayıt.", "Unit responsibility, training and records.", "مسؤولية الوحدة والتدريب والسجل.", "Ответственность подразделений, обучение и записи.")),
        ("site", T("Site yönetimi", "Estate management", "إدارة المجمّع", "Управление комплексом"),
         T("Ambalaj, organik, hacimli atık, bazen moloz.", "Packaging, organics, bulky waste, sometimes rubble.", "تغليف وعضوي ونفايات كبيرة وأحيانًا أنقاض.", "Упаковка, органика, крупногабарит, иногда бой."),
         T("Yönetmelik, belirli büyüklükteki siteleri belediye sisteminin içinde veya ayrı belgede ele alır. Eşiği güncel Ek metninden okuruz, ezberle saymayız.", "The regulation treats estates of a certain size inside the municipal system or under a separate certificate. We read the threshold from the current annex, and do not recite it from memory as if it were fixed forever.", "تعالج اللائحة المجمّعات من حجم معيّن داخل نظام البلدية أو بشهادة مستقلة. نقرأ العتبة من الملحق النافذ ولا نحفظها كأنها ثابتة إلى الأبد.", "Положение относит комплексы определённого размера к муниципальной системе или к отдельному сертификату. Порог читаем в действующем приложении и не заучиваем как вечный."),
         T("Nokta yerleşimi, sakin yönlendirmesi, sözleşme şartnamesi.", "Point layout, resident guidance, and the contract specification.", "ترتيب النقاط وتوجيه السكان ومواصفة العقد.", "Схема точек, подсказки жителям и спецификация договора.")),
        ("belediye", T("Belediye", "Municipalities", "البلديات", "Муниципалитеты"),
         T("Toplama, taşıma, aktarma ve bertaraf hizmet alımı.", "Contracts for collection, transport, transfer and disposal.", "عقود الجمع والنقل والتحويل والتخلص.", "Договоры на сбор, перевозку, перегрузку и удаление."),
         T("2021 değişikliği il belediyelerini ve nüfusu elli binin üzerindeki ilçe belediyelerini üst seviye belge yükümlüleri arasında sayar.", "The 2021 amendment counts provincial municipalities and district municipalities above fifty thousand people among those obliged to hold a higher-level certificate.", "يعدّ تعديل 2021 بلديات المحافظات وبلديات الأقضية فوق خمسين ألف نسمة بين الملتزمة بالشهادة الأعلى.", "Поправка 2021 года относит муниципалитеты иль и районные свыше пятидесяти тысяч жителей к обязанным иметь сертификат более высокого уровня."),
         T("Teknik şartname, performans kriteri ve rapor ritmi.", "The technical specification, performance criteria and a reporting rhythm.", "المواصفة الفنية ومعايير الأداء وإيقاع التقارير.", "Техническая спецификация, критерии и ритм отчётов.")),
        ("santiye", T("İnşaat şantiyesi", "Construction sites", "مواقع البناء", "Стройплощадки"),
         T("Hafriyat, inşaat ve yıkıntı atığı, ambalaj, tehlikeli küçük akımlar.", "Excavation soil, construction and demolition waste, packaging, small hazardous streams.", "تربة الحفر ونفايات البناء والهدم والتغليف وتدفّقات خطرة صغيرة.", "Грунт, строительные и демонтажные отходы, упаковка, небольшие опасные потоки."),
         T("Hafriyat ve belirli inşaat atığında belediye taşıma-kabul belgesi ve taşıyıcı izin belgesi ayrı rejimdir. Süre ve eşik o yönetmelikten okunur.", "For excavation soil and certain construction wastes, the municipal transport-and-acceptance document and the carrier’s permit are a separate regime. Durations and thresholds are read from that regulation.", "لتربة الحفر وبعض نفايات البناء وثيقة نقل وقبول بلدية وإذن الناقل نظام مستقل. المدد والعتبات تُقرأ من تلك اللائحة.", "Для грунта и части строительных отходов документ муниципалитета на перевозку и приём и разрешение перевозчика — отдельный режим. Сроки и пороги читают в том положении."),
         T("Şantiye şartnamesi, ayrıştırma noktası ve kayıt.", "A site specification, a sorting point and records.", "مواصفة الموقع ونقطة فرز وسجل.", "Спецификация площадки, точка сортировки и записи.")),
        ("avm", T("AVM ve ofis", "Malls and offices", "المجمّعات التجارية والمكاتب", "Торговые центры и офисы"),
         T("Ambalaj, organik, ofis kâğıdı, atık yağ ve elektronik.", "Packaging, organics, office paper, waste oil and electronics.", "تغليف وعضوي وورق مكتب وزيوت نفايات وإلكترونيات.", "Упаковка, органика, офисная бумага, масла и электроника."),
         T("2021 metni alışveriş merkezlerini üst seviye sıfır atık belgesi yükümlüleri arasında anar. Ofis plazası ortak yönetimle tek belgeye gidebilir; bunu sistem kaydından teyit ederiz.", "The 2021 text names shopping centres among those obliged to hold a higher-level zero-waste certificate. An office plaza with shared management may go to one certificate; we confirm that from the system record.", "يذكر نص 2021 مراكز التسوق بين الملتزمة بالشهادة الأعلى. قد يذهب مجمع مكاتب بإدارة مشتركة إلى شهادة واحدة؛ نؤكّد ذلك من سجل النظام.", "Текст 2021 года называет торговые центры среди обязанных иметь сертификат более высокого уровня. Офисный комплекс с общей управляющей может идти на один сертификат; это подтверждаем записью в системе."),
         T("Kiracı akışı, ortak alan ve sözleşme kriteri.", "Tenant flows, shared areas and contract criteria.", "تدفّق المستأجرين والمناطق المشتركة ومعايير العقد.", "Потоки арендаторов, общие зоны и критерии договора.")),
    ]

    def body(lang, current, page):
        blocks = []
        first = True
        for sid, title, wastes, duties, help_ in rows:
            photo = SECTOR_PHOTO[sid]
            blocks.append(f"""<section id="{sid}" class="sector-block">{picture(current, photo, title[lang], sizes="(max-width:800px) 100vw, 720px", eager=first)}<h2>{esc(title[lang])}</h2>
        <p><strong>{esc(T("Tipik atık", "Typical waste", "نفايات معتادة", "Типичные отходы")[lang])}.</strong> {esc(wastes[lang])}</p>
        <p><strong>{esc(T("Yükümlülük", "Duties", "الواجب", "Обязанность")[lang])}.</strong> {esc(duties[lang])}</p>
        <p><strong>{esc(T("Bizim hat", "Our line", "خطّنا", "Наша линия")[lang])}.</strong> {esc(help_[lang])}</p></section>""")
            first = False
        nav = "".join(f'<li><a href="#{sid}">{esc(title[lang])}</a></li>' for sid, title, *_ in rows)
        return f"""{hero(page, lang, current, T("Kurum türleri", "Kinds of organisation", "أنواع الجهات", "Типы организаций")[lang], lede[lang])}
    <div class="wrap layout"><article class="prose">{''.join(blocks)}</article>
    <aside class="aside"><h2>{esc(UI_ON(lang))}</h2><ul>{nav}</ul><a class="btn" href="{L(lang, current, "assess")}">{esc(T("Tesis türünü yazın", "Name the site", "اذكر نوع المنشأة", "Назовите тип площадки")[lang])}</a></aside>
    </div>{finish(lang, current)}"""

    return dict(key="sectors", kind="page", h1=h1, crumb=h1,
                title=T("Sektörler | Almita Atık Yönetimi", "Sectors | Almita Waste Management", "القطاعات | ألمیتا", "Отрасли | Almita"),
                description=T(
                    "Sanayi, OSB, otel, hastane, okul, site, belediye, şantiye ve AVM için tipik atık ve yükümlülük. Müşteri adı yoktur.",
                    "Typical wastes and duties for industry, hotels, hospitals, schools, estates, municipalities, sites and malls. No client names.",
                    "نفايات وواجبات معتادة للصناعة والفنادق والمستشفيات والمدارس والمجمّعات والبلديات والمواقع والمراكز. بلا أسماء عملاء.",
                    "Типичные отходы и обязанности: промышленность, отели, больницы, школы, комплексы, муниципалитеты, стройки и ТЦ. Без имён клиентов.",
                ), body=body)


def UI_ON(lang):
    from engine import UI
    return UI["on_this"][lang]


def esg():
    h1 = T("ESG ve sürdürülebilirlik verisi", "ESG and sustainability data", "بيانات ESG والاستدامة", "Данные ESG и устойчивости")
    lede = T(
        "Atık verisini, sürdürülebilirlik raporunun isteyeceği kırılıma hazırlarız. Güvence denetimi veya derecelendirme yapmayız.",
        "We prepare waste data in the splits a sustainability report asks for. We do not provide assurance or a rating.",
        "نجهّز بيانات النفايات بالتقسيم الذي يطلبه تقرير الاستدامة. لا نقدّم ضمانًا ولا تصنيفًا.",
        "Готовим данные об отходах в разрезах, которые ждёт отчёт об устойчивости. Заверения и рейтинга не даём.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, "GRI 306 · ESRS E5", lede[lang])}
    <div class="wrap layout"><article class="prose">
      <p>{esc(T("GRI 306; üretilen atığı, bertaraftan uzaklaştırılanı ve bertarafa gideni, tehlikeli ve tehlikesiz ile tesis içi ve tesis dışı kırılımında ister. ESRS E5, kaynak çıkışlarını sorar. Sera gazı protokolünde Scope 3 kategori 5, operasyonda oluşan atığın yöntemine bakar. CSRD kapsamındaki bir alıcı, tedarikçisinden bu kırılımı isteyebilir. Türkiye’de KGK sürdürülebilirlik standartları kapsamındaki şirketler de atık verisine ihtiyaç duyabilir. Eşik rakamlarını burada tekrarlamıyoruz; güncel tebliğden okunur.", "GRI 306 asks for waste generated, waste diverted from disposal and waste directed to disposal, split by hazardous and non-hazardous and by on-site and off-site. ESRS E5 asks about resource outflows. Under the Greenhouse Gas Protocol, Scope 3 category 5 looks at waste from operations by method. A buyer in scope of CSRD may ask a supplier for these splits. Companies in scope of the Turkish public oversight sustainability standards may need waste data too. We do not repeat threshold figures here; they are read from the current communiqué.", "يطلب GRI 306 النفايات المتولّدة وما حُوِّل عن التخلص وما وُجِّه إلى التخلص، مع فصل الخطِر وغير الخطِر وداخل المنشأة وخارجها. يسأل ESRS E5 عن مخرجات الموارد. الفئة 5 من النطاق 3 تنظر إلى نفايات التشغيل حسب الطريقة. قد يطلب مشترٍ داخل CSRD هذا التقسيم من مورّده. قد تحتاج الشركات داخل معايير الاستدامة التركية إلى بيانات النفايات أيضًا. لا نكرر أرقام العتبات هنا؛ تُقرأ من التبليغ النافذ.", "GRI 306 просит образованные отходы, отведённые от удаления и направленные на удаление, с делением на опасные и неопасные, на площадке и вне её. ESRS E5 спрашивает об исходящих потоках ресурсов. Scope 3 категория 5 смотрит на отходы операций по методу. Покупатель в периметре CSRD может запросить эти разрезы у поставщика. Компаниям в периметре турецких стандартов устойчивости данные тоже могут понадобиться. Пороговые цифры здесь не повторяем: их читают в действующем документе.")[lang])}</p>
      <h2 id="ne">{esc(T("Ne hazırlarız", "What we prepare", "ماذا نجهّز", "Что готовим")[lang])}</h2>
      <ul>
        <li>{esc(T("Tür, tehlikeli olup olmadığı, tesis içi veya dışı, geri kazanım veya bertaraf.", "Type, hazardous or not, on-site or off-site, recovery or disposal.", "النوع، خطِر أو لا، داخل المنشأة أو خارجها، استرجاع أو تخلص.", "Тип, опасный или нет, на площадке или вне, переработка или удаление.")[lang])}</li>
        <li>{esc(T("Dönem toplamı ve alıcı tesis.", "Period totals and the receiving facility.", "مجموع الفترة والمنشأة المستلمة.", "Итоги периода и принимающая площадка.")[lang])}</li>
        <li>{esc(T("Rapora girecek tablo. Güvence cümlesi yazmayız.", "A table the report can use. We do not write an assurance sentence.", "جدول يستخدمه التقرير. لا نكتب جملة ضمان.", "Таблица для отчёта. Фразу заверения не пишем.")[lang])}</li>
      </ul>
      <p>{esc(T("Danışmanlık, atık verisini bu kırılımda bugün dizer. ERP’de ESG tablosu sıradaki sürümdedir; kayıt ve beyan taslağı bugünkü ekrandadır.", "Consultancy arranges the waste data in these splits today. The ESG table in the ERP is in the next release; records and the declaration draft are on the screen now.", "ترتّب الاستشارة بيانات النفايات بهذا التقسيم اليوم. جدول ESG في ERP في الإصدار التالي؛ السجلات ومسودة الإقرار على شاشة اليوم.", "Консалтинг раскладывает данные об отходах по этим разрезам уже сегодня. Таблица ESG в ERP — в следующем выпуске; записи и черновик декларации — на сегодняшнем экране.")[lang])}</p>
      <p><a href="{L(lang, current, "erp")}">ERP</a> · <a href="{L(lang, current, "consult")}">{esc(T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг")[lang])}</a></p>
    </article>
    {aside(lang, '<ol><li><a href="#ne">' + esc(T("Ne hazırlarız", "What we prepare", "ماذا نجهّز", "Что готовим")[lang]) + '</a></li></ol>', L(lang, current, "assess"), T("Veri için yazın", "Write about the data", "اكتب عن البيانات", "Написать о البيانات")[lang])}
    </div>{finish(lang, current)}"""

    return dict(key="esg", kind="service", service_name=h1, h1=h1, crumb=T("ESG", "ESG", "ESG", "ESG"),
                title=T("Atık verisi ve ESG raporları | Almita", "Waste data for ESG reports | Almita", "بيانات النفايات لتقارير ESG | ألمیتا", "Данные об отходах для ESG | Almita"),
                description=T(
                    "Atık verisini GRI 306, ESRS E5 ve Scope 3 kategori 5 kırılımına hazırlarız. Güvence denetimi yapmayız.",
                    "We prepare waste data for GRI 306, ESRS E5 and Scope 3 category 5. We do not provide assurance.",
                    "نجهّز بيانات النفايات لتقسيم GRI 306 وESRS E5 والفئة 5 من النطاق 3. لا نقدّم ضمانًا.",
                    "Готовим данные для GRI 306, ESRS E5 и Scope 3 категории 5. Заверения не даём.",
                ), body=body)


def pages_a():
    return [home(), spec(), consult(), impl(), erp(), sectors(), esg()]

