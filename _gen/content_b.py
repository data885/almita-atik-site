"""Guides, tools, FAQ, checklists, trust, about, contact, assessment."""

import json

from engine import T, UI, esc
from shared import L, aside, finish, hero

ART_DATE = "2026-12-07"


def guide_index():
    h1 = T("Teknik Rehberler", "Technical Guides", "الأدلة الفنية", "Технические руководства")
    lede = T(
        "Yürürlükteki atık yönetimi mevzuatına dayalı dört temel rehber: ihale teknik şartnamesi, Sıfır Atık belge seviyeleri, geçici depolama ve yıllık atık beyanı.",
        "Four foundational guides grounded in current waste management regulations: tender specifications, Zero-Waste certification, temporary storage and annual declarations.",
        "أربعة أدلة مرجعية تستند إلى اللوائح النافذة: المواصفات الفنية، مستويات صفر نفايات، التخزين المؤقت والإقرار السنوي.",
        "Четыре базовых руководства по действующему законодательству: тендерные ТЗ, сертификация «Ноль отходов», временное хранение и годовая декларация.",
    )
    cards = [
        ("guide_spec", T("İhale Teknik Şartnamesi Nasıl Kurulur?", "How to Build a Waste Tender Specification", "كيف تُصاغ كراسة المواصفات الفنية؟", "Как составить тендерную спецификацию"),
         T("Atık hizmeti alımında kapsam, kodlar, lisans koşulları ve ölçülebilir performans kriterleri.", "Scope boundaries, waste codes, licensing rules and measurable contractor KPIs.", "تحديد النطاق والرموز واشتراطات التراخيص ومعايير الأداء القابلة للقياس.", "Границы объёма, коды, лицензии и измеримые KPI для подрядчика.")),
        ("guide_zero", T("Sıfır Atık Belge Seviyeleri ve Takvim", "Zero-Waste Certificate Tiers & Timelines", "مستويات شهادة صفر نفايات والمدد", "Уровни сертификата «Ноль отходов»"),
         T("Temel, gümüş, altın ve platin seviyeler ile 24 aylık üst seviye geçiş kuralı.", "Basic, silver, gold and platinum levels, five-year validity and the 24-month upgrade cycle.", "المستويات الأربعة، صلاحية خمس سنوات، وقاعدة الترقية بعد 24 شهرًا.", "Четыре уровня сертификации, срок действия пять лет и правило 24 месяцев.")),
        ("guide_store", T("Geçici Depolama Süreleri ve İzin Eşiği", "Temporary Storage Limits & Permit Thresholds", "مدد التخزين المؤقت وعتبة الترخيص", "Сроки временного хранения и разрешения"),
         T("Tehlikeli atıkta 6 ay, tehlikesizde 1 yıl sınırı, etiketleme ve 1.000 kg/ay izin eşiği.", "Six-month hazardous and one-year non-hazardous storage limits, labelling and the 1,000 kg permit threshold.", "مهلة 6 أشهر للخطِر وسنة لغير الخطِر، ومعايير الملصقات وعتبة 1000 كغ.", "Лимиты 6 месяцев и 1 год, маркировка и порог 1000 кг в месяц.")),
        ("guide_decl", T("Yıllık Atık Beyanı Rehberi", "Annual Waste Declaration Guide", "دليل الإقرار السنوي للنفايات", "Руководство по годовой декларации"),
         T("Ocak–Mart beyan penceresi, EÇBS onay süreci ve 5 yıllık arşiv yükümlülüğü.", "The January–March filing window, online approval steps and the five-year retention requirement.", "نافذة التقديم من يناير إلى مارس وإجراءات الاعتماد والحفظ لمدة خمس سنوات.", "Окно подачи с января по март, подтверждение онлайн и пятилетнее хранение.")),
    ]

    def body(lang, current, page):
        html = []
        for key, title, text in cards:
            html.append(f'<a class="guide-card" href="{L(lang, current, key)}"><p class="card-index">{esc(ART_DATE)}</p><h2>{esc(title[lang])}</h2><p>{esc(text[lang])}</p></a>')
        return f"""{hero(page, lang, current, T("Bilgi Merkezi", "Knowledge Hub", "مركز المعرفة", "База знаний")[lang], lede[lang])}
    <div class="wrap" style="padding:2.5rem 0 3.5rem"><div class="guides">{''.join(html)}</div></div>
    {finish(lang, current)}"""

    return dict(key="guide", kind="page", h1=h1, crumb=T("Rehber", "Guides", "الدليل", "Справочник"),
                title=T("Teknik Rehberler | Almita Atık Yönetimi", "Technical Guides | Almita Waste Management", "الأدلة الفنية | ألمیتا", "Руководства | Almita"),
                description=T(
                    "İhale teknik şartnamesi, Sıfır Atık seviyeleri, geçici depolama süreleri ve yıllık atık beyanı hakkında teknik rehberler.",
                    "Technical guides on tender specifications, Zero-Waste levels, temporary storage and annual waste declarations.",
                    "أدلة فنية حول المواصفات، مستويات صفر نفايات، التخزين المؤقت والإقرار السنوي.",
                    "Технические руководства по спецификациям, уровням «Ноль отходов», хранению и декларациям.",
                ), body=body)


def _article(key, h1, title, description, crumb, paras, sources):
    def body(lang, current, page):
        body_html = "".join(f"<p>{esc(p[lang])}</p>" if isinstance(p, dict) else p(lang, current) for p in paras)
        src = "".join(f"<li>{esc(s[lang])}</li>" for s in sources)
        return f"""{hero(page, lang, current, ART_DATE, description[lang])}
    <div class="wrap layout"><article class="prose">
      {body_html}
      <h2>{esc(T("Dayanak", "Sources", "السند", "Основание")[lang])}</h2>
      <ul>{src}</ul>
      <p><a href="{L(lang, current, "guide")}">{esc(T("Rehbere dön", "Back to the guides", "العودة إلى الدليل", "К справочнику")[lang])}</a></p>
    </article>
    {aside(lang, f'<p><a href="{L(lang, current, "assess")}">{esc(UI["assess"][lang])}</a></p>', L(lang, current, "contact"), UI["contact"][lang])}
    </div>{finish(lang, current)}"""

    return dict(key=key, kind="article", h1=h1, title=title, description=description, crumb=crumb,
                trail=["guide"], body=body)


