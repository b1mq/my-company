class Office:
    def __init__(
        self,
        slug,
        country,
        city,
        title,
        address,
        district,
        schedule,
        phone,
        email,
        support_email,
        manager_name,
        manager_role,
        manager_bio,
        image,
        employees,
        is_headquarters=False,
    ):
        self.slug = slug
        self.country = country
        self.city = city
        self.title = title
        self.address = address
        self.district = district
        self.schedule = schedule
        self.phone = phone
        self.email = email
        self.support_email = support_email
        self.manager_name = manager_name
        self.manager_role = manager_role
        self.manager_bio = manager_bio
        self.image = image
        self.employees = employees
        self.is_headquarters = is_headquarters
        self.url = f'/contacts/{slug}/'


class NewsArticle:
    def __init__(
        self,
        title,
        category,
        category_slug,
        date_str,
        summary,
        read_minutes,
        author,
        is_featured=False,
        target_url='/news/',
        target_label='Подробнее',
    ):
        self.title = title
        self.category = category
        self.category_slug = category_slug
        self.date_str = date_str
        self.summary = summary
        self.read_minutes = read_minutes
        self.author = author
        self.is_featured = is_featured
        self.target_url = target_url
        self.target_label = target_label


class Person:
    def __init__(
        self,
        full_name,
        initials,
        role,
        group,
        experience_years,
        bio,
        email,
        badge='',
    ):
        self.full_name = full_name
        self.initials = initials
        self.role = role
        self.group = group
        self.experience_years = experience_years
        self.bio = bio
        self.email = email
        self.badge = badge


class Department:
    def __init__(self, title, tag, staff_count, description, highlights):
        self.title = title
        self.tag = tag
        self.staff_count = staff_count
        self.description = description
        self.highlights = highlights


class Milestone:
    def __init__(self, year, tag, title, description):
        self.year = year
        self.tag = tag
        self.title = title
        self.description = description


class CompanyValue:
    def __init__(self, tag, title, description):
        self.tag = tag
        self.title = title
        self.description = description


class PartnerCompany:
    def __init__(self, tag, name, region, description):
        self.tag = tag
        self.name = name
        self.region = region
        self.description = description


class ServicePackage:
    def __init__(
        self,
        slug,
        title,
        tag,
        short_tag,
        summary,
        description,
        price_from,
        sla,
        image,
        features,
        office_url,
        office_label,
        is_popular=False,
    ):
        self.slug = slug
        self.title = title
        self.tag = tag
        self.short_tag = short_tag
        self.summary = summary
        self.description = description
        self.price_from = price_from
        self.sla = sla
        self.image = image
        self.features = features
        self.office_url = office_url
        self.office_label = office_label
        self.is_popular = is_popular
        self.url = f'/services/{slug}/'


OFFICES = [
    Office(
        slug='france',
        country='Франция',
        city='Париж',
        title='Парижский филиал «ТехноСферы»',
        address='15 Place Vendôme, 75001 Paris, France',
        district='Деловой квартал La Défense, Tour Ariane',
        schedule='Пн — Пт: с 9:00 до 18:00 (CET)',
        phone='+33 (1) 40-50-60-70',
        email='france@technosfera.example',
        support_email='eu-support@technosfera.example',
        manager_name='Жан-Люк Дюбуа',
        manager_role='Директор европейского направления',
        manager_bio='Курирует развитие партнерских соглашений и внедрение мультиоблачных решений во Франции и странах Бенилюкса.',
        image='images/office-paris.svg',
        employees=68,
        is_headquarters=False,
    ),
    Office(
        slug='ukraine',
        country='Украина',
        city='Киев',
        title='Киевский инженерный хаб',
        address='г. Киев, Спортивная площадь, д. 1А',
        district='Бизнес-центр Gulliver, Башня А, 24 этаж',
        schedule='Пн — Пт: с 9:00 до 18:30 (EET)',
        phone='+380 (44) 390-00-55',
        email='ukraine@technosfera.example',
        support_email='hr-kyiv@technosfera.example',
        manager_name='Тарас Шевченко',
        manager_role='Руководитель центра разработки',
        manager_bio='Координирует разработку высоконагруженных платформ, менторские программы и техническое развитие инженерных команд.',
        image='images/office-kyiv.svg',
        employees=145,
        is_headquarters=True,
    ),
    Office(
        slug='austria',
        country='Австрия',
        city='Вена',
        title='Венский центр финтех-консалтинга',
        address='Kärntner Ring 5-7, 1010 Wien, Österreich',
        district='Комплекс Palais Corso, 4 этаж',
        schedule='Пн — Пт: с 9:00 до 18:00 (CET)',
        phone='+43 (1) 512-34-56',
        email='austria@technosfera.example',
        support_email='fintech-wien@technosfera.example',
        manager_name='Стефан Майер',
        manager_role='Управляющий директор в Австрии',
        manager_bio='Специализируется на финансовом комплаенсе, интеграции банковских API и корпоративном обслуживании в регионе DACH.',
        image='images/office-vienna.svg',
        employees=54,
        is_headquarters=False,
    ),
    Office(
        slug='germany',
        country='Германия',
        city='Берлин',
        title='Берлинский центр автоматизации и ИИ',
        address='Potsdamer Platz 10, 10785 Berlin, Deutschland',
        district='Деловой комплекс Haus Huth, 6 этаж',
        schedule='Пн — Пт: с 9:00 до 18:00 (CET)',
        phone='+49 (30) 200-45-90',
        email='germany@technosfera.example',
        support_email='ai-berlin@technosfera.example',
        manager_name='Лукас Шмидт',
        manager_role='Директор филиала в Германии',
        manager_bio='Отвечает за внедрение интеллектуальной промышленной аналитики и партнерство с производственными концернами.',
        image='images/office-berlin.svg',
        employees=83,
        is_headquarters=False,
    ),
]

