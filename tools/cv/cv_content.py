"""CV content, German and English. Facts only from the owner's own statements, his earlier CVs and his repositories.\nThe till maker's name is left out until he confirms it."""
CONTACT = [
    "Anger Str. 7 · 04177 Leipzig",
    '+49 177 6862064 · <a href="mailto:numakoudsie@gmail.com">numakoudsie@gmail.com</a>',
    '<b><a href="https://phyeinusul.com">phyeinusul.com</a></b> · <a href="https://github.com/Numa1997/SiteTest">github.com/Numa1997/SiteTest</a>',
    '<a href="https://www.linkedin.com/in/numa-koudsie-636803285">linkedin.com/in/numa-koudsie-636803285</a>',
]

WORK = [
    dict(d="02.2025 – heute", r="Manager im Leitungsteam", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Leitung von Service und Personal im Schichtbetrieb, Bestand und Bestellungen; seit 09.2026 in Vollzeit",
            "Pflege der Datenbank mit SQL und Python, die die ganze Kette von der Lieferung bis zum Gast erfasst"]),
    dict(d="10.2025 – 08.2026", r="Teamkoordinator Produktion", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Serienanlauf einer Superkondensator-Fertigung von der leeren Halle bis zur Serie, mit Inbetriebnahme und Qualifizierung von Anlagen und Sensoren entlang der Linie",
            "Fehler und Abweichungen mit Daten und physikalischen Toleranzen bis zur Ursache verfolgt; Arbeitsanweisungen geschrieben, Maschinenbediener geschult und die Schichtmannschaft geführt",
            "Rückverfolgbarkeit und Datenerfassung im MES mit Python und SQL automatisiert; Dashboards gebaut und Papierlisten durch Maschinen-Tracker in HTML und Supabase ersetzt"]),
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
            "Regelungs- und Chaosstudien mit Herleitung der Gleichungen: {{Geregeltes Doppelpendel|https://phyeinusul.com/de/simulations/pendulum-control}}, {{Zwei Stäbe auf einem Wagen balancieren|https://phyeinusul.com/de/simulations/double-inverted-pendulum}}, {{Spirographen im Impulsraum|https://phyeinusul.com/de/simulations/momentum-spirographs}}"]),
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
    sub="Physiker B.Sc. · Produktion und Prozess",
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
         b=["Series ramp-up of a supercapacitor production from an empty hall to series, with commissioning and qualification of machines and sensors along the line",
            "Traced faults and deviations to the root cause with data and physical tolerances; wrote procedures and work instructions, trained operators and led the shift crew",
            "Automated traceability and data capture in the MES with Python and SQL; built dashboards and replaced paper lists with machine trackers in HTML and Supabase"]),
    dict(d="08.2024 – 02.2025", r="Research Assistant", o="University of Göttingen, German Primate Center",
         b=["Organised behavioural data as tensors with Python, generated synthetic data and predicted behaviour with neural networks"]),
    dict(d="10.2024 – 01.2025", r="Teaching Assistant", o="Saxony International School, Reinsdorf",
         b=["Bilingual physics teaching for grades 6 to 12 with my own web simulations in JavaScript"]),
    dict(d="02.2023 – 04.2024", r="Management, Service and Database", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Management and service; built a SQL and Python database that stores the till data securely"]),
]
EN_PROJECTS = [
    dict(d="ongoing", r="Phyein Usul", o="phyeinusul.com and github.com/Numa1997/SiteTest",
         b=["Physics website with 17 simulations and 7 projects; data computed once on Kaggle GPUs with Python, checked by GitHub Actions and served by Cloudflare",
            "Control and chaos studies with lecture notes: {{Double Pendulum under Control|https://phyeinusul.com/simulations/pendulum-control}}, {{Balancing Two Rods on a Cart|https://phyeinusul.com/simulations/double-inverted-pendulum}}, {{Spirographs in Momentum Space|https://phyeinusul.com/simulations/momentum-spirographs}}"]),
]
EN_RESEARCH = [
    ("07.2022 – 12.2022", "Bachelor thesis", "University of Leipzig and TROPOS", "Solved the collision equation for droplets and ice in clouds numerically with Python, grade 2.1"),
    ("02.2021 – 04.2022", "Systems Analyst", "Faiveley Transport", "Compared the power use of two cooling systems by component; analysis automated in DIAdem"),
    ("10.2018 – 09.2019", "Research Assistant", "University of Oldenburg", "Laser-induced breakdown spectroscopy on lake sediments and analysis of the emission spectra"),
]
EN_EDU = [
    ("10.2020 – 12.2022", "B.Sc. Physics, University of Leipzig · grade 2.2"),
    ("09.2019 – 07.2020", "Erasmus+, University of Groningen, Netherlands"),
    ("10.2017 – 10.2019", "Engineering Physics, University of Oldenburg · 105 ECTS, average 1.7"),
]
EN = dict(
    lang="en", name="Numa Koudsie", title="CV Numa Koudsie",
    sub="Physicist B.Sc. · Production and process",
    langs="German C1 · English C2 · Arabic native",
    contact=CONTACT,
    pages=[([dict(h="Experience", items=EN_WORK),
             dict(h="Own projects", items=EN_PROJECTS),
             dict(h="Research during studies", items=[dict(d=d, r=r, o=o, b=[t]) for d, r, o, t in EN_RESEARCH]),
             dict(h="Education", edu=EN_EDU),
             dict(h="Alongside studies", note="Service and hospitality, security, trade-fair and event service, tutoring in mathematics and physics")],
            ("CV · Numa Koudsie", "Leipzig, December 2026"))])

CONTENT = {"site_de": DE, "site_en": EN}