def articles():
    spec = _article(
        "guide_spec",
        T("Atık Hizmeti İhalelerinde Teknik Şartname Hazırlığı", "Engineering a Waste-Service Tender Specification", "صياغة المواصفات الفنية لمناقصات النفايات", "Разработка технической спецификации на вывоз отходов"),
        T("Atık Hizmeti İhalelerinde Teknik Şartname | Almita", "Waste-Service Tender Specification Guide | Almita", "المواصفات الفنية لمناقصات النفايات | ألمیتا", "Тендерная спецификация по отходам | Almita"),
        T("Kapsam, atık kodları, toplama sıklığı, lisans şartları ve ölçülebilir performans kriterleriyle eksiksiz teknik şartname çerçevesi.", "A complete specification framework covering scope, waste codes, frequency, licensing and measurable contractor KPIs.", "إطار متكامل للمواصفات يغطي النطاق والرموز ووتيرة الجمع والتراخيص ومؤشرات الأداء القابلة للقياس.", "Структура ТЗ: объём, коды отходов, периодичность, лицензии и измеримые KPI подрядчика."),
        T("Teknik şartname", "Technical specification", "المواصفة الفنية", "Техническая спецификация"),
        [
            T("Teknik şartname, yüklenicinin sahadaki operasyonel yükümlülüklerini tanımlayan temel teknik metindir. İdari şartname ve sözleşme hukuku idarenin ilgili birimlerince yürütülürken, teknik metnin atık türü, atık kodu, toplama sıklığı ve kayıt standartlarını belirsizliğe yer bırakmayacak şekilde tarif etmesi gerekir.", "A technical specification defines the contractor’s operational obligations on site. While administrative and legal terms belong to procurement counsel, the technical text must state exact waste names, codes, collection frequencies and recordkeeping standards.", "تحدّد المواصفة الفنية التزامات المقاول التشغيلية في الموقع؛ ويجب أن تصوغ بوضوح أنواع النفايات ورموزها وتواتر جمعها ومعايير توثيقها دون غموض.", "Техническая спецификация определяет операционные обязательства подрядчика. Документ должен однозначно фиксировать виды, коды, график вывоза и порядок учёта."),
            T("Sağlıklı bir şartname hazırlığı saha tespiti ile başlar. Tesisin ürettiği atıklar yerinde incelenerek yürürlükteki atık listesinden karşılık gelen kodlar seçilir. Atık kodları netleştirilmeden alınan teklifler aynı hizmet kapsamını fiyatlamaz.", "Effective specification engineering begins with a physical site audit. Wastes are inspected on site and matched to official catalogue codes so every bidder prices the exact same scope.", "يبدأ الإعداد السليم بمعاينة ميدانية للموقع واختيار الرموز المطابقة من القائمة النافذة، بما يضمن تسعير جميع العروض للنطاق نفسه.", "Подготовка ТЗ начинается с осмотра площадки и подбора кодов из действующего перечня — только так участники тендера оценивают сопоставимый объём работ."),
            T("Toplama sıklığı, ekipman standartları, personel yetkinliği ve çevre lisansı şartları aynı maddede bütünleştirilmelidir. Genel ifadeler yerine araç tipi, konteyner kapasitesi ve alıcı lisansının ilgili atık kodunu kapsama zorunluluğu açıkça yazılmalıdır.", "Collection frequencies, equipment standards, crew qualifications and environmental licensing belong in one cohesive clause—specifying container specs and mandatory waste-code coverage on the carrier’s licence.", "تُدمج وتيرة الجمع ومعايير المعدات وكفاءة الطاقم واشتراطات التراخيص في بند متكامل يحدّد سعات الحاويات وتغطية الترخيص لرموز النفايات.", "Частота вывоза, требования к технике, персоналу и лицензии объединяются в едином разделе с обязательным указанием покрытия кодов отходов."),
            T("Performans kriterleri ölçülebilir olmalıdır: planlanan turların tamamlanması, ayrıştırma kalitesi, kantar/teslim miktarının kayda geçirilmesi ve beyan döneminin kapatılması. Bu göstergeler Almita ERP atık modülündeki alanlarla birebir örtüşür; böylece sözleşme denetimi dijital kayıt üzerinden izlenir.", "Performance criteria must be measurable: completed rounds, segregation purity, recorded handover tonnages and timely period closeouts. These metrics mirror the exact fields tracked in Almita ERP.", "يجب أن تكون معايير الأداء قابلة للقياس من حيث إتمام الجولات وجودة الفرز وتوثيق الكميات؛ وتنطبق هذه الحقول مع وحدة Almita ERP.", "KPI должны измеряться: выполнение рейсов, чистота сортировки, фиксация тоннажа и закрытие периодов. Эти показатели совпадают с полями Almita ERP."),
            T("Cezai şart oranları kurumun hukuk ve ihale birimleriyle koordineli biçimde belirlenir. Teknik şartnameye atık kodu listesi, saha yerleşim krokisi ve standart raporlama formatı teknik ek olarak dahil edilir.", "Penalty schedules are aligned with legal counsel, and the final package attaches the facility waste code list, site layout sketch and reporting template as technical annexes.", "تُصاغ نسب الجزاءات بالتنسيق مع الإدارة القانونية، وتُرفق قائمة الرموز ومخطّط الموقع ونموذج التقرير كملاحق فنية.", "Шкала санкций согласовывается с юристами заказчика, а перечень кодов, схема площадки и шаблон отчёта прилагаются как технические приложения."),
        ],
        [T("Atık Yönetimi Yönetmeliği, yürürlükteki atık listesi ve beyan hükümleri.", "Waste Management Regulation, official waste list and declaration provisions.", "لائحة إدارة النفايات وقائمة النفايات النافذة وأحكام الإقرار.", "Регламент об отходах, действующий перечень и нормы по декларациям."),
         T("Almita ERP atık modülü performans ve kayıt veri modeli.", "Almita ERP waste module performance and audit data model.", "نموذج بيانات الأداء والسجلات في وحدة Almita ERP.", "Модель данных учёта и KPI модуля Almita ERP.")],
    )
    zero = _article(
        "guide_zero",
        T("Sıfır Atık Belgesi Seviyeleri ve Başvuru Süreci", "Zero-Waste Certificate Levels & Upgrade Rules", "مستويات شهادة صفر نفايات ومسار التقديم", "Уровни сертификата «Ноль отходов» и сроки"),
        T("Sıfır Atık Belgesi Seviyeleri | Almita", "Zero-Waste Certificate Levels | Almita", "مستويات شهادة صفر نفايات | ألمیتا", "Уровни сертификата «Ноль отходов» | Almita"),
        T("Temel, gümüş, altın ve platin belge seviyeleri, beş yıllık geçerlilik süresi ve 24 aylık üst seviye başvuru takvimi.", "Four certification tiers, five-year validity, renewal lead times and the 24-month transition rule.", "المستويات الأربعة للشهادة، وصلاحية خمس سنوات، وقاعدة الترقية بعد 24 شهرًا.", "Четыре уровня сертификата, пятилетний срок действия и правило 24 месяцев."),
        T("Belge seviyeleri", "Certificate levels", "مستويات الشهادة", "Уровни сертификата"),
        [
            T("Sıfır Atık Yönetmeliği belge sistemini dört seviyede düzenler: Temel, Gümüş, Altın ve Platin. Temel seviye kriterleri yönetmelik ekinde yer alırken, üst seviye belgelendirme değerlendirmesi Bakanlık tarafından yayımlanan puanlama ve uygulama usulüne göre yürütülür.", "The Zero Waste Regulation structures certification into four tiers: Basic, Silver, Gold and Platinum. Basic criteria sit in the regulation annex, while higher tiers follow the Ministry’s official scoring methodology.", "تنظّم لائحة صفر نفايات الشهادة في أربعة مستويات: أساسي، وفضي، وذهبي، وبلاتيني؛ حيث تُقاس المستويات العليا وفق منهجية التقييم المعتمدة من الوزارة.", "Регламент «Ноль отходов» выделяет четыре уровня: базовый, серебро, золото и платина. Базовые критерии закреплены в приложении, а высшие уровни оцениваются по методике министерства."),
            T("9 Ekim 2021 tarihli yönetmelik değişikliği, Gümüş, Altın veya Platin belge başvurusunu Temel seviye belgenin alınmasından itibaren yirmi dört ay sonrasına bağlar. Aynı düzenleme; il belediyelerini, nüfusu 50.000 üzeri ilçe belediyelerini, OSB’leri, AVM’leri, havalimanlarını, limanları, 250 oda ve üzeri konaklama tesislerini, zincir marketleri ve üniversiteleri üst seviye belge kapsamında tanımlar.", "The 9 October 2021 amendment requires 24 months after the Basic certificate before applying for Silver, Gold or Platinum—covering provincial and >50k district municipalities, OIZs, malls, airports, ports, 250+ room hotels, retail chains and universities.", "يربط تعديل 9 أكتوبر 2021 التقديم للمستوى الفضي أو الذهبي أو البلاتيني بمرور 24 شهرًا على الشهادة الأساسية، ويشمل البلديات الكبرى والمناطق الصناعية والمولات والمطارات والموانئ والفنادق ذات 250 غرفة فأكثر والجامعات.", "Поправка от 9 октября 2021 года устанавливает 24 месяца после базового сертификата для подачи на серебро, золото или платину для промзон, ТЦ, вузов, отелей от 250 номеров и крупных муниципалитетов."),
            T("Sıfır Atık Belgesi beş yıl geçerlidir ve geçerlilik bitiminden en az üç ay önce yenileme başvurusu yapılır. Resmî belge Çevre, Şehircilik ve İklim Değişikliği İl Müdürlüğü tarafından düzenlenir; Almita saha kurulumunu ve başvuru dosyasını eksiksiz biçimde hazırlar.", "The certificate remains valid for five years, with renewal applications due at least three months prior to expiry. Official certificates are issued by Provincial Directorates; Almita prepares the physical setup and full compliance file.", "تسري الشهادة خمس سنوات وتُجدَّد قبل انتهائها بثلاثة أشهر على الأقل عبر مديرية المحافظة، بينما تتولى ألمیتا تجهيز الموقع وإعداد الملف الكامل.", "Сертификат действует пять лет с подачей на продление минимум за три месяца до окончания. Документ выдаёт провинциальное управление, а Almita готовит площадку и досье."),
            T("Ek-1 kapsamındaki uygulama takvimi tesis türüne ve faaliyete başlama tarihine göre değerlendirilir. Yeni faaliyete geçen Ek-1 kapsamındaki işletmelerin başlangıç tarihinden itibaren bir yıl içinde Sıfır Atık Yönetim Sistemine geçişi öngörülür; her kurumun kapsamı güncel Ek-1 metni üzerinden doğrulanır.", "Annex 1 implementation timelines depend on facility category and commencement date, with newly operating Annex 1 sites given one year to transition. Each facility’s exact obligations are verified against the current Annex 1 text.", "يُقرأ الجدول الزمني للملحق 1 وفق نوع المنشأة وتاريخ بدء النشاط، حيث يُمنح المرفق الجديد مهلة سنة للانتقال، ويُؤكّد النطاق من النص النافذ.", "Сроки внедрения по Приложению 1 зависят от типа объекта и даты запуска; для новых объектов предусмотрен годичный переходный период по актуальному приложению."),
        ],
        [T("Sıfır Atık Yönetmeliği, 12 Temmuz 2019 tarihli Resmî Gazete, Madde 15 ve Madde 17.", "Zero Waste Regulation, Official Gazette of 12 July 2019, Articles 15 and 17.", "لائحة صفر نفايات، الجريدة الرسمية في 12 تموز/يوليو 2019، المادتان 15 و17.", "Положение о нулевых отходах, Официальная газета от 12 июля 2019, статьи 15 и 17."),
         T("9 Ekim 2021 tarihli Sıfır Atık Yönetmeliği Değişikliği, Madde 16 ve Madde 17.", "Amendment of 9 October 2021, Official Gazette, Articles 16 and 17.", "تعديل 9 تشرين الأول/أكتوبر 2021، الجريدة الرسمية، المادتان 16 و17.", "Поправка от 9 октября 2021, Официальная газета, статьи 16 и 17.")],
    )
    store = _article(
        "guide_store",
        T("Geçici Depolama Süreleri, Etiketleme ve İzin Şartları", "Temporary Storage Limits, Labelling & Permits", "مدد التخزين المؤقت والملصقات واشتراطات الإذن", "Временное хранение: сроки, маркировка и разрешения"),
        T("Geçici Depolama Süreleri ve İzin | Almita", "Temporary Storage Periods & Permits | Almita", "مدد التخزين المؤقت والإذن | ألمیتا", "Сроки временного хранения и разрешение | Almita"),
        T("Tehlikeli atıkta 6 ay, tehlikesizde 1 yıl depolama sınırı, zorunlu etiket bilgileri ve aylık 1.000 kg izin eşiği.", "Six-month hazardous and one-year non-hazardous storage limits, mandatory labelling and the 1,000 kg/month permit threshold.", "حدّ 6 أشهر للنفايات الخطرة وسنة لغير الخطرة، وبيانات الملصق الإلزامية وعتبة إذن 1000 كغ شهريًا.", "Сроки 6 месяцев и 1 год, обязательная маркировка и порог 1000 кг в месяц для разрешения."),
        T("Geçici depolama", "Temporary storage", "التخزين المؤقت", "Временное хранение"),
        [
            T("Atık Yönetimi Yönetmeliği’nin 13. maddesi, atıkların üretildiği tesis sınırları içinde türüne göre ayrı ve güvenli biçimde geçici depolanmasını zorunlu kılar. Birbirleriyle kimyasal reaksiyona girebilecek atıklar kesinlikle aynı bölümde tutulmaz.", "Article 13 of the Waste Management Regulation requires waste to be stored temporarily at its place of generation, segregated by type so reactive streams never come into contact.", "تلزم المادة 13 من لائحة إدارة النفايات بتخزين النفايات مؤقتًا في موقع إنتاجها بشكل منفصل وآمن دون خلط المواد القابلة للتفاعل.", "Статья 13 регламента обязывает временно хранить отходы на месте образования раздельно по видам, исключая контакт реакционноспособных потоков."),
            T("Tıbbi atıklar hariç olmak üzere, geçici depolama alanında tehlikeli atıklar en fazla altı ay, tehlikesiz atıklar ise en fazla bir yıl bekletilebilir. Tıbbi atıklar kendi özel yönetmeliğindeki kısa süreli bertaraf kurallarına tabidir.", "Excluding medical waste, hazardous waste may remain in temporary storage for at most six months and non-hazardous waste for at most one year. Medical waste follows its own stricter disposal timeline.", "باستثناء النفايات الطبية، تبقى النفايات الخطرة ستة أشهر كحد أقصى وغير الخطرة سنة واحدة في التخزين المؤقت.", "За исключением медицинских отходов, опасные могут храниться не более 6 месяцев, а неопасные — не более 1 года."),
            T("Her atık kabı veya alanı üzerinde tehlikeli/tehlikesiz sınıfı, atık kodu, miktarı ve depolama başlangıç tarihi açıkça etiketlenmelidir. Bu tarih yasal bekleme süresinin başlangıcıdır; Almita ERP atık modülü bu tarihi otomatik geri sayıma bağlar.", "Every container must carry a clear label showing hazard status, waste code, quantity and storage start date. Almita ERP links this entry date directly to an automated countdown timer.", "يجب أن يحمل كل وعاء ملصقًا يبيّن التصنيف والرمز والكمية وتاريخ بدء التخزين؛ ويربط Almita ERP هذا التاريخ بعدّاد تنبيه تلقائي.", "Каждая ёмкость маркируется классом опасности, кодом отхода, объёмом и датой начала хранения, к которой Almita ERP привязывает таймер."),
            T("Aylık 1.000 kg’dan az tehlikeli atık üreten tesisler geçici depolama izninden muaftır; 1.000 kg ve üzerinde üretimde İl Müdürlüğünden geçici depolama izni alınır. Tesis dışı depolama miktardan bağımsız olarak izne tabidir ve tüm tehlikeli atık depolama alanları için zorunlu mali sorumluluk sigortası gereklidir.", "Sites generating under 1,000 kg/month of hazardous waste are exempt from a storage permit, whereas ≥1,000 kg/month requires provincial authorization. Compulsory hazardous waste liability insurance applies regardless of volume.", "تُعفى المنشآت التي تنتج أقل من 1000 كغ شهريًا من الخطِر، بينما يلزم إذن مديرية المحافظة عند بلوغ هذا الحد، مع إلزامية التأمين المالي بغض النظر عن الكمية.", "Предприятия с объёмом до 1000 кг/мес опасных отходов освобождены от разрешения, свыше — требуется разрешение управления, а страхование ответственности обязательно при любом объёме."),
        ],
        [T("Atık Yönetimi Yönetmeliği, Madde 13 (mevzuat.gov.tr).", "Waste Management Regulation, Article 13 (mevzuat.gov.tr).", "لائحة إدارة النفايات، المادة 13 (mevzuat.gov.tr).", "Положение об отходах, статья 13 (mevzuat.gov.tr).")],
    )
    decl = _article(
        "guide_decl",
        T("Yıllık Atık Beyanı ve EÇBS Hazırlık Rehberi", "Annual Waste Declaration & EÇBS Guide", "دليل الإقرار السنوي للنفايات", "Годовая декларация об отходах"),
        T("Yıllık Atık Beyanı Rehberi | Almita", "Annual Waste Declaration Guide | Almita", "دليل الإقرار السنوي للنفايات | ألمیتا", "Годовая декларация об отходах | Almita"),
        T("Her yıl Ocak–Mart döneminde doldurulan yıllık atık beyan formu, beş yıl saklama yükümlülüğü ve UATF/MoTAT mutabakatı.", "Annual waste declarations open from January through March with five-year record retention and manifest reconciliation.", "نموذج الإقرار السنوي المفتوح بين يناير ومارس مع التزام الحفظ خمس سنوات ومطابقة UATF/MoTAT.", "Ежегодная форма с января по март, пятилетнее хранение и сверка UATF/MoTAT."),
        T("Atık beyanı", "Waste declaration", "إقرار النفايات", "Декларация об отходах"),
        [
            T("Atık Yönetimi Yönetmeliği’nin 9. maddesi gereğince atık üreticileri bir önceki takvim yılına ait atık beyan formunu her yıl Ocak ayından itibaren en geç Mart ayı sonuna kadar Bakanlığın çevrimiçi sistemi üzerinden doldurup onaylamak ve çıktısını beş yıl saklamakla yükümlüdür.", "Article 9 of the Waste Management Regulation obliges waste producers to complete and approve the previous year’s declaration in the Ministry portal between January and the end of March, retaining records for five years.", "بموجب المادة 9 من لائحة إدارة النفايات يلتزم منتج النفايات بتعبئة واعتماد إقرار السنة السابقة إلكترونيًا بين يناير ونهاية مارس وحفظ النسخة خمس سنوات.", "По статье 9 регламента производитель обязан подать и утвердить декларацию за прошлый год с января по конец марта и хранить документ пять лет."),
            T("31 Mart son tarihinin yaklaştığı dönemlerde yoğunluk ve eksik belge kaynaklı hata riski artar. Sitedeki yükümlülük takvimi aracı mevcut tarihe göre aktif veya yaklaşan beyan dönemini anlık olarak gösterir.", "Approaching the 31 March deadline increases the risk of errors from incomplete records. Our Obligation Calendar tool tracks the active or upcoming declaration window in real time.", "مع اقتراب مهلة 31 مارس تزداد مخاطر الأخطاء بسبب نقص السجلات؛ وتعرض أداة التقويم في موقعنا نافذة الإقرار النشطة أو المقبلة تلقائيًا.", "Приближение срока 31 марта повышает риск ошибок из-за неполных данных; наш инструмент календаря автоматически отслеживает текущее окно подачи."),
            T("Doğru bir beyan; dönem içinde lisanslı tesislere gönderilen atıklar ile stokta bekleyen miktarların tam mutabakatını gerektirir. Almita ERP atık kodu, işlem türü ve alıcı tesis verilerini otomatik derleyerek onaya hazır beyan taslağı üretir; resmî onay tesisin kendi Bakanlık hesabından yapılır.", "Accurate filings reconcile dispatched waste with year-end inventory across waste codes, treatment methods and receivers. Almita ERP compiles an audit-ready declaration draft while official submission stays under your Ministry account.", "يتطلّب الإقرار الدقيق مطابقة الكميات المرسلة والمتبقية حسب الرمز والمعالجة والمستلم؛ ويُنتج Almita ERP مسودة جاهزة للاعتماد عبر حساب المنشأة الرسمي.", "Корректная декларация требует сверки отгрузок и остатков по кодам, операциям и получателям. Almita ERP формирует черновик, а подачу выполняет сама площадка."),
            T("Endüstriyel atık yağlar ve bitkisel atık yağlar gibi özel atık gruplarının da kendine özgü Mart sonu bildirim hükümleri bulunduğu için genel beyanla birlikte paralel kontrol edilmesi önerilir.", "Special waste regimes—such as waste mineral oils and used cooking oils—also carry end-of-March reporting provisions and should be audited alongside the main declaration.", "تخضع الزيوت الصناعية والنباتية المستعملة لأحكام إبلاغ خاصة بنهاية مارس، لذا يُوصى بمراجعتها بالتوازي مع الإقرار العام.", "Специальные потоки, включая отработанные и растительные масла, также имеют мартовские сроки отчётности и проверяются параллельно."),
        ],
        [T("Atık Yönetimi Yönetmeliği, Madde 9 (mevzuat.gov.tr).", "Waste Management Regulation, Article 9 (mevzuat.gov.tr).", "لائحة إدارة النفايات، المادة 9 (mevzuat.gov.tr).", "Положение об отходах, статья 9 (mevzuat.gov.tr).")],
    )
    return [spec, zero, store, decl]