NEWS_ARTICLES = [
    NewsArticle(
        title='Запуск облачной аналитической платформы TechnoCloud 4.0',
        category='Пресс-релиз',
        category_slug='releases',
        date_str='01 декабря 2026',
        summary='Обновленная платформа анализа больших данных получила модуль предиктивного масштабирования и снижение энергопотребления кластеров на 28%.',
        read_minutes=4,
        author='Пресс-служба ТехноСферы',
        is_featured=True,
        target_url='/news/releases/',
        target_label='Все пресс-релизы',
    ),
    NewsArticle(
        title='Опыт сокращения задержек API на 42% в распределенных системах',
        category='Технологии',
        category_slug='tech',
        date_str='22 ноября 2026',
        summary='Архитекторы киевского и берлинского центров опубликовали технический отчет по переходу на асинхронную маршрутизацию трафика.',
        read_minutes=7,
        author='Елена Соколова',
        is_featured=True,
        target_url='/news/tech/',
        target_label='Читать в разделе Технологии',
    ),
    NewsArticle(
        title='ТехноСфера на саммите Cloud & Security в Вене',
        category='События',
        category_slug='events',
        date_str='14 ноября 2026',
        summary='Команда кибербезопасности представила доклад об автоматической защите контейнерных сред от атак нулевого дня.',
        read_minutes=3,
        author='Стефан Майер',
        is_featured=False,
        target_url='/news/events/',
        target_label='Календарь событий',
    ),
    NewsArticle(
        title='Победа в европейской премии «Инновационный IT-прорыв года»',
        category='Пресс-релиз',
        category_slug='releases',
        date_str='03 ноября 2026',
        summary='Платформа автоматизации банковского комплаенса получила высшую оценку жюри за надежность и скорость интеграции.',
        read_minutes=5,
        author='Марина Белова',
        is_featured=False,
        target_url='/services/security/',
        target_label='Узнать о решениях',
    ),
    NewsArticle(
        title='Выпуск версии 3.0 корпоративной шины данных',
        category='Технологии',
        category_slug='tech',
        date_str='10 ноября 2026',
        summary='Поддержка автоматического гео-шардирования очередей сообщений, сквозного шифрования TLS 1.3 и мгновенной трассировки.',
        read_minutes=6,
        author='Тарас Шевченко',
        is_featured=False,
        target_url='/news/tech/',
        target_label='Подробнее о шине',
    ),
    NewsArticle(
        title='Форум European Cloud Architecture 2026 в Париже',
        category='События',
        category_slug='events',
        date_str='12 декабря 2026',
        summary='Ведущие архитекторы парижского офиса проведут мастер-класс по миграции монолитных банковских систем в мультиоблачную среду.',
        read_minutes=4,
        author='Жан-Люк Дюбуа',
        is_featured=True,
        target_url='/news/events/',
        target_label='Программа форума',
    ),
    NewsArticle(
        title='Локальные модели анализа финансовых аномалий',
        category='Технологии',
        category_slug='tech',
        date_str='29 октября 2026',
        summary='Исследователи уменьшили объем памяти нейросетей в четыре раза без потери точности обнаружения мошеннических транзакций.',
        read_minutes=8,
        author='Лукас Шмидт',
        is_featured=False,
        target_url='/services/ai/',
        target_label='Лаборатория ИИ',
    ),
    NewsArticle(
        title='Открытие инженерного центра в Берлине',
        category='Пресс-релиз',
        category_slug='releases',
        date_str='19 октября 2026',
        summary='Новый офис усиливает присутствие компании в Германии и расширяет команду консалтинга по промышленной автоматизации.',
        read_minutes=3,
        author='Александр Воронов',
        is_featured=False,
        target_url='/contacts/germany/',
        target_label='Контакты Берлина',
    ),
    NewsArticle(
        title='Итоги ежегодного инженерного хакатона в Киеве',
        category='События',
        category_slug='events',
        date_str='15 ноября 2026',
        summary='Двадцать команд за 48 часов разработали прототипы для умной маршрутизации трафика и мониторинга энергоэффективности серверов.',
        read_minutes=5,
        author='Тарас Шевченко',
        is_featured=False,
        target_url='/contacts/ukraine/',
        target_label='Киевский хаб',
    ),
]

