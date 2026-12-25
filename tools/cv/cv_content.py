"""CV content, German and English. Facts only from the owner's own statements, his earlier CVs and his repositories.\nThe till maker's name is left out until he confirms it.
Since 25 December 2026 the CV is aimed at calculation roles (Berechnungsingenieur, Berechnungsphysiker): no claim about transformers, high voltage or FEM tools."""
CONTACT = [
    "Anger Str. 7 · 04177 Leipzig",
    '+49 177 6862064 · <a href="mailto:numakoudsie@gmail.com">numakoudsie@gmail.com</a>',
    '<b><a href="https://phyeinusul.com">phyeinusul.com</a></b> · <a href="https://github.com/Numa1997/SiteTest">github.com/Numa1997/SiteTest</a>',
    '<a href="https://www.linkedin.com/in/numa-koudsie-636803285">linkedin.com/in/numa-koudsie-636803285</a>',
]

SKILLS = [
    ("Berechnen", "Differentialgleichungen numerisch lösen (Python, NumPy, Runge-Kutta, Boris-Verfahren), Herleitungen mit SymPy, Rechnungen gegen eine zweite, unabhängige Rechnung abgleichen"),
    ("Messen und prüfen", "Messdaten auswerten (DIAdem, Python), Abweichungen mit physikalischen Toleranzen bis zur Ursache verfolgen, Anlagen und Sensoren in Betrieb nehmen und qualifizieren"),
    ("Werkzeuge", "Python, SQL, JavaScript, Git; KI-gestütztes Programmieren mit Claude"),
]
WORK = [
    dict(d="10.2025 – 08.2026", r="Teamkoordinator Produktion", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Serienanlauf einer Superkondensator-Fertigung (Energiespeicher) von der leeren Halle bis zur Serie, mit Inbetriebnahme und Qualifizierung von Anlagen und Sensoren entlang der Linie",
            "Fehler und Abweichungen mit Daten und physikalischen Toleranzen bis zur Ursache verfolgt; Arbeitsanweisungen geschrieben, Bediener geschult, die Schichtmannschaft geführt",
            "Rückverfolgbarkeit und Datenerfassung im MES mit Python und SQL automatisiert; Papierlisten durch Maschinen-Tracker ersetzt"]),
    dict(d="02.2023 – heute", r="Manager im Leitungsteam", o="Dhillons Irish Pub & Grill, Leipzig (Pause 04.2024 bis 02.2025)",
         b=["Leitung von Service und Personal im Schichtbetrieb, Bestand und Bestellungen; seit 09.2026 in Vollzeit",
            "Datenbank mit SQL und Python für die Kasse und die Kette von der Lieferung bis zum Gast"]),
    dict(d="02.2021 – 04.2022", r="Systemanalytiker", o="Faiveley Transport",
         b=["Stromverbrauch zweier Kühlsysteme Bauteil für Bauteil verglichen; Auswertung in DIAdem automatisiert"]),
    dict(d="08.2024 – 02.2025", r="Wissenschaftliche Hilfskraft", o="Universität Göttingen, Deutsches Primatenzentrum",
         b=["Verhaltensdaten mit Python als Tensoren organisiert und mit neuronalen Netzen vorhergesagt"]),
    dict(d="10.2024 – 01.2025", r="Pädagogische Assistenz", o="Saxony International School, Reinsdorf",
         b=["Zweisprachiger Physikunterricht der Klassen 6 bis 12 mit eigenen Web-Simulationen"]),
]
PROJECTS = [
    dict(d="laufend", r="Phyein Usul", o="phyeinusul.com · Physik und Ideen von mir, Umsetzung zusammen mit Claude (KI)",
         b=["{{Der Weg eines Elektrons|https://phyeinusul.com/portfolios/electron-beam/}} (auf Englisch): zehn Kapitel von der Feldemissionsspitze bis zur gemessenen Linienbreite; Bewegung im elektrischen und magnetischen Feld numerisch gelöst, die Zahlen im Text von einer zweiten Python-Rechnung nachgerechnet",
            "17 Simulationen und 7 Projekte, zuerst {{Spirographen im Impulsraum|https://phyeinusul.com/de/simulations/momentum-spirographs.html}} (Chaos und Regelung), dann die Regelungsstudien {{Doppelpendel am Wagen|https://phyeinusul.com/de/simulations/pendulum-control.html}}, {{zwei Stäbe auf einem Wagen|https://phyeinusul.com/de/simulations/double-inverted-pendulum.html}}, {{Windturbine mit Generatormoment|https://phyeinusul.com/de/simulations/wind-turbine.html}} und {{hydraulische Presse mit 60 kN|https://phyeinusul.com/portfolios/hydraulics/de.html}}"]),
]
RESEARCH = [
    ("07.2022 – 12.2022", "Bachelorarbeit", "Universität Leipzig und TROPOS", "Kollisionsgleichung für Tropfen und Eis in Wolken numerisch mit Python gelöst, Annahmen offen dargelegt, Note 2,1"),
    ("10.2018 – 09.2019", "Wissenschaftliche Hilfskraft", "Universität Oldenburg", "Laserinduzierte Plasmaspektroskopie an Seesedimenten und Auswertung der Emissionsspektren"),
]
EDU = [
    ("10.2020 – 12.2022", "B.Sc. Physik, Universität Leipzig · Note 2,2"),
    ("09.2019 – 07.2020", "Erasmus+, Rijksuniversiteit Groningen, Niederlande"),
    ("10.2017 – 10.2019", "Engineering Physics, Universität Oldenburg · 105 ECTS, Durchschnitt 1,7"),
    ("nebenbei", "Gastronomie, Sicherheitsdienst, Messeservice, Nachhilfe in Mathematik und Physik"),
]
DE = dict(
    lang="de", name="Numa Koudsie", title="Lebenslauf Numa Koudsie",
    sub="Physiker B.Sc. · Berechnung, Messung und Prüfung",
    langs="Deutsch C1 · Englisch C2 · Arabisch Muttersprache",
    contact=CONTACT,
    pages=[([dict(h="Kenntnisse", edu=SKILLS),
             dict(h="Berufserfahrung", items=WORK),
             dict(h="Eigene Projekte", items=PROJECTS),
             dict(h="Forschung im Studium", items=[dict(d=d, r=r, o=o, b=[t]) for d, r, o, t in RESEARCH]),
             dict(h="Ausbildung", edu=EDU)],
            ("Lebenslauf · Numa Koudsie", "Leipzig, Dezember 2026"))])