FAQ = [
    (T("Sıfır Atık Belgesi’ni Almita mı düzenliyor?", "Does Almita issue the Zero Waste Certificate?", "هل تصدر ألمیتا شهادة صفر نفايات؟", "Выдаёт ли Almita сертификат «Ноль отходов»?"),
     T("Resmî Sıfır Atık Belgesi Çevre, Şehircilik ve İklim Değişikliği İl Müdürlüğü tarafından düzenlenir. Almita; saha altyapısının kurulmasını, personel eğitimini ve başvuru dosyasının denetime tam hazır hâle getirilmesini üstlenir.", "Official certificates are issued by the Provincial Directorate of Environment. Almita manages site infrastructure setup, staff training and full compliance dossier preparation prior to filing.", "تصدر الشهادة الرسمية عن مديرية البيئة بالمحافظة، وتتولّى ألمیتا تجهيز البنية التحتية الميدانية وتدريب الكوادر وإعداد ملف التقديم جاهزًا للتدقيق.", "Официальный сертификат выдаёт провинциальное управление экологии. Almita обеспечивает оснащение площадки, обучение персонала и полную подготовку досье к подаче.")),
    (T("Atıkların fiziksel taşımasını Almita mı yapıyor?", "Does Almita physically transport the waste?", "هل تتولّى ألمیتا النقل الفعلي للنفايات؟", "Осуществляет ли Almita физическую перевозку отходов?"),
     T("Atık taşıma ve bertaraf işlemleri yalnızca Bakanlık tarafından yetkilendirilmiş lisanslı firmalarca yapılır. Almita; teknik şartnamelerin hazırlanmasını, lisans kapsamı doğrulamasını ve lisanslı firmalarla operasyonel koordinasyonu yönetir.", "Physical collection and disposal are executed exclusively by Ministry-licensed carriers. Almita handles technical specifications, licence scope verification and operational coordination.", "يتم النقل والتخلص حصرًا عبر شركات مرخّصة من الوزارة، بينما تدير ألمیتا المواصفات الفنية والتحقق من التراخيص والتنسيق التشغيلي.", "Перевозку и утилизацию выполняют только лицензированные перевозчики. Almita отвечает за ТЗ, проверку объёма лицензий и координацию.")),
    (T("Teknik şartname hizmeti hangi kurumlar için uygundur?", "Which organizations is technical specification drafting built for?", "ما الجهات التي تناسبها خدمة إعداد المواصفات الفنية؟", "Для каких организаций подходит разработка спецификаций?"),
     T("Atık toplama, taşıma veya bertaraf hizmeti satın alan tüm sanayi işletmeleri, OSB’ler, belediyeler, hastaneler, oteller, AVM ve site yönetimleri ile yüklenici seçen kamu/özel idareler için hazırlanır.", "It serves industrial plants, OIZs, municipalities, hospitals, hotels, malls, residential estates and any public or private organization procuring waste contractors.", "تناسب المصانع والمناطق الصناعية والبلديات والمستشفيات والفنادق والمراكز والمجمّعات السكنية وكافة الجهات التي تطرح مناقصات خدمات النفايات.", "Услуга предназначена для заводов, промзон, муниципалитетов, больниц, отелей, ТЦ, ЖК и любых заказчиков, закупающих услуги обращения с отходами.")),
    (T("Ön değerlendirme süreci nasıl işler?", "How does the preliminary assessment work?", "كيف تجري عملية التقييم الأوّلي؟", "Как проходит предварительная оценка?"),
     T("Ön değerlendirme formu; tesis türünüzü, mevcut atık akışınızı ve öncelikli ihtiyacınızı (şartname, danışmanlık, kurulum veya ERP) yapılandırmak içindir. Ekibimiz ilettiğiniz kapsama göre teknik yol haritasını hazırlar.", "The assessment captures your facility profile, active waste streams and priority needs—allowing our engineering team to outline a tailored technical roadmap.", "يجمع نموذج التقييم نوع منشأتكم وتدفّقات النفايات واحتياجكم الأساسي ليتمكن فريقنا من إعداد خارطة طريق فنية مناسبة.", "Форма оценки фиксирует тип объекта, потоки отходов и ключевые задачи, чтобы наши инженеры подготовили профильную дорожную карту.")),
    (T("Sitedeki yükümlülük ön kontrol aracı resmî tespit yerine geçer mi?", "Is the online obligation pre-check an official legal determination?", "هل يغني فحص الالتزامات في الموقع عن التحديد الرسمي؟", "Является ли онлайн-проверка обязанностей юридическим заключением?"),
     T("Hayır. Ön kontrol aracı tesis profilinize göre öne çıkan mevzuat başlıklarını hızlıca görmeniz için tasarlanmış bilgilendirici bir ön taramadır; kesin kapsam saha incelemesi ve güncel mevzuat teyidiyle belirlenir.", "No. The pre-check is an informational screening tool highlighting likely regulatory headings; definitive obligations are confirmed through site review and current annexes.", "لا، فهي أداة فحص أولية استرشادية لعرض أبرز الالتزامات المحتملة؛ ويُحسم النطاق النهائي بالمعاينة الميدانية ومراجعة النصوص النافذة.", "Нет, это справочный скрининг вероятных требований. Окончательный объём обязанностей определяется по итогам осмотра площадки и актуальных актов.")),
    (T("Almita ERP resmî beyanı Bakanlık sistemine otomatik gönderir mi?", "Does Almita ERP automatically submit declarations to the Ministry?", "هل يرسل Almita ERP الإقرار الرسمي تلقائيًا للوزارة؟", "Отправляет ли Almita ERP декларации напрямую в систему министерства?"),
     T("Almita ERP geçici depolama sürelerini, lisans kontrollerini ve UATF/MoTAT mutabakatını yaparak onaya hazır yıllık beyan taslağını üretir. Resmî onay ve bildirim mevzuat gereği tesisin kendi EÇBS hesabından yapılır.", "Almita ERP reconciles storage timers, licences and UATF/MoTAT logs to generate an audit-ready declaration draft; official submission is executed from the facility’s own Ministry portal account.", "يُعدّ Almita ERP مسودة الإقرار الجاهزة عبر متابعة المدد والتراخيص ومطابقة UATF/MoTAT؛ بينما يتم الاعتماد الرسمي من حساب المنشأة لدى الوزارة.", "Almita ERP формирует проверенный черновик декларации на основе учёта сроков, лицензий и MoTAT, а официальная подача выполняется из кабинета самого предприятия.")),
    (T("Hangi coğrafyada hizmet veriyorsunuz?", "Which regions do you serve?", "ما النطاق الجغرافي لخدماتكم؟", "В каких регионах вы работаете?"),
     T("Merkezimiz İstanbul’dadır; Türkiye genelindeki kurumsal atık üreticilerine, OSB’lere, belediyelere ve çok şubeli yapılara mühendislik, şartname ve ERP çözümleri sunuyoruz.", "Headquartered in Istanbul, we support corporate waste generators, industrial zones, municipalities and multi-site organizations across Türkiye.", "مقرّنا إسطنبول، ونقدّم خدمات الهندسة والمواصفات وحلول ERP للمنشآت الصناعية والبلديات والمؤسسات متعددة الفروع في عموم تركيا.", "Наш офис находится в Стамбуле; мы сопровождаем промышленные предприятия, промзоны, муниципалитеты и распределённые сети по всей Турции.")),
    (T("Birden fazla tesis veya şubeyi tek sistemde yönetebilir miyiz?", "Can we govern multiple facilities or branches in one system?", "هل يمكن إدارة عدة منشآت أو فروع ضمن نظام واحد؟", "Можно ли управлять несколькими объектами в единой системе?"),
     T("Evet. Almita ERP ve kurumsal danışmanlık yapımız çoklu tesis mimarisine uygundur; farklı lokasyonlardaki geçici depolama süreleri, lisans eşleşmeleri ve beyan hazırlıkları tek merkezden izlenebilir.", "Yes. Both our advisory framework and Almita ERP support multi-site governance—centralizing storage countdowns, licence checks and declaration tracking across all branches.", "نعم، تدعم بنيتنا الاستشارية ونظام Almita ERP الإدارة متعددة المواقع لمتابعة مدد التخزين والتراخيص والإقرارات من مركز واحد.", "Да. И консалтинговая методология, и Almita ERP поддерживают мультиплощадочную архитектуру с централизованным контролем всех филиалов.")),
]