PEOPLE = [
    Person(
        full_name='Александр Воронов',
        initials='АВ',
        role='Генеральный директор (CEO)',
        group='executives',
        experience_years=16,
        bio='Руководит стратегией развития холдинга, ключевыми клиентскими контрактами и выходом компании на новые международные рынки.',
        email='voronov@technosfera.example',
        badge='CEO',
    ),
    Person(
        full_name='Елена Соколова',
        initials='ЕС',
        role='Технический директор (CTO)',
        group='executives',
        experience_years=14,
        bio='Курирует инженерную архитектуру всех платформ компании, лабораторию искусственного интеллекта и стандарты DevSecOps.',
        email='sokolova@technosfera.example',
        badge='CTO',
    ),
    Person(
        full_name='Дмитрий Кузнецов',
        initials='ДК',
        role='Операционный директор (COO)',
        group='executives',
        experience_years=12,
        bio='Обеспечивает слаженную работу филиалов во Франции, Украине, Австрии и Германии, отвечая за соблюдение SLA.',
        email='kuznetsov@technosfera.example',
        badge='COO',
    ),
    Person(
        full_name='Марина Белова',
        initials='МБ',
        role='Финансовый директор (CFO)',
        group='executives',
        experience_years=13,
        bio='Управляет инвестиционной стратегией, международным финансовым аудитом МСФО и устойчивым масштабированием активов.',
        email='belova@technosfera.example',
        badge='CFO',
    ),
    Person(
        full_name='Виктор Морозов',
        initials='ВМ',
        role='Председатель совета директоров',
        group='board',
        experience_years=21,
        bio='Эксперт технологических инвестиций, курирующий стратегические партнерства, слияния и расширение в странах ЕС.',
        email='morozov@technosfera.example',
        badge='Стратегия',
    ),
    Person(
        full_name='Анна Романова',
        initials='АР',
        role='Независимый директор по аудиту',
        group='board',
        experience_years=19,
        bio='Специалист международного корпоративного права, возглавляющий комитет по контролю рисков, этике и информационной прозрачности.',
        email='romanova@technosfera.example',
        badge='Контроль',
    ),
    Person(
        full_name='Лоран Мартен',
        initials='ЛМ',
        role='Член совета директоров',
        group='board',
        experience_years=17,
        bio='Представляет европейских институциональных инвесторов, отвечает за развитие долгосрочных облачных инициатив в Западной Европе.',
        email='martin@technosfera.example',
        badge='ЕС',
    ),
    Person(
        full_name='Проф. Клаус Вебер',
        initials='КВ',
        role='Советник по криптографии',
        group='advisors',
        experience_years=24,
        bio='Консультирует лабораторию безопасности по внедрению постквантовых алгоритмов шифрования и защите распределенных реестров.',
        email='weber@technosfera.example',
        badge='Криптография',
    ),
    Person(
        full_name='Игорь Коваленко',
        initials='ИК',
        role='Советник по распределенным базам',
        group='advisors',
        experience_years=18,
        bio='Автор научных трудов по консенсусным алгоритмам, помогает оптимизировать географически распределенные хранилища высокой доступности.',
        email='kovalenko@technosfera.example',
        badge='Data',
    ),
    Person(
        full_name='Софи Дюран',
        initials='СД',
        role='Советник по этике ИИ',
        group='advisors',
        experience_years=11,
        bio='Курирует соответствие интеллектуальных модулей компании европейскому регламенту AI Act и стандартам прозрачности моделей.',
        email='durand@technosfera.example',
        badge='AI Act',
    ),
]