EN_SKILLS = [
    ("Calculating", "Solving differential equations numerically (Python, NumPy, Runge-Kutta, Boris method), derivations with SymPy, checking a calculation against a second, independent one"),
    ("Measuring and testing", "Evaluating measured data (DIAdem, Python), tracing deviations to the cause with physical tolerances, commissioning and qualifying machines and sensors"),
    ("Tools", "Python, SQL, JavaScript, Git; AI-assisted programming with Claude"),
]
EN_WORK = [
    dict(d="10.2025 – 08.2026", r="Production Team Coordinator", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Series ramp-up of a supercapacitor (energy storage) production from an empty hall to series, with commissioning and qualification of machines and sensors along the line",
            "Traced faults and deviations to the cause with data and physical tolerances; wrote work instructions, trained operators, led the shift crew",
            "Automated traceability and data capture in the MES with Python and SQL; replaced paper lists with machine trackers"]),
    dict(d="02.2023 – today", r="Manager, management team", o="Dhillons Irish Pub & Grill, Leipzig (break 04.2024 to 02.2025)",
         b=["Leading service and staff in shifts, stock and ordering; full-time since 09.2026",
            "Database in SQL and Python for the till and the chain from delivery to the guest"]),
    dict(d="02.2021 – 04.2022", r="Systems Analyst", o="Faiveley Transport",
         b=["Compared the power use of two cooling systems component by component; automated the evaluation in DIAdem"]),
    dict(d="08.2024 – 02.2025", r="Research Assistant", o="University of Göttingen, German Primate Center",
         b=["Organised behavioural data as tensors with Python and predicted behaviour with neural networks"]),
    dict(d="10.2024 – 01.2025", r="Teaching Assistant", o="Saxony International School, Reinsdorf",
         b=["Bilingual physics teaching for grades 6 to 12 with my own web simulations"]),
]
EN_PROJECTS = [
    dict(d="ongoing", r="Phyein Usul", o="phyeinusul.com · physics and ideas by me, built together with Claude (AI)",
         b=["{{The path of an electron|https://phyeinusul.com/portfolios/electron-beam/}}: ten chapters from the field-emission tip to the measured line width; motion in electric and magnetic fields solved numerically, the numbers in the text recomputed by a second Python calculation",
            "17 simulations and 7 projects, first {{Spirographs in Momentum Space|https://phyeinusul.com/simulations/momentum-spirographs.html}} (chaos and control), then the control studies {{double pendulum on a cart|https://phyeinusul.com/simulations/pendulum-control.html}}, {{two rods on a cart|https://phyeinusul.com/simulations/double-inverted-pendulum.html}}, {{wind turbine with generator torque|https://phyeinusul.com/simulations/wind-turbine.html}} and {{hydraulic press at 60 kN|https://phyeinusul.com/portfolios/hydraulics/index.html}}"]),
]
EN_RESEARCH = [
    ("07.2022 – 12.2022", "Bachelor thesis", "University of Leipzig and TROPOS", "Solved the collision equation for droplets and ice in clouds numerically with Python, assumptions stated openly, grade 2.1"),
    ("10.2018 – 09.2019", "Research Assistant", "University of Oldenburg", "Laser-induced breakdown spectroscopy on lake sediments and analysis of the emission spectra"),
]
EN_EDU = [
    ("10.2020 – 12.2022", "B.Sc. Physics, University of Leipzig · grade 2.2"),
    ("09.2019 – 07.2020", "Erasmus+, University of Groningen, Netherlands"),
    ("10.2017 – 10.2019", "Engineering Physics, University of Oldenburg · 105 ECTS, average 1.7"),
    ("alongside", "Hospitality, security, trade-fair service, tutoring in mathematics and physics"),
]
EN = dict(
    lang="en", name="Numa Koudsie", title="CV Numa Koudsie",
    sub="Physicist B.Sc. · Calculation, measurement and testing",
    langs="German C1 · English C2 · Arabic native",
    contact=CONTACT,
    pages=[([dict(h="Skills", edu=EN_SKILLS),
             dict(h="Experience", items=EN_WORK),
             dict(h="Own projects", items=EN_PROJECTS),
             dict(h="Research during studies", items=[dict(d=d, r=r, o=o, b=[t]) for d, r, o, t in EN_RESEARCH]),
             dict(h="Education", edu=EN_EDU)],
            ("CV · Numa Koudsie", "Leipzig, December 2026"))])

CONTENT = {"site_de": DE, "site_en": EN}