def faq():
    h1 = T("Sık Sorulan Sorular", "Frequently Asked Questions", "الأسئلة الشائعة", "Частые вопросы")

    def body(lang, current, page):
        blocks = []
        for q, a in FAQ:
            blocks.append(f"<details><summary>{esc(q[lang])}</summary><p>{esc(a[lang])}</p></details>")
        return f"""{hero(page, lang, current, T("Bilgi Merkezi · SSS", "Knowledge Hub · FAQ", "مركز المعرفة · أسئلة شائعة", "База знаний · Вопросы")[lang], T("Kurumsal atık yönetimi, şartname hazırlığı, lisanslı koordinasyon ve Almita ERP süreçlerine dair temel sorular.", "Key answers on corporate waste governance, tender specification engineering, licensed coordination and Almita ERP.", "إجابات أساسية حول الحوكمة المؤسسية للنفايات والمواصفات الفنية والتنسيق المرخّص ونظام Almita ERP.", "Ключевые ответы о корпоративном управлении отходами, спецификациях, координации лицензиатов и Almita ERP.")[lang])}
    <div class="wrap faq" style="padding:2.5rem 0 3.5rem">{''.join(blocks)}</div>
    {finish(lang, current)}"""

    return dict(key="faq", kind="page", h1=h1, crumb=h1, faqs=[{"q": q, "a": a} for q, a in FAQ],
                title=T("Sık Sorulan Sorular | Almita Atık Yönetimi", "FAQ | Almita Waste Management", "الأسئلة الشائعة | ألمیتا", "Частые вопросы | Almita"),
                description=T(
                    "Sıfır Atık belgelendirme, lisanslı taşıma koordinasyonu, teknik şartname kapsamı ve Almita ERP hakkında sık sorulan sorular.",
                    "Frequently asked questions on Zero-Waste certification, licensed coordination, specifications and Almita ERP.",
                    "الأسئلة الشائعة حول شهادة صفر نفايات وتنسيق النقل المرخّص والمواصفات ونظام Almita ERP.",
                    "Частые вопросы о сертификации «Ноль отходов», лицензированном вывозе, спецификациях и Almita ERP.",
                ), body=body)