DEPARTMENTS = [
    Department(
        title='Департамент бэкенд-разработки',
        tag='Инженерия',
        staff_count=140,
        description='Проектируем отказоустойчивые микросервисы, высоконагруженные шины данных и корпоративные порталы на Python и Go.',
        highlights=[
            'Проектирование распределенных систем',
            'Интеграция с платежными и ERP-контурами',
            'Оптимизация отклика API до единиц миллисекунд',
        ],
    ),
    Department(
        title='Команда UI/UX и фронтенда',
        tag='Интерфейсы',
        staff_count=65,
        description='Создаем доступные, адаптивные и интуитивно понятные пользовательские интерфейсы с опорой на исследования.',
        highlights=[
            'Прототипирование и единые дизайн-системы',
            'Высокая производительность клиентской части',
            'Соблюдение стандартов доступности WCAG',
        ],
    ),
    Department(
        title='Центр кибербезопасности (SOC)',
        tag='Безопасность',
        staff_count=45,
        description='Круглосуточный мониторинг периметров клиентов, поиск уязвимостей и обеспечение соответствия регламентам защиты данных.',
        highlights=[
            'Регулярные тесты на проникновение',
            'Аудит архитектуры безопасности',
            'Мгновенное реагирование на инциденты',
        ],
    ),
    Department(
        title='Лаборатория качества (QA & SRE)',
        tag='Качество',
        staff_count=55,
        description='Гарантируем стабильность релизов за счет многоуровневого автоматического тестирования и инженерных практик надежности.',
        highlights=[
            'Автоматизация сквозных проверок',
            'Нагрузочное и стресс-тестирование',
            'Непрерывная доставка обновлений без простоев',
        ],
    ),
]

MILESTONES = [
    Milestone(
        year=2015,
        tag='Основание',
        title='Запуск первых веб-платформ',
        description='Пять инженеров открыли первую лабораторию разработки и внедрили логистический портал, ускоривший обработку заявок в три раза.',
    ),
    Milestone(
        year=2018,
        tag='Расширение',
        title='Открытие центра разработки в Киеве',
        description='Штат компании вырос до 80 специалистов, запущено направление нагрузочного тестирования и DevOps-автоматизации.',
    ),
    Milestone(
        year=2021,
        tag='Международный рынок',
        title='Выход в Западную и Центральную Европу',
        description='Открыты представительства в Париже и Вене. Получен международный сертификат информационной безопасности ISO/IEC 27001.',
    ),
    Milestone(
        year=2024,
        tag='Инновации',
        title='Лаборатория ИИ и офис в Берлине',
        description='Создано подразделение прикладного искусственного интеллекта для промышленной аналитики и открыт инжиниринговый центр в Германии.',
    ),
]

VALUES = [
    CompanyValue(
        tag='Ориентир',
        title='Технологическая независимость',
        description='Мы строим системы, свободные от привязки к единственному поставщику. Архитектура клиентов остается гибкой и переносимой между облаками.',
    ),
    CompanyValue(
        tag='Ответственность',
        title='Приватность по умолчанию',
        description='Защита данных закладывается на этапе проектирования архитектуры, а не добавляется после запуска. Все процессы прозрачны для аудита.',
    ),
    CompanyValue(
        tag='Социум',
        title='Инвестиции в образование',
        description='Ежегодно проводим открытые инженерные школы, поддерживаем университетские хакатоны и развиваем программы стажировок.',
    ),
]

