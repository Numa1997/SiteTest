"""CV content, German and English. Facts only from the owner's own statements, his earlier CVs and his repositories.\nThe till maker's name is left out until he confirms it."""
CONTACT = [
    "Anger Str. 7 · 04177 Leipzig",
    "+49 177 6862064 · numakoudsie@gmail.com",
    "<b>phyeinusul.com</b> · github.com/Numa1997/SiteTest",
    "linkedin.com/in/numa-koudsie-636803285",
]

WORK = [
    dict(d="02.2025 – heute", r="Manager im Leitungsteam", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Leitung von Service und Personal im Schichtbetrieb, Bestand und Bestellungen; seit 09.2026 in Vollzeit",
            "Pflege der Datenbank mit SQL und Python, die die ganze Kette von der Lieferung bis zum Gast erfasst"]),
    dict(d="10.2025 – 08.2026", r="Teamkoordinator Produktion", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Serienanlauf einer Superkondensator-Fertigung von der leeren Halle bis zur Serie, Inbetriebnahme von Anlagen und vielen Sensoren entlang der Linie",
            "Führung der Schichtmannschaft und fachliche Führung von Ingenieuren; Schnittstelle zu externen Ingenieuren und Technikern der Anlagenhersteller über eine Plattform und tägliche Abstimmungen",
            "Rückverfolgbarkeit im MES und Datenerfassung mit Python und SQL automatisiert; Datenbanken, Web-Dashboards in HTML und Berichte für Prüfergebnisse erstellt",
            "Maschinen-Tracker mit HTML und Supabase statt Papierlisten eingeführt; Prüfung gegen physikalische Toleranzen und Fehlersuche bis zur Ursache"]),
    dict(d="08.2024 – 02.2025", r="Wissenschaftliche Hilfskraft", o="Universität Göttingen, Deutsches Primatenzentrum",
         b=["Verhaltensdaten mit Python als Tensoren organisiert, synthetische Daten erzeugt und Verhalten mit neuronalen Netzen vorhergesagt"]),
    dict(d="10.2024 – 01.2025", r="Pädagogische Assistenz", o="Saxony International School, Reinsdorf",
         b=["Zweisprachiger Physikunterricht der Klassen 6 bis 12 mit eigenen Web-Simulationen in JavaScript"]),
    dict(d="02.2023 – 04.2024", r="Management, Service und Datenbank", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Management und Service; Aufbau einer Datenbank mit SQL und Python, die die Kassendaten abruft und sicher speichert"]),
]

PROJECTS = [
    dict(d="laufend", r="Phyein Usul", o="phyeinusul.com und github.com/Numa1997/SiteTest",
         b=["Physik-Website mit 17 Simulationen und 7 Projekten; Daten einmal auf Kaggle-GPUs mit Python berechnet, über GitHub Actions geprüft und über Cloudflare ausgeliefert",
            "Fig. 13 zum Chaos des Doppelpendels mit Karten über 205 892 Anstöße, berechnet auf zwei Kaggle-GPUs, und erklärenden Filmen"]),
]

RESEARCH = [
    ("07.2022 – 12.2022", "Bachelorarbeit", "Universität Leipzig und TROPOS", "Kollisionsgleichung für Tropfen und Eis in Wolken numerisch mit Python gelöst, Note 2,1"),
    ("02.2021 – 04.2022", "Systemanalytiker", "Faiveley Transport", "Stromverbrauch zweier Kühlsysteme Bauteil für Bauteil verglichen, Auswertung in DIAdem automatisiert"),
    ("10.2018 – 09.2019", "Wissenschaftliche Hilfskraft", "Universität Oldenburg", "Laserinduzierte Plasmaspektroskopie an Seesedimenten und Auswertung der Emissionsspektren"),
]

EDU = [
    ("10.2020 – 12.2022", "B.Sc. Physik, Universität Leipzig · Note 2,2"),
    ("09.2019 – 07.2020", "Erasmus+, Rijksuniversiteit Groningen, Niederlande"),
    ("10.2017 – 10.2019", "Engineering Physics, Universität Oldenburg · 105 ECTS, Durchschnitt 1,7"),
]