def tool_check():
    h1 = T("Yükümlülük Ön Kontrol Aracı", "Regulatory Obligation Pre-Check", "أداة الفحص الأوّلي للالتزامات", "Предварительная проверка обязанностей")
    lede = T(
        "Tesis profilinize göre öne çıkan mevzuat yükümlülüklerini hızlıca listeleyen etkileşimli ön değerlendirme aracı.",
        "An interactive screening tool summarizing likely regulatory obligations based on your facility profile.",
        "أداة فحص تفاعلية تستعرض أبرز الالتزامات التنظيمية المحتملة بناءً على ملف منشأتكم.",
        "Интерактивный скрининг-инструмент для оценки вероятных нормативных требований по профилю объекта.",
    )

    def pack(lang, current):
        return {
            "disclaimer": T(
                "Bu araç ön bilgilendirme niteliğindedir ve resmî hukuki tespit yerine geçmez. Kesin yükümlülük analizi saha incelemesi ile netleştirilir.",
                "This screening output is informational and does not constitute a formal legal determination. Final scope is confirmed through a site audit.",
                "هذه النتيجة استرشادية ولا تمثّل تحديدًا قانونيًا رسميًا؛ ويُؤكَّد النطاق النهائي عبر المعاينة الميدانية.",
                "Результаты носят справочный характер и не являются юридическим заключением; точный объём определяется при аудите площадки.",
            )[lang],
            "resultsTitle": T("Öne Çıkan Yükümlülük Başlıkları", "Key Regulatory Headings", "أبرز بنود الالتزام", "Ключевые требования")[lang],
            "submit": T("Analizi Göster", "Show Analysis", "عرض التحليل", "Показать анализ")[lang],
            "assessHref": L(lang, current, "assess"),
            "assessLabel": UI["assess"][lang],
            "questions": [
                {"id": "type", "legend": T("Tesis türü", "Facility type", "نوع المنشأة", "Тип площадки")[lang], "options": [
                    {"id": "muni", "label": T("Belediye", "Municipality", "بلدية", "Муниципалитет")[lang]},
                    {"id": "osb", "label": T("OSB veya sanayi tesisi", "Industrial zone or plant", "منطقة صناعية أو مصنع", "Промзона или завод")[lang]},
                    {"id": "hospital", "label": T("Hastane / sağlık kurumu", "Hospital / healthcare", "مستشفى / مؤسسة صحية", "Больница / клиника")[lang]},
                    {"id": "hotel", "label": T("Otel, okul, AVM veya ofis", "Hotel, school, mall or office", "فندق أو مدرسة أو مركز أو مكتب", "Отель, школа, ТЦ или офис")[lang]},
                    {"id": "site", "label": T("Site veya inşaat şantiyesi", "Estate or construction site", "مجمّع سكني أو موقع بناء", "ЖК или стройплощадка")[lang]},
                    {"id": "other", "label": T("Diğer kurumsal tesis", "Other facility", "منشأة أخرى", "Иной объект")[lang]},
                ]},
                {"id": "haz", "legend": T("Tehlikeli atık oluşuyor mu?", "Is hazardous waste generated?", "هل تتولّد نفايات خطرة؟", "Образуются ли опасные отходы?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                    {"id": "unknown", "label": T("Belirsiz / henüz analiz edilmedi", "Not yet determined", "غير محدّد بعد", "Не определено")[lang]},
                ]},
                {"id": "qty", "legend": T("Aylık tehlikeli atık miktarı", "Monthly hazardous waste volume", "الكمية الشهرية للنفايات الخطرة", "Месячный объём опасных отходов")[lang], "options": [
                    {"id": "under", "label": T("1.000 kg’dan az", "Under 1,000 kg", "أقل من 1000 كغ", "Менее 1 000 кг")[lang]},
                    {"id": "over", "label": T("1.000 kg ve üzeri", "1,000 kg or more", "1000 كغ فأكثر", "1 000 кг и более")[lang]},
                    {"id": "na", "label": T("Tehlikeli atık oluşmuyor", "No hazardous waste", "لا توجد نفايات خطرة", "Опасные отходы отсутствуют")[lang]},
                    {"id": "unknown", "label": T("Ölçüm / tartım yapılmadı", "Not yet measured", "لم يُقَس بعد", "Не измерялось")[lang]},
                ]},
                {"id": "medical", "legend": T("Tıbbi atık akışı bulunuyor mu?", "Is medical waste present?", "هل يوجد تدفّق نفايات طبية؟", "Есть ли медицинские отходы?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                ]},
                {"id": "contractor", "legend": T("Toplama veya taşıma için yüklenici ihalesi planlanıyor mu?", "Are you procuring a collection/transport contractor?", "هل تخطّطون لمناقصة جمع أو نقل؟", "Планируется ли тендер на сбор или перевозку?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                ]},
                {"id": "zero", "legend": T("Sıfır Atık yönetim sistemi veya belgesi gündemde mi?", "Is Zero-Waste setup or certification on your agenda?", "هل نظام أو شهادة صفر نفايات ضمن خطتكم؟", "Планируется ли система или сертификат «Ноль отходов»?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                    {"id": "unknown", "label": T("Ek-1 kapsamı henüz netleştirilmedi", "Annex 1 scope not yet verified", "نطاق الملحق 1 غير مؤكّد بعد", "Вхождение в Приложение 1 не проверено")[lang]},
                ]},
            ],
            "results": {
                "base": T("Atık üreticisi konumundaki tüm tesislerde kaynakta ayrıştırma, geçici depolama kaydı ve yıllık atık beyanı (Madde 9 ve 13) temel yükümlülükler arasındadır.", "Separate collection, temporary storage logging and annual declarations (Articles 9 & 13) are core obligations for waste-generating facilities.", "الفرز من المصدر وسجلات التخزين المؤقت والإقرار السنوي (المادتان 9 و13) من الالتزامات الأساسية لكل منشأة منتجة.", "Раздельный сбор, учёт временного хранения и годовая декларация (ст. 9 и 13) — базовые обязанности производителя отходов.")[lang],
                "haz": T("Tehlikeli atıkların geçici depolama süresi en fazla 6 aydır. Etiketleme, MoTAT sevkiyat takibi ve miktardan bağımsız zorunlu mali sorumluluk sigortası gereklidir.", "Hazardous waste may be stored for up to 6 months; proper labelling, MoTAT tracking and compulsory liability insurance are mandatory.", "الحد الأقصى لتخزين الخطِر 6 أشهر، مع إلزامية الترميز وتتبع MoTAT والتأمين المالي بغضّ النظر عن الكمية.", "Срок хранения опасных отходов — до 6 месяцев; обязательны маркировка, учёт в MoTAT и страхование ответственности.")[lang],
                "permit": T("Aylık 1.000 kg ve üzeri tehlikeli atık üretiminde İl Müdürlüğünden geçici depolama izni alınması gerekir; eşik tartım kayıtlarıyla teyit edilmelidir.", "Generating ≥1,000 kg/month of hazardous waste triggers the provincial temporary-storage permit requirement, verified via weighbridge logs.", "عند إنتاج 1000 كغ شهريًا فأكثر من الخطِر يلزم الحصول على إذن التخزين المؤقت من مديرية المحافظة.", "При объёме от 1 000 кг/мес опасных отходов требуется разрешение провинциального управления на временное хранение.")[lang],
                "nonhaz": T("Tıbbi atıklar hariç olmak üzere tehlikesiz atıklar geçici depolama alanında en fazla 1 yıl süreyle bekletilebilir.", "Excluding medical waste, non-hazardous waste may be stored temporarily for up to 1 year.", "باستثناء الطبية، يمكن حفظ النفايات غير الخطرة مؤقتًا لمدة أقصاها سنة واحدة.", "За исключением медотходов, неопасные отходы могут храниться временно до 1 года.")[lang],
                "unknown": T("Atık sınıfı ve aylık tonaj verileri net değilse kesin planlama için yerinde teknik etüt yapılması önerilir.", "When hazard classes or monthly volumes remain unmeasured, an on-site technical survey is recommended.", "عند عدم وضوح التصنيف أو الكميات الشهرية يُنصح بإجراء معاينة فنية ميدانية.", "Если класс опасности или ежемесячный объём не зафиксированы, рекомендуется выездной технический аудит.")[lang],
                "medical": T("Tıbbi atıklar 6 ay / 1 yıl genel depolama sürelerine tabi değildir; doğrudan Tıbbi Atıkların Kontrolü Yönetmeliği uygulanır.", "Medical waste sits outside general 6-month/1-year rules and follows the dedicated Medical Waste Control Regulation.", "تخضع النفايات الطبية لأحكام لائحة التحكم بالنفايات الطبية المستقلة ولا تندرج ضمن المدد العامة.", "Медицинские отходы регулируются профильным регламентом и не подпадают под общие сроки хранения.")[lang],
                "contractor": T("Hizmet alımı öncesinde atık kodları, sıklık, lisans kapsamı ve ölçülebilir KPI’ları içeren teknik şartname hazırlanmalıdır.", "Before tendering, prepare a technical specification covering waste codes, frequencies, licence scopes and measurable KPIs.", "قبل التعاقد يُوصى بإعداد مواصفة فنية تحدّد الرموز والوتيرة ونطاق التراخيص ومؤشرات الأداء القابلة للقياس.", "Перед выбором подрядчика подготовьте ТЗ с указанием кодов, графика, объёма лицензий и измеримых KPI.")[lang],
                "zero": T("Ek-1 kapsamındaki tesisler için Sıfır Atık yönetim sistemi ve temel belge gereksinimi incelenmeli; üst seviye başvurular için 24 aylık süre dikkate alınmalıdır.", "Annex 1 applicability and basic Zero-Waste certification should be verified, noting the 24-month period prior to higher-tier applications.", "ينبغي التحقق من شمول الملحق 1 ومتطلبات الشهادة الأساسية، مع مراعاة مهلة 24 شهرًا قبل المستويات العليا.", "Проверьте вхождение объекта в Приложение 1 и базовые требования «Ноль отходов», учитывая срок 24 месяца для высших уровней.")[lang],
                "public": T("Belediye ve OSB yapılarında tesis içi atık yönetimi ile hizmet alımı teknik şartnamesi ayrı iş paketleri olarak kurgulanabilir.", "For municipalities and industrial zones, internal waste governance and contractor tender specs are often structured as distinct tracks.", "في البلديات والمناطق الصناعية يمكن فصل حوكمة النفايات الداخلية عن كراسة مواصفات شراء الخدمة.", "Для муниципалитетов и промзон внутренний учёт и тендерное ТЗ целесообразно вести как два отдельных контура.")[lang],
            },
        }

    def body(lang, current, page):
        data = json.dumps(pack(lang, current), ensure_ascii=False)
        return f"""{hero(page, lang, current, T("Dijital Araç", "Digital Tool", "أداة رقمية", "Инструмент")[lang], lede[lang])}
    <div class="wrap" style="padding:2.5rem 0 3rem">
      <p class="note">{esc(T("Ön bilgilendirme aracıdır; kesin kapsam saha incelemesiyle teyit edilir.", "Informational screening tool; definitive obligations are confirmed via on-site review.", "أداة فحص استرشادية؛ ويُحسم النطاق النهائي بالمعاينة الميدانية.", "Справочный инструмент; точный объём обязанностей подтверждается при аудите.")[lang])}</p>
      <div id="check-tool"></div>
      <script type="application/json" id="check-data">{data}</script>
    </div>
    {finish(lang, current)}"""

    return dict(key="tool_check", kind="page", h1=h1, crumb=T("Ön kontrol", "Pre-check", "فحص أوّلي", "Проверка"),
                title=T("Yükümlülük Ön Kontrol Aracı | Almita", "Obligation Pre-Check | Almita", "فحص الالتزامات | ألمیتا", "Проверка обязанностей | Almita"),
                description=T(
                    "Tesis türüne ve atık akışına göre öne çıkan mevzuat yükümlülüklerini gösteren ön kontrol aracı.",
                    "Interactive screening tool listing key waste management obligations by facility profile.",
                    "أداة تفاعلية لعرض أبرز التزامات إدارة النفايات حسب نوع المنشأة.",
                    "Интерактивный скрининг обязанностей по обращению с отходами по типу объекта.",
                ), body=body)


def tool_cal():
    h1 = T("Atık Yönetimi Yükümlülük Takvimi", "Waste Compliance & Obligation Calendar", "تقويم التزامات إدارة النفايات", "Календарь обязанностей по отходам")
    lede = T(
        "Atık Yönetimi Yönetmeliği ve Sıfır Atık Yönetmeliği kapsamındaki temel dönemler, depolama limitleri ve belge yenileme takvimi.",
        "Core statutory filing windows, temporary storage limits and certificate renewal timelines under Turkish waste regulations.",
        "المهل النظامية الأساسية، حدود التخزين المؤقت، وجداول تجديد الشهادات وفق اللوائح البيئية النافذة.",
        "Основные отчётные окна, лимиты временного хранения и сроки продления сертификатов по действующим нормам.",
    )

    def body(lang, current, page):
        locale = {"tr": "tr-TR", "en": "en-GB", "ar": "ar", "ru": "ru-RU"}[lang]
        items = [
            {"title": T("Yıllık atık beyanı", "Annual waste declaration", "إقرار النفايات السنوي", "Годовая декларация")[lang],
             "when": T("Her yıl 1 Ocak – 31 Mart. Konu, önceki yıldır.", "Each year, 1 January to 31 March. The subject is the previous year.", "كل عام من 1 كانون الثاني/يناير إلى 31 آذار/مارس. الموضوع السنة السابقة.", "Каждый год с 1 января по 31 марта. Предмет — прошлый год.")[lang],
             "rule": T("Form Bakanlığın çevrimiçi uygulamasında doldurulur, onaylanır, çıktısı beş yıl saklanır.", "The form is completed and approved in the Ministry’s online system, and the copy is kept for five years.", "يُعبأ النموذج ويُعتمد في التطبيق الإلكتروني للوزارة وتُحفظ النسخة خمس سنوات.", "Форму заполняют и утверждают в онлайн-системе министерства, копию хранят пять лет.")[lang],
             "source": T("Kaynak: Atık Yönetimi Yönetmeliği madde 9.", "Source: Waste Management Regulation, Article 9.", "المصدر: لائحة إدارة النفايات المادة 9.", "Источник: положение об отходах, статья 9.")[lang]},
            {"title": T("Tehlikeli atık geçici depolama", "Hazardous temporary storage", "تخزين مؤقت للنفايات الخطرة", "Временное хранение опасных")[lang],
             "when": T("Depolamaya girişten en fazla 6 ay.", "At most 6 months from entry into storage.", "ستة أشهر كحد أقصى من دخول التخزين.", "Не дольше 6 месяцев от поступления на хранение.")[lang],
             "rule": T("Tıbbi atık bu sürenin dışındadır. Etikette kod, miktar ve tarih bulunur.", "Medical waste sits outside this period. The label carries the code, the quantity and the date.", "النفايات الطبية خارج هذه المدة. يحمل الملصق الرمز والكمية والتاريخ.", "Медицинские отходы вне этого срока. На этикетке код, количество и дата.")[lang],
             "source": T("Kaynak: Atık Yönetimi Yönetmeliği madde 13.", "Source: Waste Management Regulation, Article 13.", "المصدر: لائحة إدارة النفايات المادة 13.", "Источник: положение об отходах, статья 13.")[lang]},
            {"title": T("Tehlikesiz atık geçici depolama", "Non-hazardous temporary storage", "تخزين مؤقت لغير الخطِر", "Временное хранение неопасных")[lang],
             "when": T("Depolamaya girişten en fazla 1 yıl.", "At most 1 year from entry into storage.", "سنة كحد أقصى من دخول التخزين.", "Не дольше 1 года от поступления на хранение.")[lang],
             "rule": T("Tıbbi atık hariç. Atıklar birbirleriyle reaksiyona girmeyecek şekilde ayrı durur.", "Medical waste excluded. Wastes stay apart so they do not react.", "باستثناء الطبية. تبقى النفايات منفصلة كي لا تتفاعل.", "Медицинские исключены. Отходы стоят раздельно, чтобы не реагировать.")[lang],
             "source": T("Kaynak: Atık Yönetimi Yönetmeliği madde 13.", "Source: Waste Management Regulation, Article 13.", "المصدر: المادة 13.", "Источник: статья 13.")[lang]},
            {"title": T("Geçici depolama izni eşiği", "Temporary-storage permit threshold", "عتبة إذن التخزين المؤقت", "Порог разрешения на хранение")[lang],
             "when": T("Ayda 1000 kg tehlikeli atık.", "1,000 kg of hazardous waste a month.", "1000 كغ من النفايات الخطرة شهريًا.", "1000 кг опасных отходов в месяц.")[lang],
             "rule": T("Bu eşiğin altında izin muafiyeti, eşikte ve üstünde il müdürlüğünden izin vardır. İzin süresizdir; alan değişirse yenilenir.", "Below the threshold there is an exemption; at and above it the provincial directorate issues a permit. The permit does not expire; it is renewed if the area changes.", "دون العتبة إعفاء، وعندها وفوقها إذن من مديرية المحافظة. الإذن بلا مدة ويُجدَّد إذا تغيّرت المنطقة.", "Ниже порога — освобождение; на пороге и выше разрешение даёт провинциальное управление. Срока нет; обновляют, если зона меняется.")[lang],
             "source": T("Kaynak: Atık Yönetimi Yönetmeliği madde 13.", "Source: Article 13.", "المصدر: المادة 13.", "Источник: статья 13.")[lang]},
            {"title": T("Sıfır Atık Belgesi geçerliliği", "Zero-waste certificate validity", "صلاحية شهادة صفر نفايات", "Срок сертификата «ноль отходов»")[lang],
             "when": T("Beş yıl. Yenileme, bitişten en az üç ay önce.", "Five years. Renewal at least three months before the end.", "خمس سنوات. التجديد قبل ثلاثة أشهر على الأقل من الانتهاء.", "Пять лет. Продление не позднее чем за три месяца до конца.")[lang],
             "rule": T("Yükümlü yerler için yenileme başvurusu yönetmelikte böyle yazılır.", "For obliged sites the renewal application is written that way in the regulation.", "للجهات الملزَمة يُكتب طلب التجديد هكذا في اللائحة.", "Для обязанных площадок заявка на продление так и написана в положении.")[lang],
             "source": T("Kaynak: Sıfır Atık Yönetmeliği madde 17/3, 12 Temmuz 2019.", "Source: Zero Waste Regulation, Article 17(3), 12 July 2019.", "المصدر: لائحة صفر نفايات المادة 17/3، 12 تموز/يوليو 2019.", "Источник: положение о нулевых отходах, статья 17(3), 12 июля 2019.")[lang]},
            {"title": T("Üst seviye sıfır atık başvurusu", "Higher-level zero-waste application", "طلب المستوى الأعلى لصفر نفايات", "Заявка на высший уровень")[lang],
             "when": T("Temel belgeden 24 ay sonra.", "24 months after the basic certificate.", "بعد 24 شهرًا من الشهادة الأساسية.", "Через 24 месяца после базового сертификата.")[lang],
             "rule": T("Gümüş, altın veya platin için. Bakanlık sitesindeki bazı yanıtlar 12 ay der; resmî gazete değişikliği 24 aydır.", "For silver, gold or platinum. Some answers on the Ministry site say 12 months; the Official Gazette amendment says 24.", "للفضي أو الذهبي أو البلاتيني. بعض أجوبة موقع الوزارة تقول 12 شهرًا؛ تعديل الجريدة الرسمية 24 شهرًا.", "Для серебра, золота или платины. Часть ответов на сайте министерства говорит о 12 месяцах; поправка Официальной газеты — о 24.")[lang],
             "source": T("Kaynak: 9 Ekim 2021 değişiklik, madde 17/2.", "Source: amendment of 9 October 2021, Article 17(2).", "المصدر: تعديل 9 تشرين الأول/أكتوبر 2021، المادة 17/2.", "Источник: поправка от 9 октября 2021, статья 17(2).")[lang]},
        ]
        data = {
            "locale": locale,
            "windowOpen": T("Beyan penceresi açık: {from} – {to}. Konu yıl {year}.", "The declaration window is open: {from} – {to}. Subject year {year}.", "نافذة الإقرار مفتوحة: {from} – {to}. سنة الموضوع {year}.", "Окно декларации открыто: {from} – {to}. Год предмета {year}.")[lang],
            "windowNext": T("Sonraki beyan penceresi: {from} – {to}. Konu yıl {year}.", "The next declaration window: {from} – {to}. Subject year {year}.", "نافذة الإقرار التالية: {from} – {to}. سنة الموضوع {year}.", "Следующее окно декларации: {from} – {to}. Год предмета {year}.")[lang],
            "items": items,
        }
        return f"""{hero(page, lang, current, T("Dijital Araç", "Digital Tool", "أداة رقمية", "Инструмент")[lang], lede[lang])}
    <div class="wrap" style="padding:2.5rem 0 3rem"><div id="cal-tool"></div>
    <script type="application/json" id="cal-data">{json.dumps(data, ensure_ascii=False)}</script></div>
    {finish(lang, current)}"""

    return dict(key="tool_cal", kind="page", h1=h1, crumb=T("Takvim", "Calendar", "التقويم", "Календарь"),
                title=T("Atık yükümlülük takvimi | Almita", "Waste obligation calendar | Almita", "تقويم التزامات النفايات | ألمیتا", "Календарь обязанностей по отходам | Almita"),
                description=T(
                    "Yıllık beyan penceresi, geçici depolama süreleri ve sıfır atık belge süreleri. Yalnız doğrulanmış kurallar.",
                    "The annual declaration window, temporary-storage periods and zero-waste certificate periods. Only verified rules.",
                    "نافذة الإقرار السنوي ومدد التخزين المؤقت ومدد شهادة صفر نفايات. قواعد متحقَّق منها فقط.",
                    "Окно годовой декларации, сроки хранения и сроки сертификата. Только сверенные нормы.",
                ), body=body)


def lists():
    h1 = T("Denetim ve Şartname Kontrol Listeleri", "Audit & Specification Checklists", "قوائم التحقق والتدقيق", "Контрольные чек-листы")
    lede = T(
        "Geçici depolama alanı denetimi ve teknik şartname hazırlığı için saha ve satın alma ekiplerinin kullanabileceği etkileşimli kontrol listeleri.",
        "Interactive operational checklists for field and procurement teams covering temporary storage audits and tender specification reviews.",
        "قوائم فحص تفاعلية لفرق الميدان والمشتريات تغطي تدقيق مناطق التخزين المؤقت ومراجعة كراسات المواصفات.",
        "Интерактивные чек-листы для аудита зон временного хранения и проверки полноты тендерных спецификаций.",
    )
    storage = [
        T("Tehlikeli ve tehlikesiz atıklar fiziksel olarak ayrı bölümlerde depolanıyor.", "Hazardous and non-hazardous streams are physically segregated.", "النفايات الخطرة وغير الخطرة مفصولة فيزيائيًا في أقسام مستقلة.", "Опасные и неопасные отходы физически разделены."),
        T("Kimyasal reaksiyona girebilecek atık türleri aynı kap veya bölümde bir arada tutulmuyor.", "Chemically reactive waste types are isolated from one another.", "لا تُجمع النفايات القابلة للتفاعل الكيميائي في حاوية أو قسم واحد.", "Реакционноспособные потоки полностью изолированы друг от друга."),
        T("Her kap üzerinde tehlike sınıfı, atık kodu, miktar ve depolama başlangıç tarihi etiketli.", "Every container carries a label with hazard class, waste code, volume and entry date.", "كل حاوية تحمل ملصق التصنيف والرمز والكمية وتاريخ بدء التخزين.", "На каждой ёмкости указаны класс опасности, код отхода, объём и дата начала хранения."),
        T("Depolama süreleri tehlikeli atıkta 6 ayı, tehlikesizde 1 yılı aşmıyor (tıbbi atık hariç).", "Storage durations remain within 6 months (hazardous) and 1 year (non-hazardous), medical waste excluded.", "مدد التخزين لا تتجاوز 6 أشهر للخطِر وسنة لغير الخطِر باستثناء الطبية.", "Сроки хранения не превышают 6 месяцев (опасные) и 1 года (неопасные), кроме медотходов."),
        T("Aylık tehlikeli atık miktarı izleniyor ve 1.000 kg/ay izin eşiği düzenli kontrol ediliyor.", "Monthly hazardous waste volumes are tracked against the 1,000 kg/month permit threshold.", "تُتابع الكميات الشهرية للنفايات الخطرة وتُراقَب عتبة 1000 كغ للإذن.", "Ежемесячный объём опасных отходов сверяется с порогом разрешения 1 000 кг/мес."),
        T("Tehlikeli atık geçici depolama alanı için zorunlu mali sorumluluk sigortası güncel tutuluyor.", "Compulsory hazardous waste liability insurance is active and up to date.", "تأمين المسؤولية المالية الإجباري لمنطقة التخزين الخطر ساري المفعول.", "Действует полис обязательного страхования ответственности для зоны опасных отходов."),
    ]
    spec_items = [
        T("Hizmet kapsamı, tesis sınırları ve sorumluluk matrisi açıkça tanımlandı.", "Service scope, site boundaries and responsibility matrix are clearly defined.", "نطاق الخدمة وحدود المنشأة ومصفوفة المسؤوليات محدّدة بوضوح.", "Объём услуг, границы площадки и матрица ответственности чётко зафиксированы."),
        T("Atık kodları yürürlükteki resmi atık listesine göre doğrulandı.", "Waste codes are verified against the official waste catalogue in force.", "رموز النفايات معتمدة وفق قائمة النفايات الرسمية النافذة.", "Коды отходов проверены по действующему официальному перечню."),
        T("Toplama sıklığı, ekipman kapasiteleri ve saha araç standartları netleştirildi.", "Collection frequency, container capacities and vehicle standards are specified.", "وتيرة الجمع وسعات الحاويات ومعايير المركبات محدّدة بدقة.", "Зафиксированы периодичность вывоза, объём тары и стандарты техники."),
        T("Yüklenicinin çevre lisansı türü ve ilgili atık kodlarını kapsama şartı eklendi.", "Carrier environmental licence type and waste-code coverage requirements are included.", "اشتراط نوع الترخيص البيئي وتغطيته لرموز النفايات مدرج في النص.", "Включено требование по виду экологической лицензии и охвату кодов отходов."),
        T("Ölçülebilir performans kriterleri (tur tamamlama, ayrıştırma kalitesi, kantar/beyan kaydı) tanımlandı.", "Measurable KPIs—round completion, sorting purity, tonnage and declaration logs—are defined.", "معايير الأداء القابلة للقياس من جولات وجودة فرز وتوثيق كميات محدّدة.", "Определены измеримые KPI: выполнение рейсов, качество сортировки и отчётность."),
        T("Uygunsuzluk ve cezai şart hükümleri kurumun hukuk birimiyle uyumlu hale getirildi.", "Non-conformity and penalty clauses are aligned with corporate legal counsel.", "بنود عدم المطابقة والجزاءات منسّقة مع الإدارة القانونية للمؤسسة.", "Положения о несоответствиях и санкциях согласованы с юридической службой заказчика."),
    ]

    def body(lang, current, page):
        def ul(items):
            return "".join(f'<li><label><input type="checkbox"> {esc(item[lang])}</label></li>' for item in items)
        return f"""{hero(page, lang, current, T("Denetim Araçları", "Audit Tools", "أدوات التدقيق", "Инструменты аудита")[lang], lede[lang])}
    <div class="wrap" style="padding:2.5rem 0 3rem"><article class="prose" style="background:white;border:1px solid var(--line);border-radius:22px;padding:2rem 2.2rem">
      <p class="note">{esc(T("Bu listeleri doğrudan tarayıcı üzerinden işaretleyerek saha kontrollerinizde kullanabilirsiniz. İndirilebilir kurumsal PDF formları hazırlanmaktadır.", "You can tick these lists directly in your browser during site checks; downloadable PDF templates are in preparation.", "يمكنكم استخدام هذه القوائم تفاعليًا عبر المتصفح أثناء المعاينات؛ ويُجرى تجهيز نسخ PDF للتحميل.", "Отмечайте пункты прямо в браузере во время осмотра; версии для скачивания в PDF готовятся к публикации.")[lang])}</p>
      <h2>{esc(T("Geçici Depolama Alanı Denetimi", "Temporary Storage Area Inspection", "تدقيق منطقة التخزين المؤقت", "Проверка зоны временного хранения")[lang])}</h2>
      <ul class="checks">{ul(storage)}</ul>
      <h2>{esc(T("Teknik Şartname Hazırlık Kontrolü", "Technical Specification Readiness Review", "مراجعة جاهزية المواصفة الفنية", "Проверка готовности технического ТЗ")[lang])}</h2>
      <ul class="checks">{ul(spec_items)}</ul>
    </article></div>{finish(lang, current)}"""

    return dict(key="lists", kind="page", h1=h1, crumb=T("Kontrol listeleri", "Checklists", "قوائم التحقق", "Списки"),
                title=T("Denetim ve Şartname Kontrol Listeleri | Almita", "Audit & Specification Checklists | Almita", "قوائم التحقق | ألمیتا", "Контрольные чек-листы | Almita"),
                description=T(
                    "Geçici depolama alanı ve teknik şartname hazırlığı için etkileşimli kurumsal kontrol listeleri.",
                    "Interactive corporate checklists for temporary storage audits and tender specification reviews.",
                    "قوائم تحقق تفاعلية لتدقيق التخزين المؤقت ومراجعة المواصفات الفنية.",
                    "Интерактивные чек-листы для проверки временного хранения и тендерных спецификаций.",
                ), body=body)


def trust():
    h1 = T("Kurumsal Güvence ve Referans Yaklaşımı", "Corporate Governance & Reference Policy", "الحوكمة المؤسسية وسياسة المراجع", "Корпоративные стандарты и кейсы")
    lede = T(
        "Almita Atık Yönetimi; şeffaf mühendislik yaklaşımı, doğrulanabilir kayıt disiplini ve müşteri gizliliğine dayalı referans paylaşımı ilkeleriyle çalışır.",
        "Almita Waste Management operates on engineering transparency, verifiable record discipline and NDA-compliant reference sharing.",
        "تعمل ألمیتا لإدارة النفايات وفق الشفافية الهندسية وانضباط السجلات القابلة للتحقق ومشاركة المراجع بموافقة الجهات.",
        "Almita работает на принципах инженерной прозрачности, проверяемого учёта и конфиденциальности данных заказчиков.",
    )

    def body(lang, current, page):
        pillars = [
            (T("Sektör Vaka Özeti I · Sanayi ve OSB", "Sector Case Summary I · Industry & OIZ", "ملخص حالة قطاعية I · الصناعة", "Отраслевой профиль I · Промышленность"),
             T("Çok hatlı üretim tesislerinde tehlikeli/tehlikesiz atık ayrıştırması, geçici depolama izin süreci ve Almita ERP entegrasyonu; gizlilik onayı kapsamındaki özetler görüşmelerde paylaşılır.", "Hazardous/non-hazardous segregation, storage permit readiness and ERP onboarding for industrial plants—detailed summaries shared under NDA.", "فرز النفايات الخطرة وغير الخطرة وإذن التخزين المؤقت وربط ERP للمصانع؛ تُشارك التفاصيل عند الطلب.", "Сортировка потоков, подготовка к разрешениям и внедрение ERP на заводах — детали предоставляются по запросу.")),
            (T("Sektör Vaka Özeti II · Kamu ve Belediye İhaleleri", "Sector Case Summary II · Municipal Tenders", "ملخص حالة قطاعية II · البلديات", "Отраслевой профиль II · Муниципалитеты"),
             T("Ölçülebilir KPI’lara dayalı toplama-taşıma ihale teknik şartnamesi ve yüklenici performans denetim mimarisi; kurumsal onaylı dosya örnekleri değerlendirme sürecinde sunulur.", "KPI-driven collection/transport tender specifications and contractor audit frameworks—sample structures presented during project scoping.", "كراسات مواصفات بمؤشرات أداء قابلة للقياس وهياكل تدقيق للمقاولين تُعرض أثناء تقييم المشاريع.", "Тендерные спецификации с измеримыми KPI и методики контроля подрядчиков — образцы представляются на встрече.")),
            (T("Sektör Vaka Özeti III · Turizm, Sağlık ve Ticari Yapılar", "Sector Case Summary III · Hospitality & Healthcare", "ملخص حالة قطاعية III · الفنادق والصحة", "Отраслевой профиль III · Отели и клиники"),
             T("Sıfır Atık belgelendirme hazırlığı, arka alan ayrıştırma istasyonları ve tıbbi/özel atık prosedürleri; sektöre özel uygulama örnekleri talep üzerine iletilir.", "Zero-Waste certification dossiers, back-of-house sorting layouts and specialized medical/commercial workflows.", "تجهيز ملفات شهادة صفر نفايات ومحطات الفرز الخلفية وبروتوكولات النفايات الطبية والتجارية.", "Подготовка к сертификации «Ноль отходов», оснащение зон и регламенты для медотходов и коммерческих объектов.")),
        ]
        cards = "".join(
            f'<article class="case"><p class="card-index">0{i}</p><h2>{esc(title[lang])}</h2><p>{esc(desc[lang])}</p></article>'
            for i, (title, desc) in enumerate(pillars, start=1)
        )
        return f"""{hero(page, lang, current, T("Kurumsal Güvence", "Corporate Governance", "الحوكمة المؤسسية", "Корпоративные стандарты")[lang], lede[lang])}
    <div class="wrap" style="padding:2.5rem 0 3rem">
      <div class="detail-grid">{cards}</div>
      <p class="note" style="margin-top:1.2rem">{esc(T("Kurumsal gizlilik ilkemiz gereği müşteri ünvanları, tesis verileri ve resmî belge örnekleri yalnızca ilgili kurumların yazılı onayı ve talep doğrultusunda birebir görüşmelerde paylaşılmaktadır.", "In line with our corporate confidentiality policy, client names, measured metrics and verified credentials are shared strictly upon institutional approval during direct consultations.", "التزامًا بسياسة السرية المؤسسية، تُشارك أسماء العملاء والوثائق المعتمدة حصرًا في الاجتماعات المباشرة بعد موافقة الجهات المعنية.", "В соответствии с политикой конфиденциальности названия компаний и подтверждённые кейсы представляются на очных консультациях при согласии сторон.")[lang])}</p>
    </div>{finish(lang, current)}"""

    return dict(key="trust", kind="page", h1=h1, crumb=T("Güven ve vakalar", "Trust", "الثقة والحالات", "Доверие и кейсы"),
                title=T("Kurumsal Güvence ve Referans Yaklaşımı | Almita", "Corporate Governance | Almita", "الحوكمة المؤسسية | ألمیتا", "Корпоративные стандарты | Almita"),
                description=T(
                    "Almita Atık Yönetimi’nin kurumsal şeffaflık, teknik doğruluk ve gizlilik esaslı referans paylaşım yaklaşımı.",
                    "Almita Waste Management’s principles on transparency, engineering accuracy and NDA-compliant reference sharing.",
                    "مبادئ ألمیتا في الشفافية الهندسية ودقة السجلات وسياسة مشاركة المراجع.",
                    "Принципы инженерной прозрачности, точности учёта и конфиденциальности Almita.",
                ), body=body)


def about():
    h1 = T("Almita Atık Yönetimi Hakkında", "About Almita Waste Management", "عن ألمیتا لإدارة النفايات", "О компании Almita")
    lede = T(
        "Almita Danışmanlık bünyesinde İstanbul merkezli olarak faaliyet gösteren kurumsal atık yönetimi, teknik şartname ve çevre teknolojileri markasıdır.",
        "The corporate waste management, tender engineering and environmental software brand of Almita Danışmanlık, headquartered in Istanbul.",
        "العلامة المتخصصة في إدارة النفايات المؤسسية وهندسة المواصفات والبرمجيات البيئية ضمن ألمیتا دانیشمانلك في إسطنبول.",
        "Подразделение корпоративного управления отходами, тендерного инжиниринга и цифровых решений компании Almita Danışmanlık в Стамбуле.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("İstanbul · Almita Danışmanlık", "Istanbul · Almita Danışmanlık", "إسطنبول · ألمیتا دانیشمانلك", "Стамбул · Almita Danışmanlık")[lang], lede[lang])}
    <div class="wrap" style="padding:2.5rem 0 3rem"><article class="prose" style="background:white;border:1px solid var(--line);border-radius:22px;padding:2rem 2.2rem">
      <p>{esc(T("Mürsel Alkan liderliğinde kurulan Almita Atık Yönetimi; atık yönetimi süreçlerini birbirinden kopuk danışmanlık veya tedarik adımları olmaktan çıkarıp teknik şartname, mevzuat danışmanlığı, saha kurulumu ve Almita ERP (crmalmita.com) dijital takip altyapısını tek çatı altında birleştirir.", "Founded under the leadership of Mürsel Alkan, Almita Waste Management bridges technical tender specification writing, regulatory consultancy, field deployment and Almita ERP (crmalmita.com) digital tracking into one coherent engineering discipline.", "تحت قيادة مرسل ألكان، توحّد ألمیتا لإدارة النفايات صياغة المواصفات الفنية والاستشارات التنظيمية والتجهيز الميداني ونظام التتبع الرقمي Almita ERP (crmalmita.com) تحت مظلة واحدة.", "Созданное под руководством Мурсела Алкана направление Almita объединяет разработку тендерных спецификаций, экологический консалтинг, полевое внедрение и цифровую платформу Almita ERP (crmalmita.com).")[lang])}</p>
      <p>{esc(T("Sanayi tesisleri, OSB’ler, belediyeler, hastaneler, oteller, eğitim yerleşkeleri, site yönetimleri ve inşaat şantiyeleri için hem satın alma hem operasyon tarafında sürdürülebilir, denetime hazır ve ölçülebilir sistemler kuruyoruz.", "We design auditable, measurable waste governance systems for industrial zones, plants, municipalities, hospitals, hotels, universities, residential estates and construction sites—supporting both procurement and daily field operations.", "نصمّم أنظمة إدارة نفايات قابلة للتدقيق والقياس للمناطق الصناعية والمصانع والبلديات والمستشفيات والفنادق والجامعات والمجمّعات ومواقع البناء.", "Мы выстраиваем прозрачные и измеряемые системы обращения с отходами для промышленных предприятий, промзон, муниципалитетов, больниц, отелей, вузов, ЖК и строек.")[lang])}</p>
      <p><a class="btn" href="{L(lang, current, "assess")}">{esc(UI["assess"][lang])}</a></p>
    </article></div>{finish(lang, current)}"""

    return dict(key="about", kind="page", h1=h1, crumb=T("Hakkımızda", "About", "من نحن", "О нас"),
                title=T("Hakkımızda | Almita Atık Yönetimi", "About | Almita Waste Management", "من نحن | ألمیتا", "О компании | Almita"),
                description=T(
                    "Almita Danışmanlık bünyesinde kurulan Almita Atık Yönetimi; şartname, danışmanlık, saha kurulumu ve ERP çözümleri sunar.",
                    "Almita Waste Management, part of Almita Danışmanlık in Istanbul, delivers waste specifications, consultancy, field deployment and ERP.",
                    "ألمیتا لإدارة النفايات التابعة لألمیتا دانیشمانلك في إسطنبول تقدّم المواصفات والاستشارات والتنفيذ وحلول ERP.",
                    "Almita — подразделение Almita Danışmanlık в Стамбуле: спецификации, консалтинг, внедрение и ERP-учёт отходов.",
                ), body=body)


def form_fields(lang, kind):
    # kind assess or contact
    if kind == "assess":
        return f"""<p class="note">{esc(T("Formu gönderdiğinizde e-posta uygulamanız info@ensomatech.com alıcısına hazır ileti açar. Dilerseniz doğrudan +90 533 305 86 72 veya WhatsApp hattımızdan da ulaşabilirsiniz.", "Submitting opens a pre-filled message to info@ensomatech.com in your mail app, or reach us directly via +90 533 305 86 72 and WhatsApp.", "عند إرسال النموذج يُفتح بريد مُعدّ مسبقًا إلى info@ensomatech.com، كما يمكنكم التواصل مباشرة عبر الرقم ‎+90 533 305 86 72 أو واتساب.", "После отправки откроется письмо на info@ensomatech.com; также можно связаться по телефону +90 533 305 86 72 или в WhatsApp.")[lang])}</p>
        <form data-contact-form data-steps action="#" method="post">
          <input type="hidden" name="_subject" value="Almita — on degerlendirme">
          <p class="hp"><label>Website</label><input name="_gotcha" tabindex="-1" autocomplete="off"></p>
          <div class="progress" aria-hidden="true"><span data-progress></span></div>
          <p class="step-label" data-step-label></p>
          <fieldset data-step="1">
            <legend>{esc(T("1. Kurum Bilgileri", "1. Organization", "1. بيانات الجهة", "1. Организация")[lang])}</legend>
            <div class="form-grid">
              <div class="full"><label for="kurum">{esc(T("Şirket veya Kurum Adı", "Company or Organization", "اسم الشركة أو الجهة", "Название организации")[lang])}</label><input id="kurum" name="kurum" autocomplete="organization" required></div>
              <div class="full"><label for="sektor">{esc(T("Sektör", "Sector", "القطاع", "Отрасль")[lang])}</label>
                <select id="sektor" name="sektor" required>
                  <option value="">{esc(T("Seçiniz", "Select", "اختر", "Выберите")[lang])}</option>
                  <option>{esc(T("Sanayi / OSB", "Industry / OIZ", "صناعة", "Промышленность")[lang])}</option>
                  <option>{esc(T("Belediye / Kamu", "Municipality / Public", "بلدية / قطاع عام", "Муниципалитет")[lang])}</option>
                  <option>{esc(T("Otel veya Hastane", "Hotel or Hospital", "فندق أو مستشفى", "Отель или больница")[lang])}</option>
                  <option>{esc(T("Site, AVM veya İş Merkezi", "Estate, Mall or Office", "مجمّع أو مركز أو مكتب", "ЖК, ТЦ или офис")[lang])}</option>
                  <option>{esc(T("Şantiye veya Eğitim Kurumu", "Construction or Campus", "موقع بناء أو مؤسسة تعليمية", "Стройка или вуз")[lang])}</option>
                </select>
              </div>
            </div>
          </fieldset>
          <fieldset data-step="2" hidden>
            <legend>{esc(T("2. Tesis ve Hizmet Kapsamı", "2. Facility & Scope", "2. المنشأة والنطاق", "2. Масштаб и задачи")[lang])}</legend>
            <div class="form-grid">
              <div><label for="tesis-sayi">{esc(T("Tesis / Lokasyon Sayısı", "Number of Sites", "عدد المواقع", "Число площадок")[lang])}</label><input id="tesis-sayi" name="tesis_sayisi" inputmode="numeric" required></div>
              <div><label for="sayi">{esc(T("Çalışan veya Konut Sayısı", "Headcount or Units", "عدد العاملين أو الوحدات", "Численность или объекты")[lang])}</label><input id="sayi" name="sayi" inputmode="numeric"></div>
              <fieldset class="full"><legend>{esc(T("Talep Edilen Hizmet", "Required Services", "الخدمات المطلوبة", "Необходимые услуги")[lang])}</legend>
                <div class="choice">
                  <label><input type="checkbox" name="ihtiyac" value="sartname"> {esc(T("Teknik Şartname", "Specifications", "المواصفات", "Спецификации")[lang])}</label>
                  <label><input type="checkbox" name="ihtiyac" value="danismanlik"> {esc(T("Danışmanlık", "Consultancy", "الاستشارات", "Консалтинг")[lang])}</label>
                  <label><input type="checkbox" name="ihtiyac" value="uygulama"> {esc(T("Saha Kurulumu", "Field Deployment", "التنفيذ الميداني", "Внедрение")[lang])}</label>
                  <label><input type="checkbox" name="ihtiyac" value="yazilim"> {esc(T("Almita ERP", "Almita ERP", "Almita ERP", "Almita ERP")[lang])}</label>
                </div>
              </fieldset>
              <div class="full"><label for="belge">{esc(T("Mevcut Belgeler ve Kısa Not", "Existing Documents & Notes", "الوثائق الحالية والملاحظات", "Имеющиеся документы и заметки")[lang])}</label><textarea id="belge" name="belge"></textarea></div>
            </div>
          </fieldset>
          <fieldset data-step="3" hidden>
            <legend>{esc(T("3. Takvim ve İletişim", "3. Timeline & Contact", "3. الجدول والاتصال", "3. Сроки и контакты")[lang])}</legend>
            <div class="form-grid">
              <div class="full"><label for="zaman">{esc(T("Hedeflenen Başlangıç", "Target Timeline", "الإطار الزمني", "Планируемый срок")[lang])}</label>
                <select id="zaman" name="zaman" required>
                  <option value="">{esc(T("Seçiniz", "Select", "اختر", "Выберите")[lang])}</option>
                  <option>{esc(T("Bu çeyrek", "This quarter", "هذا الربع", "Этот квартал")[lang])}</option>
                  <option>{esc(T("Bu yıl içinde", "Within this year", "خلال هذا العام", "В этом году")[lang])}</option>
                  <option>{esc(T("İhale takvimi belirlendi", "Tender date is set", "موعد المناقصة محدّد", "Дата тендера назначена")[lang])}</option>
                  <option>{esc(T("Ön fizibilite aşamasında", "Exploratory phase", "مرحلة الاستكشاف", "Предварительное изучение")[lang])}</option>
                </select>
              </div>
              <div><label for="ad">{esc(T("Ad Soyad", "Full Name", "الاسم الكامل", "Имя и фамилия")[lang])}</label><input id="ad" name="ad" autocomplete="name" required></div>
              <div><label for="eposta">{esc(T("Kurumsal E-posta", "Work Email", "البريد المؤسسي", "Рабочая почта")[lang])}</label><input id="eposta" name="eposta" type="email" autocomplete="email" required></div>
            </div>
          </fieldset>
          <div class="step-nav">
            <button class="btn btn-line" type="button" data-back>{esc(T("Geri", "Back", "رجوع", "Назад")[lang])}</button>
            <button class="btn" type="button" data-next>{esc(T("İleri", "Next", "التالي", "Далее")[lang])}</button>
            <button class="btn" type="submit" data-send hidden>{esc(UI["send"][lang])}</button>
          </div>
          <p class="fine">{esc(T("Ön değerlendirme ücretsizdir; iletilen bilgiler proje kapsam analizi amacıyla incelenir.", "Preliminary assessments are complimentary and reviewed strictly for project scoping.", "التقييم الأوّلي مجاني وتُراجع البيانات لغرض تحليل نطاق المشروع فقط.", "Предварительная оценка бесплатна; сведения используются только для анализа объёма проекта.")[lang])}</p>
          <p class="form-status" data-form-status role="status" data-todo="{esc(UI["form_todo"][lang])}"></p>
        </form>
                <noscript><p class="note">{esc(UI["noscript"][lang])}</p></noscript>"""
    return f"""<p class="note">{esc(T("Formu gönderdiğinizde mesajınız doğrudan info@ensomatech.com adresine iletilmek üzere hazırlanır.", "Submitting prepares your inquiry for delivery to info@ensomatech.com.", "عند الإرسال تُجهَّز رسالتكم لإرسالها مباشرة إلى info@ensomatech.com.", "После отправки сообщение будет подготовлено для передачи на info@ensomatech.com.")[lang])}</p>
        <form data-contact-form action="#" method="post">
          <input type="hidden" name="_subject" value="Almita — iletisim">
          <p class="hp"><label>Website</label><input name="_gotcha" tabindex="-1" autocomplete="off"></p>
          <div class="form-grid">
            <div><label for="ad2">{esc(T("Ad Soyad", "Full Name", "الاسم الكامل", "Имя и фамилия")[lang])}</label><input id="ad2" name="ad" autocomplete="name" required></div>
            <div><label for="eposta2">{esc(T("Kurumsal E-posta", "Work Email", "البريد المؤسسي", "Рабочая почта")[lang])}</label><input id="eposta2" name="eposta" type="email" autocomplete="email" required></div>
            <div class="full"><label for="mesaj">{esc(T("Mesajınız", "Message", "الرسالة", "Сообщение")[lang])}</label><textarea id="mesaj" name="mesaj" required></textarea></div>
          </div>
          <button class="btn" type="submit">{esc(UI["send"][lang])}</button>
          <p class="form-status" data-form-status role="status" data-todo="{esc(UI["form_todo"][lang])}"></p>
        </form>
        <noscript><p class="note">{esc(UI["noscript"][lang])}</p></noscript>"""


def contact():
    h1 = T("Kurumsal İletişim", "Corporate Contact", "الاتصال المؤسسي", "Корпоративные контакты")
    lede = T(
        "Almita Atık Yönetimi uzman ekibine teknik şartname, mevzuat danışmanlığı ve saha kurulumu talepleriniz için ulaşın.",
        "Connect with the Almita Waste Management team for technical specifications, regulatory consultancy and field deployment.",
        "تواصلوا مع فريق ألمیتا لإدارة النفايات بخصوص المواصفات الفنية والاستشارات التنظيمية والتجهيز الميداني.",
        "Свяжитесь с командой Almita по вопросам тендерных спецификаций, консалтинга и полевого внедрения.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("İstanbul · Türkiye", "Istanbul · Türkiye", "إسطنبول · تركيا", "Стамбул · Турция")[lang], lede[lang])}
    <div class="wrap contact-grid" style="padding-top:2.5rem"><div class="panel">{form_fields(lang, "contact")}</div>
      <aside class="placeholder-card"><h2>{esc(UI["contact"][lang])}</h2><dl>
        <div><dt>{esc(UI["email"][lang])}</dt><dd><a href="mailto:info@ensomatech.com">info@ensomatech.com</a></dd></div>
        <div><dt>{esc(UI["phone"][lang])}</dt><dd><a href="tel:+905333058672">+90 533 305 86 72</a></dd></div>
        <div><dt>WhatsApp</dt><dd><a href="https://wa.me/905333058672" target="_blank" rel="noopener noreferrer">+90 533 305 86 72</a></dd></div>
        <div><dt>{esc(UI["address"][lang])}</dt><dd>{esc(UI["address_value"][lang])}</dd></div>
      </dl>
      <p><a class="btn" style="width:100%" href="{L(lang, current, "assess")}">{esc(UI["assess"][lang])}</a></p></aside>
    </div>"""

    return dict(key="contact", kind="page", h1=h1, crumb=T("İletişim", "Contact", "اتصال", "Контакты"),
                title=T("Kurumsal İletişim | Almita Atık Yönetimi", "Contact | Almita Waste Management", "الاتصال | ألمیتا", "Контакты | Almita"),
                description=T(
                    "Almita Atık Yönetimi kurumsal iletişim ve proje görüşme kanalları. İstanbul.",
                    "Almita Waste Management corporate contact and project inquiry channels. Istanbul.",
                    "قنوات الاتصال المؤسسي وطلبات المشاريع لدى ألمیتا لإدارة النفايات. إسطنبول.",
                    "Корпоративные контакты и запросы проектов Almita. Стамбул.",
                ), body=body)


def assess():
    h1 = T("Ücretsiz Proje Ön Değerlendirmesi", "Complimentary Preliminary Assessment", "تقييم أوّلي مجاني للمشروع", "Предварительная оценка проекта")
    lede = T(
        "Tesis türünüzü, lokasyon sayınızı ve mevcut atık yönetimi ihtiyacınızı paylaşın; teknik kapsam yol haritanızı hazırlayalım.",
        "Share your facility profile, site count and operational priorities so our engineers can prepare a structured scope roadmap.",
        "شاركونا نوع المنشأة وعدد المواقع واحتياجاتكم ليعدّ فريقنا الهندسي خارطة نطاق واضحة.",
        "Укажите профиль объекта, число площадок и приоритетные задачи — наши инженеры подготовят дорожную карту работ.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, T("Proje Ön Değerlendirme", "Project Assessment", "تقييم المشروع", "Оценка проекта")[lang], lede[lang])}
    <div class="wrap contact-grid" style="padding-top:2.5rem"><div class="panel">{form_fields(lang, "assess")}</div>
      <aside class="placeholder-card"><h2>{esc(T("Hızlı İletişim", "Direct Channels", "قنوات سريعة", "Быстрая связь")[lang])}</h2><dl>
        <div><dt>WhatsApp</dt><dd><a href="https://wa.me/905333058672" target="_blank" rel="noopener noreferrer">+90 533 305 86 72</a></dd></div>
        <div><dt>{esc(UI["phone"][lang])}</dt><dd><a href="tel:+905333058672">+90 533 305 86 72</a></dd></div>
        <div><dt>{esc(UI["email"][lang])}</dt><dd><a href="mailto:info@ensomatech.com">info@ensomatech.com</a></dd></div>
      </dl>
      <p class="fine">{esc(T("Ön görüşmede tesis türünüzü ve öncelikli ihtiyacınızı (şartname, danışmanlık, kurulum veya ERP) belirtmeniz yeterlidir.", "Specifying your facility type and priority scope (specs, consultancy, deployment or ERP) is sufficient for an initial review.", "يكفي ذكر نوع المنشأة والاحتياج الأساسي (مواصفة، استشارة، تنفيذ، ERP) لبدء المراجعة الأوّلية.", "Для первичного разбора достаточно указать тип площадки и задачу: ТЗ, консалтинг, внедрение или ERP.")[lang])}</p></aside>
    </div>"""

    return dict(key="assess", kind="page", h1=h1, crumb=T("Ön değerlendirme", "Assessment", "تقييم أوّلي", "Оценка"),
                title=T("Ücretsiz Ön Değerlendirme | Almita", "Preliminary Assessment | Almita", "تقييم أوّلي | ألمیتا", "Предварительная оценка | Almita"),
                description=T(
                    "Tesis türü, çalışan veya konut sayısı, mevcut belgeler ve atık yönetimi ihtiyaçları için ön değerlendirme formu.",
                    "Preliminary project scoping form covering site type, scale, existing documentation and waste management needs.",
                    "نموذج تقييم أوّلي لنوع المنشأة والحجم والوثائق المتوفرة واحتياجات إدارة النفايات.",
                    "Анкета предварительной оценки: тип объекта, масштаб, документы и задачи по обращению с отходами.",
                ), body=body)


def pages_b():
    return [guide_index(), *articles(), faq(), tool_check(), tool_cal(), lists(), trust(), about(), contact(), assess()]
