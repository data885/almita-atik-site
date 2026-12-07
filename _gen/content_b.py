"""Guides, tools, FAQ, checklists, trust, about, contact, assessment."""

import json

from engine import T, UI, esc
from shared import L, aside, finish, hero

ART_DATE = "2026-12-07"


def guide_index():
    h1 = T("Rehber", "Guides", "الدليل", "Справочник")
    lede = T(
        "Dört başlangıç yazısı. Hepsi yürürlükteki metne dayanır; puan cetveli veya kod listesinin tamamı burada yoktur.",
        "Four starter articles. Each follows the text in force. Score tables and the full code list are not here.",
        "أربعة مقالات للبدء. كلها تتبع النص النافذ. جداول النقاط وقائمة الرموز كاملة ليست هنا.",
        "Четыре стартовые статьи. Каждая следует действующему тексту. Таблиц баллов и полного списка кодов здесь нет.",
    )
    cards = [
        ("guide_spec", T("İhale teknik şartnamesi", "A tender specification", "مواصفة مناقصة", "Тендерная спецификация"),
         T("Atık hizmeti alımında teknik metin nasıl kurulur.", "How the technical text of a waste-service contract is built.", "كيف يُبنى النص الفني لعقد خدمة نفايات.", "Как собирают технический текст договора на отходы.")),
        ("guide_zero", T("Sıfır Atık belge seviyeleri", "Zero-waste certificate levels", "مستويات شهادة صفر نفايات", "Уровни сертификата «ноль отходов»"),
         T("Temel, gümüş, altın, platin ve yirmi dört ay.", "Basic, silver, gold, platinum, and twenty-four months.", "أساسي وفضي وذهبي وبلاتيني وأربعة وعشرون شهرًا.", "Базовый, серебро, золото, платина и двадцать четыре месяца.")),
        ("guide_store", T("Geçici depolama", "Temporary storage", "التخزين المؤقت", "Временное хранение"),
         T("Altı ay, bir yıl, etiket ve bin kilogram eşiği.", "Six months, one year, the label and the thousand-kilogram threshold.", "ستة أشهر وسنة والملصق وعتبة الألف كيلوغرام.", "Шесть месяцев, год, этикетка и порог тысячи килограммов.")),
        ("guide_decl", T("Atık beyanı", "The waste declaration", "إقرار النفايات", "Декларация об отходах"),
         T("Ocakta açılan, mart sonunda kapanan yıllık form.", "The annual form that opens in January and closes at the end of March.", "النموذج السنوي الذي يُفتح في كانون الثاني/يناير ويُغلق نهاية آذار/مارس.", "Годовая форма: открывается в январе и закрывается в конце марта.")),
    ]

    def body(lang, current, page):
        html = []
        for key, title, text in cards:
            html.append(f'<a class="guide-card" href="{L(lang, current, key)}"><p class="card-index">{esc(ART_DATE)}</p><h2>{esc(title[lang])}</h2><p>{esc(text[lang])}</p></a>')
        return f"""{hero(page, lang, current, T("Bilgi", "Knowledge", "معرفة", "Знание")[lang], lede[lang])}
    <div class="wrap" style="padding-bottom:3.5rem"><div class="guides">{''.join(html)}</div></div>
    {finish(lang, current)}"""

    return dict(key="guide", kind="page", h1=h1, crumb=h1,
                title=T("Rehber | Almita Atık Yönetimi", "Guides | Almita Waste Management", "الدليل | ألمیتا", "Справочник | Almita"),
                description=T(
                    "Teknik şartname, sıfır atık seviyeleri, geçici depolama ve atık beyanı üzerine dört yazı.",
                    "Four articles on specifications, zero-waste levels, temporary storage and the waste declaration.",
                    "أربعة مقالات عن المواصفات ومستويات صفر نفايات والتخزين المؤقت وإقرار النفايات.",
                    "Четыре статьи: спецификация, уровни «ноль отходов», временное хранение и декларация.",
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
        T("Atık hizmeti ihalesinde teknik şartname", "Writing a waste-service specification", "كتابة مواصفة خدمة النفايات", "Как пишут спецификацию услуги по отходам"),
        T("Atık hizmeti ihalesinde teknik şartname nasıl yazılır | Almita", "How to write a waste-service specification | Almita", "كيف تُكتب مواصفة خدمة النفايات | ألمیتا", "Как написать спецификацию услуги по отходам | Almita"),
        T("Kapsam, kod, sıklık, lisans, rapor ve ölçülebilir performans. Örnek sıra, gerçek ihale dosyası değildir.", "Scope, codes, frequency, licence, reports and measurable performance. The order is an example, not a real tender file.", "النطاق والرمز والوتيرة والترخيص والتقرير والأداء القابل للقياس. الترتيب مثال وليس ملف مناقصة.", "Объём, коды, частота, лицензия, отчёт и измеримое исполнение. Порядок — пример, не реальное досье."),
        T("Teknik şartname", "The specification", "المواصفة الفنية", "Техническая спецификация"),
        [
            T("Teknik şartname, yüklenicinin ne yapacağını söyler. İdari şartname ve sözleşme hukuku ayrıdır. Atık işinde eksik kalan genellikle atığın adı, kodu, sıklığı ve kaydıdır.", "The technical specification says what the contractor will do. The administrative specification and contract law are separate. In waste work, what is usually missing is the name of the waste, its code, the frequency and the record.", "تقول المواصفة الفنية ماذا سيفعل المقاول. المواصفة الإدارية وقانون العقد منفصلان. في عمل النفايات ينقص غالبًا اسم النفاية ورمزها ووتيرتها وسجلها.", "Техническая спецификация говорит, что сделает подрядчик. Административная часть и договорное право отдельно. В отходах обычно не хватает имени отхода, кода, частоты и записи."),
            T("Önce atığı yerinde görün. Sonra yürürlükteki atık listesinden kodu seçin. Kodu şartnameye yazmadan teklifler aynı işi fiyatlamaz.", "See the waste on site first. Then choose the code from the waste list in force. Until the code is in the specification, bids do not price the same job.", "انظر النفاية في الموقع أولًا. ثم اختر الرمز من قائمة النفايات النافذة. قبل كتابة الرمز في المواصفة لا تسعّر العروض العمل نفسه.", "Сначала увидьте отход на площадке. Потом выберите код из действующего перечня. Пока кода нет в спецификации, заявки оценивают не одну и ту же работу."),
            T("Sıklık, ekipman, personel ve lisans aynı maddede buluşsun. “Uygun araç” yeterince belirli değildir. Lisansın türü, atık kodunu kapsayıp kapsamadığı yazılsın.", "Frequency, equipment, crew and licence belong in the same clause. “A suitable vehicle” is not specific enough. Write the kind of licence and whether it covers the waste code.", "لتلتقِ الوتيرة والمعدات والطاقم والترخيص في البند نفسه. «مركبة مناسبة» ليست محددة بما يكفي. اكتب نوع الترخيص وهل يغطي رمز النفاية.", "Частота, техника, персонал и лицензия должны встретиться в одном пункте. «Подходящий автомобиль» недостаточно конкретен. Напишите вид лицензии и покрывает ли она код."),
            T("Performans ölçülebilir olsun: tur tamamlandı mı, karışım var mı, teslim miktarı kayda geçti mi, beyan dönemi kapandı mı. Bu alanlar Almita ERP atık modülünde de durur. Şartname ile kayıt aynı cümleyi kurar. Modül, idareye ceza uygulamaz; ölçüyü gösterir.", "Make performance measurable: was the round completed, was there contamination, was the handed-over quantity recorded, did the declaration period close. Those fields also exist in the Almita ERP waste module. The specification and the record then build the same sentence. The module does not impose a penalty; it shows the measure.", "اجعل الأداء قابلًا للقياس: هل اكتملت الجولة، هل هناك خلط، هل سُجّلت كمية التسليم، هل أُغلقت فترة الإقرار. هذه الحقول موجودة أيضًا في وحدة نفايات ERP. عندها تبني المواصفة والسجل الجملة نفسها. الوحدة لا تفرض جزاءً؛ تُظهر المقياس.", "Сделайте исполнение измеримым: завершён ли рейс, было ли смешение, записано ли сданное количество, закрыт ли период декларации. Эти поля есть и в модуле отходов ERP. Спецификация и запись тогда строят одну фразу. Модуль не налагает санкцию; он показывает меру."),
            T("Cezai şart, idarenin hukuk metniyle birlikte yazılır. Biz oran uydurmayız. Ekler: atık listesi, yerleşim krokisi, rapor örneği.", "Penalty clauses are written together with the authority’s legal text. We do not invent rates. Annexes: the waste list, a layout sketch, a sample report.", "يُكتب الشرط الجزائي مع النص القانوني للجهة. لا نخترع نسبًا. الملاحق: قائمة النفايات ومخطّط الترتيب ونموذج تقرير.", "Санкции пишут вместе с юридическим текстом заказчика. Ставки мы не выдумываем. Приложения: перечень отходов, схема, образец отчёта."),
        ],
        [T("Atık Yönetimi Yönetmeliği, atık listesi ve beyan hükmü.", "Waste Management Regulation, the waste list and the declaration rule.", "لائحة إدارة النفايات وقائمة النفايات وحكم الإقرار.", "Положение об отходах, перечень и норма о декларации."),
         T("Almita ERP atık modülü spesifikasyonu, çekirdek kayıt alanları.", "Almita ERP waste-module specification, the core record fields.", "مواصفة وحدة نفايات ERP، حقول السجل النووية.", "Спецификация модуля отходов ERP, поля ядра учёта.")],
    )
    zero = _article(
        "guide_zero",
        T("Sıfır Atık belge seviyeleri", "Zero-waste certificate levels", "مستويات شهادة صفر نفايات", "Уровни сертификата «ноль отходов»"),
        T("Sıfır Atık belge seviyeleri | Almita", "Zero-waste certificate levels | Almita", "مستويات شهادة صفر نفايات | ألمیتا", "Уровни сертификата «ноль отходов» | Almita"),
        T("Dört seviye, beş yıl geçerlilik, üst seviyeye yirmi dört ay. Puan cetvelini burada yazmıyoruz.", "Four levels, five years of validity, twenty-four months before a higher level. We do not print the score table here.", "أربعة مستويات وصلاحية خمس سنوات وأربعة وعشرون شهرًا قبل المستوى الأعلى. لا نطبع جدول النقاط هنا.", "Четыре уровня, пять лет действия, двадцать четыре месяца до высшего уровня. Таблицу баллов здесь не печатаем."),
        T("Belge seviyeleri", "Certificate levels", "مستويات الشهادة", "Уровни сертификата"),
        [
            T("Sıfır Atık Yönetmeliği belgeyi dört seviyede tanımlar: temel, gümüş, altın ve platin. Temel seviyenin kriterleri yönetmeliğin ekinde, üst seviyelerin puanlaması Bakanlıkça belirlenen usule bırakılmıştır. Puan rakamı uydurmayız.", "The Zero Waste Regulation defines the certificate in four levels: basic, silver, gold and platinum. The basic criteria are in an annex; scoring for the higher levels is left to a procedure set by the Ministry. We do not invent point values.", "تعرّف لائحة صفر نفايات الشهادة في أربعة مستويات: أساسي وفضي وذهبي وبلاتيني. معايير الأساسي في ملحق، وتنقيط المستويات الأعلى متروك لإجراء تحدّده الوزارة. لا نخترع قيم النقاط.", "Положение о нулевых отходах задаёт сертификат в четырёх уровнях: базовый, серебро, золото, платина. Критерии базового — в приложении; баллы высших уровней отданы порядку, который устанавливает министерство. Цифры баллов не выдумываем."),
            T("9 Ekim 2021 tarihli değişiklik, gümüş, altın veya platin başvurusunu temel belgenin alınmasından yirmi dört ay sonraya bağlar. Aynı değişiklik; il belediyelerini, nüfusu elli binin üzerindeki ilçe belediyelerini, OSB’leri, AVM’leri, havalimanlarını, limanları, 250 oda ve üstü konaklamayı, zincir marketleri ve üniversiteleri üst seviye belge yükümlüsü sayar. Bakanlık sitesindeki bazı soru-cevap metinleri hâlâ on iki aydan söz eder; resmî gazetedeki değişiklik metni yirmi dört aydır.", "The amendment of 9 October 2021 ties an application for silver, gold or platinum to twenty-four months after the basic certificate. The same amendment counts provincial municipalities, district municipalities above fifty thousand people, organized industrial zones, malls, airports, ports, lodging of 250 rooms or more, chain markets and universities as obliged to hold a higher-level certificate. Some answers on the Ministry site still say twelve months; the text in the Official Gazette says twenty-four.", "يربط تعديل 9 تشرين الأول/أكتوبر 2021 طلب الفضي أو الذهبي أو البلاتيني بمرور أربعة وعشرين شهرًا بعد الشهادة الأساسية. يعدّ التعديل نفسه بلديات المحافظات وبلديات الأقضية فوق خمسين ألفًا والمناطق الصناعية المنظمة ومراكز التسوق والمطارات والموانئ ومرافق المبيت من 250 غرفة والأسواق المتسلسلة والجامعات ملتزمة بالشهادة الأعلى. بعض الأجوبة على موقع الوزارة ما زالت تقول اثني عشر شهرًا؛ نص الجريدة الرسمية يقول أربعة وعشرين.", "Поправка от 9 октября 2021 года связывает заявку на серебро, золото или платину с двадцатью четырьмя месяцами после базового сертификата. Та же поправка относит к обязанным иметь высший уровень муниципалитеты иль, районные свыше пятидесяти тысяч, ОСБ, ТЦ, аэропорты, порты, средства размещения от 250 номеров, сетевые магазины и университеты. Часть ответов на сайте министерства всё ещё говорит о двенадцати месяцах; текст Официальной газеты — о двадцати четырёх."),
            T("Belgenin geçerliliği beş yıldır. Yükümlü yer, süre dolmadan üç ay önce yenileme başvurusu yapar. Belgeyi il müdürlüğü düzenler. Biz dosyayı ve sahayı hazırlarız.", "The certificate is valid for five years. An obliged site applies for renewal three months before it ends. The provincial directorate issues it. We prepare the file and the site.", "صلاحية الشهادة خمس سنوات. تتقدّم الجهة الملزَمة بالتجديد قبل ثلاثة أشهر من الانتهاء. تصدرها مديرية المحافظة. نحن نجهّز الملف والموقع.", "Сертификат действует пять лет. Обязанная площадка подаёт на продление за три месяца до конца. Выдаёт провинциальное управление. Мы готовим досье и площадку."),
            T("Ek-1’deki uygulama takvimi yere ve tarihe göre değişir. Takvimi buraya kopyalamıyoruz; güncel ekten okunur. Faaliyete yeni geçen Ek-1 yeri için yönetmelik, başlangıçtan itibaren bir yıl içinde sisteme geçişi de yazar. Bunu somut adrese uygulamadan önce ek metnine bakın.", "The Annex 1 timetable changes by place and date. We do not copy it here; it is read from the current annex. For a newly operating Annex 1 site, the regulation also writes a transition within one year of the start. Look at the annex before applying that to a real address.", "يتغيّر جدول الملحق 1 حسب المكان والتاريخ. لا ننسخه هنا؛ يُقرأ من الملحق النافذ. للموقع الجديد ضمن الملحق 1 تكتب اللائحة أيضًا الانتقال خلال سنة من البداية. انظر الملحق قبل تطبيق ذلك على عنوان بعينه.", "График приложения 1 меняется по месту и дате. Здесь его не копируем: читают действующее приложение. Для новой площадки из приложения 1 положение также пишет переход в течение года от старта. Прежде чем приложить это к адресу, откройте приложение."),
        ],
        [T("Sıfır Atık Yönetmeliği, 12 Temmuz 2019 tarihli Resmî Gazete, madde 15 ve madde 17.", "Zero Waste Regulation, Official Gazette of 12 July 2019, Articles 15 and 17.", "لائحة صفر نفايات، الجريدة الرسمية في 12 تموز/يوليو 2019، المادتان 15 و17.", "Положение о нулевых отходах, Официальная газета от 12 июля 2019, статьи 15 и 17."),
         T("9 Ekim 2021 tarihli değişiklik, Resmî Gazete, madde 16 ve madde 17.", "Amendment of 9 October 2021, Official Gazette, Articles 16 and 17.", "تعديل 9 تشرين الأول/أكتوبر 2021، الجريدة الرسمية، المادتان 16 و17.", "Поправка от 9 октября 2021, Официальная газета, статьи 16 и 17.")],
    )
    store = _article(
        "guide_store",
        T("Geçici depolama", "Temporary storage", "التخزين المؤقت", "Временное хранение"),
        T("Geçici depolama süreleri ve izin | Almita", "Temporary storage periods and the permit | Almita", "مدد التخزين المؤقت والإذن | ألمیتا", "Сроки временного хранения и разрешение | Almita"),
        T("Tehlikeli atık en fazla altı ay, tehlikesiz en fazla bir yıl. Tıbbi atık bu sürenin dışındadır.", "Hazardous waste for at most six months, non-hazardous for at most one year. Medical waste sits outside these periods.", "النفاية الخطرة ستة أشهر كحد أقصى وغير الخطرة سنة كحد أقصى. النفايات الطبية خارج هذه المدد.", "Опасные отходы не дольше шести месяцев, неопасные не дольше года. Медицинские отходы вне этих сроков."),
        T("Geçici depolama", "Temporary storage", "التخزين المؤقت", "Временное хранение"),
        [
            T("Atık Yönetimi Yönetmeliği’nin 13. maddesi, atığın üretildiği yerde türüne göre geçici depolanmasını ister. Atıklar birbirleriyle reaksiyona girmeyecek şekilde ayrı tutulur.", "Article 13 of the Waste Management Regulation requires waste to be stored temporarily at the place it is produced, by type. Wastes are kept apart so they do not react with each other.", "تلزم المادة 13 من لائحة إدارة النفايات بتخزين النفاية مؤقتًا حيث تُنتج حسب نوعها. تُحفظ النفايات منفصلة كي لا تتفاعل.", "Статья 13 положения об отходах требует временно хранить отход там, где он образован, по видам. Отходы держат раздельно, чтобы они не реагировали."),
            T("Tıbbi atıklar hariç, tehlikeli atık geçici depolama alanında en fazla altı ay, tehlikesiz atık en fazla bir yıl kalır. Tıbbi atık için Tıbbi Atıkların Kontrolü Yönetmeliği uygulanır; altı ay ve bir yıl o atığa taşınmaz.", "Apart from medical waste, hazardous waste stays in the temporary-storage area for at most six months and non-hazardous waste for at most one year. Medical waste follows the Medical Waste Control Regulation; the six-month and one-year periods are not carried over to it.", "باستثناء النفايات الطبية، تبقى النفاية الخطرة في منطقة التخزين المؤقت ستة أشهر كحد أقصى وغير الخطرة سنة كحد أقصى. تتبع النفايات الطبية لائحة التحكم الخاصة بها؛ لا تُنقل إليها مدتا الأشهر الستة والسنة.", "Кроме медицинских отходов, опасные остаются во временном хранении не дольше шести месяцев, неопасные — не дольше года. Медицинские отходы идут по своему положению; шесть месяцев и год на них не переносят."),
            T("Etikette tehlikeli veya tehlikesiz ibaresi, atık kodu, miktar ve depolama tarihi bulunur. Tarih, sürenin başlangıcıdır. Almita ERP çekirdeği bu tarihi geri sayıma bağlar.", "The label carries the words hazardous or non-hazardous, the waste code, the quantity and the storage date. The date starts the clock. The Almita ERP core ties that date to a countdown.", "يحمل الملصق عبارة خطِر أو غير خطِر ورمز النفاية والكمية وتاريخ التخزين. التاريخ يبدأ الساعة. تربط نواة ERP هذا التاريخ بالعدّ التنازلي.", "На этикетке — опасный или неопасный, код, количество и дата хранения. Дата запускает срок. Ядро ERP связывает эту дату с отсчётом."),
            T("Ayda bin kilogramdan az tehlikeli atık üretenin geçici depolama alanı veya konteyneri izin dışındadır. Ayda bin kilogram ve üzerinde üreten, il müdürlüğünden izin alır. İzin süresizdir; alan değişirse yenilenir. Tesis dışında depolama, miktara bakılmaksızın izne tabidir; bunun koşulları maddenin devamındadır. Tehlikeli atık geçici depolama alanı için, miktardan bağımsız, Tehlikeli Maddeler ve Tehlikeli Atık Zorunlu Mali Sorumluluk Sigortası aranır.", "A producer of less than one thousand kilograms of hazardous waste a month is exempt from a permit for the temporary-storage area or container. At one thousand kilograms or more, the provincial directorate issues a permit. The permit does not expire; it is renewed if the area changes. Storage outside the facility needs a permit regardless of quantity; the conditions continue in the article. A hazardous temporary-storage area requires compulsory liability insurance for hazardous substances and hazardous waste, regardless of quantity.", "من ينتج أقل من ألف كيلوغرام شهريًا من النفايات الخطرة يُعفى من إذن منطقة أو حاوية التخزين المؤقت. عند ألف كيلوغرام فأكثر يصدر الإذن عن مديرية المحافظة. الإذن بلا مدة؛ يُجدَّد إذا تغيّرت المنطقة. التخزين خارج المنشأة يحتاج إذنًا بغضّ النظر عن الكمية؛ شروطه في تتمة المادة. تتطلب منطقة التخزين المؤقت للنفايات الخطرة تأمين المسؤولية المالية الإجباري للمواد والنفايات الخطرة بغضّ النظر عن الكمية.", "Производитель менее тысячи килограммов опасных отходов в месяц освобождён от разрешения на зону или контейнер временного хранения. От тысячи килограммов разрешение даёт провинциальное управление. Срока у разрешения нет; его обновляют, если зона меняется. Хранение вне площадки требует разрешения независимо от количества; условия продолжаются в статье. Для зоны временного хранения опасных отходов нужно обязательное страхование ответственности, независимо от количества."),
        ],
        [T("Atık Yönetimi Yönetmeliği, madde 13. Metin: mevzuat.gov.tr.", "Waste Management Regulation, Article 13. Text: mevzuat.gov.tr.", "لائحة إدارة النفايات، المادة 13. النص: mevzuat.gov.tr.", "Положение об отходах, статья 13. Текст: mevzuat.gov.tr.")],
    )
    decl = _article(
        "guide_decl",
        T("Yıllık atık beyanı", "The annual waste declaration", "إقرار النفايات السنوي", "Годовая декларация об отходах"),
        T("Atık beyanı ne zaman verilir | Almita", "When the waste declaration is filed | Almita", "متى يُقدَّم إقرار النفايات | ألمیتا", "Когда подают декларацию об отходах | Almita"),
        T("Önceki yılın formu ocakta açılır, en geç mart sonunda onaylanır, çıktısı beş yıl saklanır.", "The previous year’s form opens in January, is approved no later than the end of March, and the copy is kept for five years.", "يُفتح نموذج السنة السابقة في كانون الثاني/يناير، ويُعتمد في نهاية آذار/مارس كحد أقصى، وتُحفظ النسخة خمس سنوات.", "Форма за прошлый год открывается в январе, утверждается не позднее конца марта, копию хранят пять лет."),
        T("Atık beyanı", "Waste declaration", "إقرار النفايات", "Декларация об отходах"),
        [
            T("Atık Yönetimi Yönetmeliği’nin 9. maddesi, atık üreticisinin atık beyan formunu bir önceki yılın bilgileriyle, her yıl ocak ayından başlayarak en geç mart ayı sonuna kadar Bakanlığın çevrimiçi uygulamasında doldurmasını ve onaylamasını ister. Çıktının bir nüshası beş yıl saklanır. Askeri birlikler için maddede ayrı bir bildirim yolu vardır.", "Article 9 of the Waste Management Regulation requires a waste producer to complete and approve the waste declaration, with the previous year’s information, in the Ministry’s online system starting each January and no later than the end of March. One copy is kept for five years. The article sets a separate notification path for military units.", "تلزم المادة 9 من لائحة إدارة النفايات منتج النفايات بتعبئة نموذج الإقرار بمعلومات السنة السابقة واعتماده في التطبيق الإلكتروني للوزارة بدءًا من كانون الثاني/يناير من كل عام وحتى نهاية آذار/مارس كحد أقصى. تُحفظ نسخة خمس سنوات. للمؤسسات العسكرية مسار إبلاغ مستقل في المادة.", "Статья 9 положения об отходах требует, чтобы производитель заполнил и утвердил декларацию со сведениями за прошлый год в онлайн-системе министерства с января каждого года и не позднее конца марта. Одну копию хранят пять лет. Для воинских частей в статье отдельный путь уведомления."),
            T("“31 Mart” bu cümlenin takvim karşılığıdır: mart ayının son günü. Pencere her yıl 1 Ocak’ta açılır. Sitedeki takvim aracı, bulunduğunuz güne göre açık pencereyi veya sonraki pencereyi hesaplar. Bu bir hatırlatıcıdır, resmî tebligat değildir.", "“31 March” is the calendar reading of that sentence: the last day of March. The window opens on 1 January each year. The calendar tool on this site calculates the open window or the next one from today’s date. It is a reminder, not an official notice.", "«31 آذار/مارس» هو قراءة التقويم لتلك الجملة: آخر يوم من آذار/مارس. تُفتح النافذة في 1 كانون الثاني/يناير من كل عام. تحسب أداة التقويم في هذا الموقع النافذة المفتوحة أو التالية من تاريخ اليوم. هي تذكير وليست تبليغًا رسميًا.", "«31 марта» — календарное чтение этой фразы: последний день марта. Окно открывается 1 января каждого года. Календарь на сайте считает открытое или следующее окно от сегодняшней даты. Это напоминание, не официальное извещение."),
            T("Beyan; gönderilen atığı ve dönemde elde kalanı içerir. Kod, işlem ve alıcı tesis tutarlı olmalıdır. ERP beyan taslağını bu üçlüye göre toplar ve “girildi” işaretini siz koyarsınız. Modül, Bakanlık ekranına sizin yerinize girmez.", "The declaration covers waste sent away and what remained in the period. Code, operation and receiving facility should match. The ERP gathers a draft along those three and you mark it as filed. The module does not enter the Ministry screen in your place.", "يغطي الإقرار النفايات المُرسلة وما بقي في الفترة. يجب أن يتطابق الرمز والعملية والمنشأة المستلمة. يجمع ERP مسودة وفق هذه الثلاثة وأنتم تعلّمونها «أُدخلت». لا تدخل الوحدة شاشة الوزارة بدلًا عنكم.", "Декларация покрывает отправленные отходы и остаток периода. Код, операция и принимающая площадка должны сходиться. ERP собирает черновик по этим трём, а отметку «подано» ставите вы. В экран министерства вместо вас модуль не входит."),
            T("Atık yağ ve bitkisel atık yağ yönetmeliklerinde de mart sonu beyan hükmü vardır. Özel rejim, genel beyanın yanında ayrıca okunur.", "The waste-oil and vegetable waste-oil regulations also contain an end-of-March declaration rule. A special regime is read in addition to the general declaration.", "في لائحتَي زيوت النفايات والزيوت النباتية أيضًا حكم إقرار بنهاية آذار/مارس. يُقرأ النظام الخاص إضافة إلى الإقرار العام.", "В положениях об отработанных маслах и о растительных маслах тоже есть норма о декларации к концу марта. Особый режим читают дополнительно к общей декларации."),
        ],
        [T("Atık Yönetimi Yönetmeliği, madde 9. Metin: mevzuat.gov.tr.", "Waste Management Regulation, Article 9. Text: mevzuat.gov.tr.", "لائحة إدارة النفايات، المادة 9. النص: mevzuat.gov.tr.", "Положение об отходах, статья 9. Текст: mevzuat.gov.tr.")],
    )
    return [spec, zero, store, decl]


FAQ = [
    (T("Sıfır Atık Belgesi’ni siz mi veriyorsunuz?", "Do you issue the Zero Waste Certificate?", "هل تصدرون شهادة صفر نفايات؟", "Вы выдаёте сертификат «ноль отходов»?"),
     T("Hayır. Belgeyi il müdürlüğü düzenler. Biz saha düzenini ve dosyayı hazırlarız.", "No. The provincial directorate issues it. We prepare the site layout and the file.", "لا. تصدرها مديرية المحافظة. نحن نجهّز ترتيب الموقع والملف.", "Нет. Его выдаёт провинциальное управление. Мы готовим схему площадки и досье.")),
    (T("Atığı siz mi taşıyorsunuz?", "Do you transport the waste?", "هل تنقلون النفايات؟", "Вы перевозите отходы?"),
     T("Hayır. Taşıma ve bertaraf lisansı olan firmayladır. Biz koordinasyonu kurarız.", "No. Transport and disposal sit with a licensed firm. We set up the coordination.", "لا. النقل والتخلص عند شركة مرخّصة. نحن نبني التنسيق.", "Нет. Перевозка и удаление — у лицензированной фирмы. Мы выстраиваем координацию.")),
    (T("Şartname kim için?", "Who is the specification for?", "لمن المواصفة؟", "Для кого спецификация?"),
     T("Atık hizmeti satın alan işletme, OSB, belediye, site, hastane ve otel için. Yüklenici seçen taraf da buna girer.", "For a business, an industrial zone, a municipality, an estate, a hospital or a hotel buying a waste service. The side that hires the contractor is included.", "للمنشأة والمنطقة الصناعية والبلدية والمجمّع والمستشفى والفندق الذي يشتري خدمة نفايات. ويدخل في ذلك من يختار المقاول.", "Для предприятия, промзоны, муниципалитета, комплекса, больницы или отеля, которые покупают услугу. Сторона, которая выбирает подрядчика, тоже входит.")),
    (T("Ön değerlendirme ne kadar sürer?", "How fast is the preliminary assessment?", "كم يستغرق التقييم الأوّلي؟", "Как быстро предварительная оценка?"),
     T("Süre vaat etmiyoruz. Form, tesis türü ve ihtiyacı ayırmak içindir.", "We do not promise a time. The form is there to separate the type of site and the need.", "لا نعد بمدة. النموذج لفصل نوع المنشأة والحاجة.", "Срок не обещаем. Форма нужна, чтобы разделить тип площадки и задачу.")),
    (T("Sitedeki ön kontrol hukuki sonuç mu?", "Is the on-site checker a legal result?", "هل الفحص في الموقع نتيجة قانونية؟", "Проверка на сайте — это юридический результат?"),
     T("Hayır. Bilgi amaçlıdır. Sonuç, yükümlülüğünüzün tespiti değildir.", "No. It is informational. The result is not a determination of your duties.", "لا. هو للمعلومة. النتيجة ليست تحديدًا لواجباتكم.", "Нет. Это справка. Результат не устанавливает ваши обязанности.")),
    (T("ERP resmî beyanı kendisi gönderir mi?", "Does the ERP file the official declaration?", "هل يرسل ERP الإقرار الرسمي بنفسه؟", "ERP сам подаёт официальную декларацию?"),
     T("Hayır. Taslak ve “girildi” işareti tutar. Bakanlık ekranına tesis girer.", "No. It keeps a draft and a “filed” mark. The facility enters the Ministry screen.", "لا. يُبقي مسودة وعلامة «أُدخل». تدخل المنشأة شاشة الوزارة.", "Нет. Он хранит черновик и отметку «подано». В экран министерства входит площадка.")),
    (T("Nerede çalışıyorsunuz?", "Where do you work?", "أين تعملون؟", "Где вы работаете?"),
     T("İstanbul merkezliyiz. İş, Türkiye’deki kurumsal atık sahipleriyledir. Şube listesi yayınlamıyoruz.", "We are based in Istanbul. The work is with organisational waste holders in Türkiye. We do not publish a branch list.", "مقرّنا إسطنبول. العمل مع حائزي النفايات من المؤسسات في تركيا. لا ننشر قائمة فروع.", "Мы в Стамбуле. Работа — с организациями, у которых есть отходы, в Турции. Список филиалов не публикуем.")),
    (T("Referans ve sertifika neden yok?", "Why are there no references or certificates?", "لماذا لا توجد مراجع أو شهادات؟", "Почему нет отзывов и сертификатов?"),
     T("Doğrulanmadan yazmıyoruz. Güven sayfası bu yüzden yer tutucudur.", "We do not write them until they are verified. That is why the trust page is a placeholder.", "لا نكتبها قبل التحقق. لذلك صفحة الثقة عنصر نائب.", "Не пишем, пока не проверено. Поэтому страница доверия — заполнитель.")),
]


def faq():
    h1 = T("Sık sorulan sorular", "Frequently asked questions", "أسئلة شائعة", "Частые вопросы")

    def body(lang, current, page):
        blocks = []
        for q, a in FAQ:
            blocks.append(f"<details><summary>{esc(q[lang])}</summary><p>{esc(a[lang])}</p></details>")
        return f"""{hero(page, lang, current, T("Kısa yanıt", "Short answers", "إجابات قصيرة", "Короткие ответы")[lang], T("Sekiz soru. Hepsi bu sitedeki sınırlarla aynıdır.", "Eight questions. Each matches the limits on this site.", "ثمانية أسئلة. كلها تطابق حدود هذا الموقع.", "Восемь вопросов. Каждый совпадает с границами этого сайта.")[lang])}
    <div class="wrap faq" style="padding-bottom:3rem">{''.join(blocks)}</div>
    {finish(lang, current)}"""

    return dict(key="faq", kind="page", h1=h1, crumb=h1, faqs=[{"q": q, "a": a} for q, a in FAQ],
                title=T("Sık sorulan sorular | Almita", "FAQ | Almita Waste Management", "أسئلة شائعة | ألمیتا", "Вопросы | Almita"),
                description=T(
                    "Belgeyi kim verir, taşımayı kim yapar, ön kontrol ne işe yarar, ERP beyanı gönderir mi.",
                    "Who issues the certificate, who transports, what the checker does, and whether the ERP files a declaration.",
                    "من يصدر الشهادة ومن ينقل وماذا يفعل الفحص وهل يرسل ERP الإقرار.",
                    "Кто выдаёт сертификат, кто перевозит, что делает проверка и подаёт ли ERP декларацию.",
                ), body=body)


def tool_check():
    h1 = T("Yükümlülük ön kontrolü", "Obligation pre-check", "فحص الالتزامات الأوّلي", "Предварительная проверка обязанностей")
    lede = T(
        "Birkaç soru, olası başlıkları sıralar. Sonuç tespit değildir. Güncel metin ve sizin atığınız esastır.",
        "A few questions list likely headings. The result is not a determination. The current text and your waste prevail.",
        "بضعة أسئلة ترتّب عناوين محتملة. النتيجة ليست تحديدًا. النص النافذ ونفاياتكم هما الأصل.",
        "Несколько вопросов выводят вероятные темы. Результат — не установление. Действуют текст и ваши отходы.",
    )

    def pack(lang, current):
        return {
            "disclaimer": T(
                "Bu araç bilgilendirme amaçlıdır. Yükümlülüğünüzü tespit etmez. Uygulamadan önce bizimle veya yetkili idareyle teyit edin.",
                "This tool is informational. It does not determine your duties. Confirm with us or the competent authority before you act.",
                "هذه الأداة للمعلومة. لا تحدّد واجباتكم. أكّدوا معنا أو مع الجهة المختصة قبل التصرّف.",
                "Инструмент справочный. Он не устанавливает ваши обязанности. Подтвердите у нас или у компетентного органа до действий.",
            )[lang],
            "resultsTitle": T("Olası başlıklar", "Likely headings", "عناوين محتملة", "Вероятные темы")[lang],
            "submit": T("Başlıkları göster", "Show the headings", "أظهر العناوين", "Показать темы")[lang],
            "assessHref": L(lang, current, "assess"),
            "assessLabel": UI["assess"][lang],
            "questions": [
                {"id": "type", "legend": T("Tesis türü", "Type of site", "نوع المنشأة", "Тип площадки")[lang], "options": [
                    {"id": "muni", "label": T("Belediye", "Municipality", "بلدية", "Муниципалитет")[lang]},
                    {"id": "osb", "label": T("OSB veya sanayi", "Industrial zone or plant", "منطقة صناعية أو مصنع", "Промзона или завод")[lang]},
                    {"id": "hospital", "label": T("Hastane", "Hospital", "مستشفى", "Больница")[lang]},
                    {"id": "hotel", "label": T("Otel, okul, AVM veya ofis", "Hotel, school, mall or office", "فندق أو مدرسة أو مركز أو مكتب", "Отель, школа, ТЦ или офис")[lang]},
                    {"id": "site", "label": T("Site veya şantiye", "Estate or construction site", "مجمّع أو موقع بناء", "Комплекс или стройка")[lang]},
                    {"id": "other", "label": T("Diğer", "Other", "أخرى", "Другое")[lang]},
                ]},
                {"id": "haz", "legend": T("Tehlikeli atık oluşuyor mu?", "Is hazardous waste produced?", "هل تتولّد نفايات خطرة؟", "Образуются опасные отходы?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                    {"id": "unknown", "label": T("Bilmiyorum", "I do not know", "لا أعلم", "Не знаю")[lang]},
                ]},
                {"id": "qty", "legend": T("Tehlikeli atık ayda ne kadar?", "How much hazardous waste a month?", "كم النفايات الخطرة شهريًا؟", "Сколько опасных отходов в месяц?")[lang], "options": [
                    {"id": "under", "label": T("Bin kilogramdan az", "Under one thousand kilograms", "أقل من ألف كيلوغرام", "Меньше тысячи килограммов")[lang]},
                    {"id": "over", "label": T("Bin kilogram veya daha fazla", "One thousand kilograms or more", "ألف كيلوغرام أو أكثر", "Тысяча килограммов или больше")[lang]},
                    {"id": "na", "label": T("Tehlikeli atık yok", "No hazardous waste", "لا نفايات خطرة", "Опасных отходов нет")[lang]},
                    {"id": "unknown", "label": T("Bilmiyorum", "I do not know", "لا أعلم", "Не знаю")[lang]},
                ]},
                {"id": "medical", "legend": T("Tıbbi atık var mı?", "Is there medical waste?", "هل توجد نفايات طبية؟", "Есть медицинские отходы?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                ]},
                {"id": "contractor", "legend": T("Toplama veya taşıma için yüklenici mi seçeceksiniz?", "Will you hire a contractor for collection or transport?", "هل ستختارون مقاولًا للجمع أو النقل؟", "Будете выбирать подрядчика на сбор или перевозку?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                ]},
                {"id": "zero", "legend": T("Sıfır atık sistemi veya belgesi gündemde mi?", "Is a zero-waste system or certificate on the table?", "هل نظام أو شهادة صفر نفايات مطروحان؟", "Стоит ли вопрос о системе или сертификате «ноль отходов»?")[lang], "options": [
                    {"id": "yes", "label": T("Evet", "Yes", "نعم", "Да")[lang]},
                    {"id": "no", "label": T("Hayır", "No", "لا", "Нет")[lang]},
                    {"id": "unknown", "label": T("Ek-1’de olup olmadığımızı bilmiyorum", "I do not know if we are in Annex 1", "لا أعلم إن كنّا في الملحق 1", "Не знаю, входим ли мы в приложение 1")[lang]},
                ]},
            ],
            "results": {
                "base": T("Atık üreticisi iseniz ayrı toplama, geçici depolama, kayıt ve yıllık beyan başlıkları masadadır. Bunu madde 9 ve 13 üzerinden teyit edin.", "If you are a waste producer, separate collection, temporary storage, records and the annual declaration are on the table. Confirm that against Articles 9 and 13.", "إن كنتم منتج نفايات فالجمع المنفصل والتخزين المؤقت والسجل والإقرار السنوي على الطاولة. أكّدوا ذلك بالمادتين 9 و13.", "Если вы производитель отходов, на столе раздельный сбор, временное хранение, записи и годовая декларация. Подтвердите по статьям 9 и 13.")[lang],
                "haz": T("Tehlikeli atıkta süre en fazla altı aydır. Etiket, lisanslı teslim ve sevkiyat takibi (MoTAT) konuşulur. Depolama alanı için zorunlu mali sorumluluk sigortası miktardan bağımsız aranır.", "For hazardous waste the period is at most six months. The label, licensed handover and shipment tracking (MoTAT) are discussed. Compulsory liability insurance for the storage area is required regardless of quantity.", "للنفايات الخطرة المدة ستة أشهر كحد أقصى. يُبحث الملصق والتسليم المرخّص وتتبع الشحنة (MoTAT). يُطلب تأمين المسؤولية لمنطقة التخزين بغضّ النظر عن الكمية.", "Для опасных отходов срок не дольше шести месяцев. Обсуждают этикетку, лицензированную сдачу и учёт перевозки (MoTAT). Обязательное страхование зоны хранения не зависит от количества.")[lang],
                "permit": T("Ayda bin kilogram ve üzeri tehlikeli atıkta geçici depolama izni gündeme gelir. Altında muafiyet vardır. Eşiği tartımla doğrulayın.", "At one thousand kilograms or more of hazardous waste a month, a temporary-storage permit comes into view. Below that there is an exemption. Confirm the threshold by weighing.", "عند ألف كيلوغرام فأكثر شهريًا من الخطِر يظهر إذن التخزين المؤقت. دون ذلك إعفاء. أكّدوا العتبة بالوزن.", "От тысячи килограммов опасных отходов в месяц встаёт разрешение на временное хранение. Ниже — освобождение. Порог подтвердите взвешиванием.")[lang],
                "nonhaz": T("Tehlikesiz atıkta süre, tıbbi atık hariç, en fazla bir yıldır.", "For non-hazardous waste the period is at most one year, medical waste excluded.", "للنفايات غير الخطرة المدة سنة كحد أقصى، باستثناء الطبية.", "Для неопасных отходов срок не дольше года, медицинские исключены.")[lang],
                "unknown": T("Miktar veya tehlike sınıfı net değilse başlıkları varsayım saymayın. Yerinde bakmak gerekir.", "If the quantity or the hazard class is unclear, do not treat the headings as assumptions. The site has to be seen.", "إن لم تكن الكمية أو فئة الخطر واضحة فلا تعدّوا العناوين افتراضًا. يجب رؤية الموقع.", "Если количество или класс опасности неясны, не считайте темы допущением. Площадку нужно увидеть.")[lang],
                "medical": T("Tıbbi atık, altı ay ve bir yıl kuralının dışındadır. Kendi yönetmeliği uygulanır.", "Medical waste sits outside the six-month and one-year rule. Its own regulation applies.", "النفايات الطبية خارج قاعدة الأشهر الستة والسنة. تُطبَّق لائحتها.", "Медицинские отходы вне правила шести месяцев и года. Действует своё положение.")[lang],
                "contractor": T("Yüklenici seçecekseniz teknik şartname; kapsam, kod, sıklık, lisans ve ölçülebilir raporu yazmalıdır.", "If you will hire a contractor, the technical specification should state scope, code, frequency, licence and a measurable report.", "إن ستختارون مقاولًا فيجب أن تكتب المواصفة الفنية النطاق والرمز والوتيرة والترخيص وتقريرًا قابلًا للقياس.", "Если выбираете подрядчика, спецификация должна назвать объём, код, частоту, лицензию и измеримый отчёт.")[lang],
                "zero": T("Sıfır atık sistemi ve temel belge, Ek-1 yerler için konuşulur. Üst seviye, temel belgeden yirmi dört ay sonradır. Listede olup olmadığınızı ekten teyit edin.", "A zero-waste system and the basic certificate are discussed for Annex 1 sites. A higher level is twenty-four months after the basic certificate. Confirm against the annex whether you are on the list.", "يُبحث نظام صفر نفايات والشهادة الأساسية لأماكن الملحق 1. المستوى الأعلى بعد أربعة وعشرين شهرًا من الأساسي. أكّدوا من الملحق إن كنتم في القائمة.", "Систему «ноль отходов» и базовый сертификат обсуждают для площадок приложения 1. Высший уровень — через двадцать четыре месяца после базового. Сверьтесь с приложением, есть ли вы в списке.")[lang],
                "public": T("Belediye ve OSB tarafında hem kendi atığınız hem hizmet alımı şartnamesi ayrı iş olabilir.", "On the municipal and industrial-zone side, your own waste and a service-contract specification can be two separate jobs.", "في جانب البلدية والمنطقة الصناعية قد يكون نفاياتكم ومواصفة عقد الخدمة عملين منفصلين.", "У муниципалитета и промзоны собственные отходы и спецификация договора услуги могут быть двумя разными работами.")[lang],
            },
        }

    def body(lang, current, page):
        data = json.dumps(pack(lang, current), ensure_ascii=False)
        return f"""{hero(page, lang, current, T("Araç", "Tool", "أداة", "Инструмент")[lang], lede[lang])}
    <div class="wrap" style="padding-bottom:3rem">
      <p class="note">{esc(T("Bilgi amaçlıdır. Tespit değildir.", "Informational. Not a determination.", "للمعلومة. ليس تحديدًا.", "Справка. Не установление.")[lang])}</p>
      <div id="check-tool"></div>
      <script type="application/json" id="check-data">{data}</script>
    </div>
    {finish(lang, current)}"""

    return dict(key="tool_check", kind="page", h1=h1, crumb=T("Ön kontrol", "Pre-check", "فحص أوّلي", "Проверка"),
                title=T("Yükümlülük ön kontrolü | Almita", "Obligation pre-check | Almita", "فحص الالتزامات | ألمیتا", "Проверка обязанностей | Almita"),
                description=T(
                    "Tesis türüne göre olası atık yükümlülüklerini sıralayan bilgilendirme aracı. Tespit değildir.",
                    "An informational tool that lists likely waste duties by type of site. It is not a determination.",
                    "أداة معلومات ترتّب واجبات نفايات محتملة حسب نوع المنشأة. ليست تحديدًا.",
                    "Справочный инструмент: вероятные обязанности по типу площадки. Это не установление.",
                ), body=body)


def tool_cal():
    h1 = T("Atık yükümlülük takvimi", "Waste obligation calendar", "تقويم التزامات النفايات", "Календарь обязанностей по отходам")
    lede = T(
        "Yalnız doğruladığımız tekrarlayan kurallar. Sabit günü olmayan süreler, depolamaya girişten sayılır.",
        "Only the recurring rules we have verified. Periods without a fixed day are counted from entry into storage.",
        "فقط القواعد المتكررة التي تحققنا منها. المدد بلا يوم ثابت تُحسب من دخول التخزين.",
        "Только повторяющиеся нормы, которые мы сверили. Сроки без фиксированного дня считают от поступления на хранение.",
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
        return f"""{hero(page, lang, current, T("Araç", "Tool", "أداة", "Инструмент")[lang], lede[lang])}
    <div class="wrap" style="padding-bottom:3rem"><div id="cal-tool"></div>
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
    h1 = T("Kontrol listeleri", "Checklists", "قوائم التحقق", "Контрольные списки")
    lede = T(
        "İki liste yerinde işaretlenebilir. PDF dosyası henüz yok.",
        "Two lists can be ticked here. The PDF files are not here yet.",
        "يمكن تعليم قائمتين هنا. ملفات PDF ليست هنا بعد.",
        "Два списка можно отмечать здесь. Файлов PDF ещё нет.",
    )
    storage = [
        T("Tehlikeli ve tehlikesiz atık ayrı.", "Hazardous and non-hazardous waste are apart.", "الخطِر وغير الخطِر منفصلان.", "Опасные и неопасные разделены."),
        T("Birbirleriyle reaksiyona girecek atıklar bir arada değil.", "Wastes that would react are not together.", "النفايات التي قد تتفاعل ليست معًا.", "Отходы, которые прореагируют, не стоят вместе."),
        T("Etikette tehlikeli/tehlikesiz ibaresi, kod, miktar ve depolama tarihi var.", "The label has hazardous/non-hazardous, the code, the quantity and the storage date.", "الملصق فيه خطِر/غير خطِر والرمز والكمية وتاريخ التخزين.", "На этикетке опасный/неопасный, код, количество и дата хранения."),
        T("Tehlikeli partinin süresi altı ayı, tehlikesizin bir yılı geçmiyor. Tıbbi atık bu satıra dahil değil.", "The hazardous lot is within six months and the non-hazardous within one year. Medical waste is not in this line.", "دفعة الخطِر ضمن ستة أشهر وغير الخطِر ضمن سنة. النفايات الطبية ليست في هذا السطر.", "Опасная партия в пределах шести месяцев, неопасная — года. Медицинские отходы не в этой строке."),
        T("Aylık tehlikeli miktar bilinir; bin kilogram eşiği izin için kontrol edildi.", "The monthly hazardous quantity is known; the thousand-kilogram threshold was checked for the permit.", "الكمية الخطرة الشهرية معروفة؛ فُحصت عتبة الألف كيلوغرام للإذن.", "Месячное количество опасных известно; порог тысячи килограммов проверен для разрешения."),
        T("Tehlikeli alan için zorunlu mali sorumluluk sigortası var.", "Compulsory liability insurance exists for the hazardous area.", "يوجد تأمين المسؤولية الإجباري للمنطقة الخطرة.", "Для опасной зоны есть обязательное страхование ответственности."),
    ]
    spec_items = [
        T("Kapsam ve işin sınırı yazılı.", "Scope and the edge of the job are written.", "النطاق وحدّ العمل مكتوبان.", "Объём и граница работы написаны."),
        T("Atık kodları listeden seçildi, uydurulmadı.", "Waste codes were chosen from the list, not invented.", "رموز النفايات اختيرت من القائمة ولم تُختلق.", "Коды отходов выбраны из перечня, не выдуманы."),
        T("Toplama sıklığı ve ekipman belirli.", "Collection frequency and equipment are specific.", "وتيرة الجمع والمعدات محددة.", "Частота сбора и оборудование конкретны."),
        T("Lisans türü ve kodu kapsayıp kapsamadığı yazılı.", "The licence type, and whether it covers the code, is written.", "نوع الترخيص وهل يغطي الرمز مكتوبان.", "Вид лицензии и покрывает ли она код — написаны."),
        T("Rapor alanı ölçülebilir: tur, karışım, miktar, dönem.", "The report field is measurable: round, contamination, quantity, period.", "حقل التقرير قابل للقياس: جولة وخلط وكمية وفترة.", "Поле отчёта измеримо: рейс, смешение, количество, период."),
        T("Cezai şart idarenin hukuk metnine bırakıldı; oran uydurulmadı.", "Penalties were left to the authority’s legal text; no rate was invented.", "تُرك الشرط الجزائي لنص الجهة القانوني؛ لم تُختلق نسبة.", "Санкции оставлены юридическому тексту заказчика; ставка не выдумана."),
    ]

    def body(lang, current, page):
        def ul(items):
            return "".join(f'<li><label><input type="checkbox"> {esc(item[lang])}</label></li>' for item in items)
        return f"""{hero(page, lang, current, "TODO: PDF", lede[lang])}
    <div class="wrap prose" style="padding-bottom:3rem">
      <p class="todo"><strong>TODO.</strong> {esc(T("PDF dosyaları henüz yüklenmedi. Listeler bu sayfada kullanılabilir. Dosya adları sahibi ekleyecek: gecici-depolama-kontrol.pdf ve sartname-dikkat.pdf.", "The PDF files are not uploaded yet. The lists work on this page. The owner will add the file names: gecici-depolama-kontrol.pdf and sartname-dikkat.pdf.", "ملفات PDF لم تُرفع بعد. القوائم تعمل في هذه الصفحة. سيضيف المالك اسمَي الملف: gecici-depolama-kontrol.pdf و sartname-dikkat.pdf.", "Файлы PDF ещё не загружены. Списки работают на странице. Владелец добавит имена: gecici-depolama-kontrol.pdf и sartname-dikkat.pdf.")[lang])}</p>
      <h2>{esc(T("Geçici depolama alanı", "Temporary-storage area", "منطقة التخزين المؤقت", "Зона временного хранения")[lang])}</h2>
      <ul class="checks">{ul(storage)}</ul>
      <h2>{esc(T("Şartname hazırlarken", "While preparing a specification", "عند إعداد المواصفة", "Когда готовите спецификацию")[lang])}</h2>
      <ul class="checks">{ul(spec_items)}</ul>
    </div>{finish(lang, current)}"""

    return dict(key="lists", kind="page", h1=h1, crumb=h1,
                title=T("Kontrol listeleri | Almita", "Checklists | Almita", "قوائم التحقق | ألمیتا", "Контрольные списки | Almita"),
                description=T(
                    "Geçici depolama ve şartname için işaretlenebilir listeler. PDF yer tutucudur.",
                    "Tickable lists for temporary storage and specifications. The PDFs are placeholders.",
                    "قوائم قابلة للتعليم للتخزين المؤقت والمواصفات. ملفات PDF عناصر نائبة.",
                    "Отмечаемые списки для хранения и спецификации. PDF — заполнители.",
                ), body=body)


def trust():
    h1 = T("Güven", "Trust", "الثقة", "Доверие")
    lede = T(
        "Müşteri adı, sayı, sertifika ve alıntı yok. Doğrulanmadan bu sayfaya yazılmaz.",
        "No client names, figures, certificates or quotations. Nothing is written here until it is verified.",
        "لا أسماء عملاء ولا أرقام ولا شهادات ولا اقتباسات. لا يُكتب هنا شيء قبل التحقق.",
        "Нет имён клиентов, цифр, сертификатов и цитат. Сюда ничего не пишут, пока не проверено.",
    )

    def body(lang, current, page):
        cards = []
        for n in (1, 2, 3):
            cards.append(f"""<article class="case"><p class="card-index">TODO {n}</p>
        <h2>{esc(T("Vaka yeri", "Case slot", "مكان حالة", "Место кейса")[lang])} {n}</h2>
        <p>{esc(T("TODO: sektör. TODO: kapsam. Müşteri adı ancak onaydan sonra. TODO: sonuç, yalnız ölçülmüşse.", "TODO: sector. TODO: scope. A client name only after approval. TODO: outcome, only if it was measured.", "TODO: القطاع. TODO: النطاق. اسم العميل بعد الموافقة فقط. TODO: النتيجة إن قيست فقط.", "TODO: отрасль. TODO: объём. Имя клиента только после согласия. TODO: результат, только если измерен.")[lang])}</p></article>""")
        return f"""{hero(page, lang, current, "TODO", lede[lang])}
    <div class="wrap" style="padding-bottom:3rem">
      <div class="detail-grid">{''.join(cards)}</div>
      <p class="todo" style="margin-top:1rem"><strong>TODO.</strong> {esc(T("Sertifika veya üyelik logosu eklenmeyecek, belge doğrulanana kadar.", "No certificate or membership logo until the document is verified.", "لا شعار شهادة أو عضوية حتى تُتحقق الوثيقة.", "Ни логотипа сертификата, ни членства, пока документ не проверен.")[lang])}</p>
    </div>{finish(lang, current)}"""

    return dict(key="trust", kind="page", h1=h1, crumb=h1,
                title=T("Güven | Almita Atık Yönetimi", "Trust | Almita Waste Management", "الثقة | ألمیتا", "Доверие | Almita"),
                description=T(
                    "Vaka ve sertifika alanları boştur. Doğrulanmamış referans yayınlamıyoruz.",
                    "Case and certificate slots are empty. We do not publish unverified references.",
                    "أماكن الحالات والشهادات فارغة. لا ننشر مراجع غير متحقَّق منها.",
                    "Места кейсов и сертификатов пусты. Непроверенные отзывы не публикуем.",
                ), body=body)


def about():
    h1 = T("Almita Atık Yönetimi", "Almita Atık Yönetimi", "ألمیتا لإدارة النفايات", "Almita Atık Yönetimi")
    lede = T(
        "Almita Danışmanlık’ın atık yönetimi markasıdır. Sahibi Mürsel Alkan’dır. Merkez İstanbul’dur.",
        "The waste-management brand of Almita Danışmanlık (Almita Consulting). Owned by Mürsel Alkan. Based in Istanbul.",
        "علامة إدارة النفايات لشركة ألمیتا دانیشمانلك. المالك مرسل ألكان. المقر إسطنبول.",
        "Марка управления отходами Almita Danışmanlık (Almita Consulting). Владелец — Мурсел Алкан. Стамбул.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, "İstanbul", lede[lang])}
    <div class="wrap prose" style="padding-bottom:3rem">
      <p>{esc(T("Dört iş aynı hattadır: teknik şartname, danışmanlık, saha uygulaması ve Almita ERP ile dijital takip. Yazılım crmalmita.com adresindedir ve bu hizmetlerin yerine geçmez.", "Four kinds of work sit on one line: the technical specification, consultancy, on-site delivery and digital tracking in Almita ERP. The software is at crmalmita.com and does not replace these services.", "أربعة أعمال على خط واحد: المواصفة الفنية والاستشارة والتنفيذ في الموقع والتتبع الرقمي في ERP. البرنامج على crmalmita.com ولا يغني عن هذه الخدمات.", "Четыре работы на одной линии: техническая спецификация, консалтинг, внедрение на площадке и цифровой учёт в ERP. Программа на crmalmita.com и эти услуги не заменяет.")[lang])}</p>
      <p>{esc(T("Belediye, OSB, sanayi, hastane, otel, okul, site ve şantiye ile konuşuruz. Müşteri listesi, sertifika ve istatistik yayınlamıyoruz.", "We talk with municipalities, industrial zones, plants, hospitals, hotels, schools, estates and construction sites. We do not publish a client list, certificates or statistics.", "نتحدث مع البلديات والمناطق الصناعية والمصانع والمستشفيات والفنادق والمدارس والمجمّعات ومواقع البناء. لا ننشر قائمة عملاء أو شهادات أو إحصاءات.", "Говорим с муниципалитетами, промзонами, заводами, больницами, отелями, школами, комплексами и стройками. Список клиентов, сертификаты и статистику не публикуем.")[lang])}</p>
      <p><a class="btn" href="{L(lang, current, "assess")}">{esc(UI["assess"][lang])}</a></p>
    </div>{finish(lang, current)}"""

    return dict(key="about", kind="page", h1=h1, crumb=T("Hakkımızda", "About", "من نحن", "О нас"),
                title=T("Hakkımızda | Almita Atık Yönetimi", "About | Almita Waste Management", "من نحن | ألمیتا", "О нас | Almita"),
                description=T(
                    "Almita Atık Yönetimi, Almita Danışmanlık’ın İstanbul merkezli markasıdır. Sahibi Mürsel Alkan.",
                    "Almita Atık Yönetimi is the Istanbul brand of Almita Consulting, owned by Mürsel Alkan.",
                    "ألمیتا لإدارة النفايات علامة ألمیتا في إسطنبول. المالك مرسل ألكان.",
                    "Almita Atık Yönetimi — стамбульская марка Almita Consulting. Владелец — Мурсел Алкан.",
                ), body=body)


def form_fields(lang, kind):
    # kind assess or contact
    if kind == "assess":
        return f"""<!-- TODO(owner): Confirm the wording of the free preliminary assessment and these fields before publication. Do not add a response-time promise. -->
        <p class="todo" data-contact-todo tabindex="-1"><strong>TODO.</strong> {esc(T("Form bir alıcıya bağlı değil. CONTACT_EMAIL veya FORMSPREE_ID, assets/js/site.js içindedir. Ücretsiz ön değerlendirme ifadesini sahibi onaylayacak. Yanıt süresi yazılmadı.", "The form is not connected to an inbox. CONTACT_EMAIL or FORMSPREE_ID is in assets/js/site.js. The owner will confirm the words “free preliminary assessment”. No response time is stated.", "النموذج غير مربوط بصندوق. CONTACT_EMAIL أو FORMSPREE_ID في assets/js/site.js. سيؤكد المالك عبارة التقييم المجاني. لم تُكتب مدة رد.", "Форма не привязана к ящику. CONTACT_EMAIL или FORMSPREE_ID — в assets/js/site.js. Владелец подтвердит формулировку бесплатной оценки. Срок ответа не указан.")[lang])}</p>
        <form data-contact-form data-steps action="#" method="post">
          <input type="hidden" name="_subject" value="Almita — on degerlendirme">
          <p class="hp"><label>Website</label><input name="_gotcha" tabindex="-1" autocomplete="off"></p>
          <div class="progress" aria-hidden="true"><span data-progress></span></div>
          <p class="step-label" data-step-label></p>
          <fieldset data-step="1">
            <legend>{esc(T("1. Kurum", "1. Organisation", "1. الجهة", "1. Организация")[lang])}</legend>
            <div class="form-grid">
              <div class="full"><label for="kurum">{esc(T("Şirket veya kurum", "Company", "الشركة أو الجهة", "Компания")[lang])}</label><input id="kurum" name="kurum" autocomplete="organization" required></div>
              <div class="full"><label for="sektor">{esc(T("Sektör", "Sector", "القطاع", "Отрасль")[lang])}</label>
                <select id="sektor" name="sektor" required>
                  <option value="">{esc(T("Seçin", "Choose", "اختَر", "Выберите")[lang])}</option>
                  <option>{esc(T("Sanayi / OSB", "Industry / OSB", "صناعة", "Промышленность")[lang])}</option>
                  <option>{esc(T("Belediye", "Municipality", "بلدية", "Муниципалитет")[lang])}</option>
                  <option>{esc(T("Otel veya hastane", "Hotel or hospital", "فندق أو مستشفى", "Отель или больница")[lang])}</option>
                  <option>{esc(T("Site, AVM veya ofis", "Estate, mall or office", "مجمّع أو مركز أو مكتب", "Комплекс, ТЦ или офис")[lang])}</option>
                  <option>{esc(T("Şantiye veya okul", "Construction or school", "موقع أو مدرسة", "Стройка или школа")[lang])}</option>
                </select>
              </div>
            </div>
          </fieldset>
          <fieldset data-step="2" hidden>
            <legend>{esc(T("2. Kapsam", "2. Scope", "2. النطاق", "2. Объём")[lang])}</legend>
            <div class="form-grid">
              <div><label for="tesis-sayi">{esc(T("Tesis sayısı", "Number of sites", "عدد المنشآت", "Число площадок")[lang])}</label><input id="tesis-sayi" name="tesis_sayisi" inputmode="numeric" required></div>
              <div><label for="sayi">{esc(T("Çalışan veya konut", "Headcount or dwellings", "العاملون أو المساكن", "Численность или жилища")[lang])}</label><input id="sayi" name="sayi" inputmode="numeric"></div>
              <fieldset class="full"><legend>{esc(T("İhtiyaç", "Need", "الحاجة", "Задача")[lang])}</legend>
                <div class="choice">
                  <label><input type="checkbox" name="ihtiyac" value="sartname"> {esc(T("Şartname", "Specification", "مواصفة", "Спецификация")[lang])}</label>
                  <label><input type="checkbox" name="ihtiyac" value="danismanlik"> {esc(T("Danışmanlık", "Consultancy", "استشارة", "Консалтинг")[lang])}</label>
                  <label><input type="checkbox" name="ihtiyac" value="uygulama"> {esc(T("Uygulama", "Delivery", "تنفيذ", "Внедрение")[lang])}</label>
                  <label><input type="checkbox" name="ihtiyac" value="yazilim"> {esc(T("Yazılım", "Software", "برنامج", "Программа")[lang])}</label>
                </div>
              </fieldset>
              <div class="full"><label for="belge">{esc(T("Mevcut belgeler", "Documents on hand", "الوثائق الموجودة", "Документы на руках")[lang])}</label><textarea id="belge" name="belge"></textarea></div>
            </div>
          </fieldset>
          <fieldset data-step="3" hidden>
            <legend>{esc(T("3. Zaman ve iletişim", "3. Timing and contact", "3. الوقت والاتصال", "3. Срок и контакт")[lang])}</legend>
            <div class="form-grid">
              <div class="full"><label for="zaman">{esc(T("Ne zaman", "When", "متى", "Когда")[lang])}</label>
                <select id="zaman" name="zaman" required>
                  <option value="">{esc(T("Seçin", "Choose", "اختَر", "Выберите")[lang])}</option>
                  <option>{esc(T("Bu çeyrek", "This quarter", "هذا الربع", "Этот квартал")[lang])}</option>
                  <option>{esc(T("Bu yıl", "This year", "هذا العام", "Этот год")[lang])}</option>
                  <option>{esc(T("İhale tarihi belli", "Tender date is set", "موعد المناقصة محدد", "Дата тендера известна")[lang])}</option>
                  <option>{esc(T("Henüz tarih yok", "No date yet", "لا تاريخ بعد", "Даты ещё нет")[lang])}</option>
                </select>
              </div>
              <div><label for="ad">{esc(T("Ad soyad", "Name", "الاسم", "Имя")[lang])}</label><input id="ad" name="ad" autocomplete="name" required></div>
              <div><label for="eposta">{esc(T("E-posta", "Email", "البريد", "Эл. почта")[lang])}</label><input id="eposta" name="eposta" type="email" autocomplete="email" required></div>
            </div>
          </fieldset>
          <div class="step-nav">
            <button class="btn btn-line" type="button" data-back>{esc(T("Geri", "Back", "رجوع", "Назад")[lang])}</button>
            <button class="btn" type="button" data-next>{esc(T("İleri", "Next", "التالي", "Далее")[lang])}</button>
            <button class="btn" type="submit" data-send hidden>{esc(UI["send"][lang])}</button>
          </div>
          <p class="fine">{esc(T("Ücretsizdir. Bir yanıt süresi yazılmamıştır.", "It is free. No response time is stated.", "مجاني. لم تُكتب مدة رد.", "Бесплатно. Срок ответа не указан.")[lang])}</p>
          <p class="form-status" data-form-status role="status" data-todo="{esc(UI["form_todo"][lang])}"></p>
        </form>
                <noscript><p class="todo">{esc(UI["noscript"][lang])}</p></noscript>"""
    return f"""<p class="todo" data-contact-todo tabindex="-1"><strong>TODO.</strong> {esc(T("İletişim formu alıcıya bağlı değil. E-posta, telefon ve adres yer tutucudur.", "The contact form is not connected. Email, phone and address are placeholders.", "نموذج الاتصال غير مربوط. البريد والهاتف والعنوان عناصر نائبة.", "Форма контакта не привязана. Почта, телефон и адрес — заполнители.")[lang])}</p>
        <form data-contact-form action="#" method="post">
          <input type="hidden" name="_subject" value="Almita — iletisim">
          <p class="hp"><label>Website</label><input name="_gotcha" tabindex="-1" autocomplete="off"></p>
          <div class="form-grid">
            <div><label for="ad2">{esc(T("Ad soyad", "Name", "الاسم", "Имя")[lang])}</label><input id="ad2" name="ad" autocomplete="name" required></div>
            <div><label for="eposta2">{esc(T("E-posta", "Email", "البريد", "Эл. почта")[lang])}</label><input id="eposta2" name="eposta" type="email" autocomplete="email" required></div>
            <div class="full"><label for="mesaj">{esc(T("Mesaj", "Message", "الرسالة", "Сообщение")[lang])}</label><textarea id="mesaj" name="mesaj" required></textarea></div>
          </div>
          <button class="btn" type="submit">{esc(UI["send"][lang])}</button>
          <p class="form-status" data-form-status role="status" data-todo="{esc(UI["form_todo"][lang])}"></p>
        </form>
        <noscript><p class="todo">{esc(UI["noscript"][lang])}</p></noscript>"""


def contact():
    h1 = T("İletişim", "Contact", "اتصال", "Контакты")
    lede = T(
        "İstanbul, Türkiye. Açık adres, telefon ve e-posta bu sayfaya işlenmedi.",
        "Istanbul, Türkiye. A street address, phone number and email are not on this page.",
        "إسطنبول، تركيا. العنوان التفصيلي والهاتف والبريد غير مكتوبة في هذه الصفحة.",
        "Стамбул, Турция. Улица, телефон и почта на эту страницу не внесены.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, "TODO", lede[lang])}
    <div class="wrap contact-grid"><div class="panel">{form_fields(lang, "contact")}</div>
      <aside class="placeholder-card"><h2>TODO</h2><dl>
        <div><dt>{esc(UI["email"][lang])}</dt><dd>TODO</dd></div>
        <div><dt>{esc(UI["phone"][lang])}</dt><dd>TODO</dd></div>
        <div><dt>WhatsApp</dt><dd>TODO</dd></div>
        <div><dt>{esc(UI["address"][lang])}</dt><dd>{esc(UI["address_value"][lang])}</dd></div>
      </dl>
      <p><a href="{L(lang, current, "assess")}">{esc(UI["assess"][lang])}</a></p></aside>
    </div>"""

    return dict(key="contact", kind="page", h1=h1, crumb=h1,
                title=T("İletişim | Almita Atık Yönetimi", "Contact | Almita Waste Management", "اتصال | ألمیتا", "Контакты | Almita"),
                description=T(
                    "Almita Atık Yönetimi ile görüşme. İletişim bilgileri yer tutucudur. İstanbul.",
                    "Talk to Almita Waste Management. Contact details are placeholders. Istanbul.",
                    "تحدثوا مع ألمیتا لإدارة النفايات. بيانات الاتصال عناصر نائبة. إسطنبول.",
                    "Связаться с Almita. Контакты — заполнители. Стамбул.",
                ), body=body)


def assess():
    h1 = T("Ücretsiz ön değerlendirme", "Free preliminary assessment", "تقييم أوّلي مجاني", "Бесплатная предварительная оценка")
    lede = T(
        "Tesis türü, büyüklük, eldeki belgeler ve ihtiyaç. Bir yanıt süresi vaat etmiyoruz.",
        "Type of site, size, documents you have, and the need. We do not promise a response time.",
        "نوع المنشأة والحجم والوثائق المتوفرة والحاجة. لا نعد بمدة للرد.",
        "Тип площадки, размер, какие документы есть, и задача. Срок ответа не обещаем.",
    )

    def body(lang, current, page):
        return f"""{hero(page, lang, current, "TODO", lede[lang])}
    <div class="wrap contact-grid"><div class="panel">{form_fields(lang, "assess")}</div>
      <aside class="placeholder-card"><h2>WhatsApp</h2><p>TODO</p>
      <p class="fine">{esc(UI["wa_todo"][lang])}</p>
      <p class="fine">{esc(T("İlk notta tesis türü ve ihtiyacı yazmanız yeter.", "In a first note, the type of site and the need are enough.", "في الملاحظة الأولى يكفي نوع المنشأة والحاجة.", "В первой записке достаточно типа площадки и задачи.")[lang])}</p></aside>
    </div>"""

    return dict(key="assess", kind="page", h1=h1, crumb=T("Ön değerlendirme", "Assessment", "تقييم أوّلي", "Оценка"),
                title=T("Ücretsiz ön değerlendirme | Almita", "Free preliminary assessment | Almita", "تقييم أوّلي مجاني | ألمیتا", "Бесплатная предварительная оценка | Almita"),
                description=T(
                    "Tesis türü, çalışan veya konut sayısı, mevcut belgeler ve ihtiyaç için ön değerlendirme. Süre vaadi yoktur.",
                    "A preliminary assessment of site type, headcount or dwellings, existing documents and need. No time promise.",
                    "تقييم أوّلي لنوع المنشأة وعدد العاملين أو المساكن والوثائق والحاجة. بلا وعد بمدة.",
                    "Предварительная оценка: тип площадки, численность или жилища, документы и задача. Без обещания срока.",
                ), body=body)


def pages_b():
    return [guide_index(), *articles(), faq(), tool_check(), tool_cal(), lists(), trust(), about(), contact(), assess()]