DE = dict(
    lang="de", name="Numa Koudsie", title="Lebenslauf Numa Koudsie",
    sub="Physiker B.Sc. · Daten und Simulation",
    langs="Deutsch C1 · Englisch C2 · Arabisch Muttersprache",
    contact=CONTACT,
    pages=[([dict(h="Berufserfahrung", items=WORK),
             dict(h="Eigene Projekte", items=PROJECTS),
             dict(h="Forschung im Studium", items=[dict(d=d, r=r, o=o, b=[t]) for d, r, o, t in RESEARCH]),
             dict(h="Ausbildung", edu=EDU),
             dict(h="Neben dem Studium", note="Service und Gastronomie, Sicherheitsdienst, Messe- und Veranstaltungsservice, Nachhilfe in Mathematik und Physik")],
            ("Lebenslauf · Numa Koudsie", "Leipzig, Dezember 2026"))])

EN_WORK = [
    dict(d="02.2025 – today", r="Manager, management team", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Leading service and staff in shifts, stock and ordering; full-time since 09.2026",
            "Maintaining the database with SQL and Python that records the whole chain from delivery to the guest"]),
    dict(d="10.2025 – 08.2026", r="Production Team Coordinator", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Series ramp-up of a supercapacitor production from an empty hall to series, commissioning of machines and many sensors along the line",
            "Led the shift crew and gave technical direction to engineers; interface to the equipment makers' external engineers and technicians through one platform and daily meetings",
            "Automated traceability in the MES and data capture with Python and SQL; built databases, web dashboards in HTML and reports for test results",
            "Introduced machine trackers with HTML and Supabase in place of paper lists; testing against physical tolerances and fault tracing to the root cause"]),
    dict(d="08.2024 – 02.2025", r="Research Assistant", o="University of Göttingen, German Primate Center",
         b=["Organised behavioural data as tensors with Python, generated synthetic data and predicted behaviour with neural networks"]),
    dict(d="10.2024 – 01.2025", r="Teaching Assistant", o="Saxony International School, Reinsdorf",
         b=["Bilingual physics teaching for grades 6 to 12 with my own web simulations in JavaScript"]),
    dict(d="02.2023 – 04.2024", r="Management, Service and Database", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Management and service; built a database with SQL and Python that fetches the till data and stores it securely"]),
]
EN_PROJECTS = [
    dict(d="ongoing", r="Phyein Usul", o="phyeinusul.com and github.com/Numa1997/SiteTest",
         b=["Physics website with 17 simulations and 7 projects; data computed once on Kaggle GPUs with Python, checked by GitHub Actions and served by Cloudflare",
            "Fig. 13 on the chaos of the double pendulum, with maps of 205 892 kicks computed on two Kaggle GPUs, and explanatory films"]),
]
EN_RESEARCH = [
    ("07.2022 – 12.2022", "Bachelor thesis", "University of Leipzig and TROPOS", "Solved the collision equation for droplets and ice in clouds numerically with Python, grade 2.1"),
    ("02.2021 – 04.2022", "Systems Analyst", "Faiveley Transport", "Compared the power use of two cooling systems component by component, automated the analysis in DIAdem"),
    ("10.2018 – 09.2019", "Research Assistant", "University of Oldenburg", "Laser-induced breakdown spectroscopy on lake sediments and analysis of the emission spectra"),
]
EN_EDU = [
    ("10.2020 – 12.2022", "B.Sc. Physics, University of Leipzig · grade 2.2"),
    ("09.2019 – 07.2020", "Erasmus+, University of Groningen, Netherlands"),
    ("10.2017 – 10.2019", "Engineering Physics, University of Oldenburg · 105 ECTS, average 1.7"),
]
EN = dict(
    lang="en", name="Numa Koudsie", title="CV Numa Koudsie",
    sub="Physicist B.Sc. · Data and simulation",
    langs="German C1 · English C2 · Arabic native",
    contact=CONTACT,
    pages=[([dict(h="Experience", items=EN_WORK),
             dict(h="Own projects", items=EN_PROJECTS),
             dict(h="Research during studies", items=[dict(d=d, r=r, o=o, b=[t]) for d, r, o, t in EN_RESEARCH]),
             dict(h="Education", edu=EN_EDU),
             dict(h="Alongside studies", note="Service and hospitality, security, trade-fair and event service, tutoring in mathematics and physics")],
            ("CV · Numa Koudsie", "Leipzig, December 2026"))])

CONTENT = {"site_de": DE, "site_en": EN}