PARTNERS = [
    PartnerCompany(
        tag='Облачные провайдеры',
        name='EuroCloud Systems',
        region='Франция и Германия',
        description='Совместное развертывание геораспределенных дата-центров уровня Tier III во Франкфурте, Париже и Вене с низкой сетевой задержкой.',
    ),
    PartnerCompany(
        tag='Финтех',
        name='Alpine Bank Group',
        region='Австрия и Швейцария',
        description='Долгосрочное сотрудничество в области безопасной цифровой трансформации платежных шлюзов и комплаенс-мониторинга.',
    ),
    PartnerCompany(
        tag='Образование',
        name='Европейский IT-консорциум',
        region='Европа',
        description='Совместные научные гранты, разработка открытых стандартов оценки надежности нейросетевых моделей и программы обмена специалистами.',
    ),
]

SERVICES = [
    ServicePackage(
        slug='cloud',
        title='Облачная инфраструктура и DevOps',
        tag='Cloud & DevOps',
        short_tag='Облака',
        summary='Проектирование и круглосуточное администрирование отказоустойчивых облачных кластеров с гарантией доступности 99.98%.',
        description='Мы переносим критически важные сервисы в распределенные облака без остановки бизнеса и выстраиваем прозрачный мониторинг ресурсов.',
        price_from=12000,
        sla='99.98%',
        image='images/service-cloud.svg',
        features=[
            'Оркестрация контейнеров и автоматическое масштабирование кластеров',
            'Инфраструктура как код (IaC) с воспроизводимостью за минуты',
            'Георезервирование данных между дата-центрами Франции, Австрии и Германии',
            'Круглосуточное дежурство инженеров SRE с реакцией до 5 минут',
        ],
        office_url='/contacts/france/',
        office_label='Связаться с облачным центром',
        is_popular=True,
    ),
    ServicePackage(
        slug='development',
        title='Заказная разработка ПО',
        tag='Custom Software',
        short_tag='Разработка',
        summary='Создание веб-платформ, личных кабинетов, микросервисов и корпоративных порталов под индивидуальные требования заказчика.',
        description='Выделенные продуктовые команды берут на себя все этапы: от бизнес-анализа и UI/UX-прототипирования до запуска и развития.',
        price_from=18500,
        sla='99.95%',
        image='images/service-dev.svg',
        features=[
            'Высоконагруженные веб-приложения на Django, FastAPI и Go',
            'Современные адаптивные интерфейсы с быстрой загрузкой',
            'Интеграция с платежными шлюзами, CRM и складскими системами',
            'Автоматическое покрытие тестами и прозрачные двухнедельные релизы',
        ],
        office_url='/contacts/ukraine/',
        office_label='Обсудить с центром разработки',
        is_popular=True,
    ),
    ServicePackage(
        slug='security',
        title='Информационная безопасность',
        tag='Cybersecurity',
        short_tag='Безопасность',
        summary='Комплексный аудит кода и инфраструктуры, тестирование на проникновение, защита от DDoS и соответствие стандарту ISO 27001.',
        description='Команда сертифицированных аудиторов выявляет уязвимости до того, как ими смогут воспользоваться злоумышленники.',
        price_from=9500,
        sla='99.99%',
        image='images/service-security.svg',
        features=[
            'Тестирование на проникновение (Pentest) веб-сервисов и мобильных API',
            'Внедрение практик безопасной разработки (DevSecOps) в CI/CD',
            'Круглосуточный центр мониторинга угроз (SOC 24/7)',
            'Подготовка инфраструктуры к сертификации ISO/IEC 27001 и GDPR',
        ],
        office_url='/contacts/austria/',
        office_label='Консультация по безопасности',
        is_popular=False,
    ),
    ServicePackage(
        slug='ai',
        title='Искусственный интеллект и аналитика',
        tag='AI & Big Data',
        short_tag='ИИ и аналитика',
        summary='Разработка предиктивных моделей, систем компьютерного зрения и корпоративных хранилищ данных для точных бизнес-решений.',
        description='Мы строим единые хранилища данных и обучаем специализированные модели машинного обучения в закрытом контуре заказчика.',
        price_from=22000,
        sla='99.90%',
        image='images/service-ai.svg',
        features=[
            'Системы прогнозирования спроса и оптимизации логистики',
            'Компьютерное зрение для контроля качества на производстве',
            'Интеллектуальный поиск по корпоративным базам знаний',
            'Выявление финансовых аномалий и скоринг в режиме реального времени',
        ],
        office_url='/contacts/germany/',
        office_label='Связаться с ИИ-лабораторией',
        is_popular=False,
    ),
]
