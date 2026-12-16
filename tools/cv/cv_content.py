"""CV content, German and English. Facts only from the owner's own statements and his earlier CV.
The site variants remove the till maker's name and the master's subject (see neutral= in cv.py) until he confirms them."""

CONTACT = [
    "Anger Str. 7 · 04177 Leipzig",
    "+49 177 6862064",
    '<a href="mailto:numakoudsie@gmail.com">numakoudsie@gmail.com</a>',
    '<b>phyeinusul.com</b> · <a href="https://www.linkedin.com/in/numa-koudsie-636803285">LinkedIn</a>',
]

DE_SKILLS = [
    ("Daten", "Python, SQL, Supabase, Web-Dashboards (HTML), Excel, DIAdem"),
    ("Methoden", "Datenprüfung und Rückverfolgbarkeit, Filterung, Clustering, neuronale Netze (GRU), numerische Simulation"),
    ("Werkzeuge", "MATLAB, Julia, Wolfram Mathematica, C++ (Grundlagen), GitHub, Kaggle, Colab, Cloudflare, MS Office"),
    ("CAD", "Autodesk Inventor, SolidWorks, AutoCAD"),
]
EN_SKILLS = [
    ("Data", "Python, SQL, Supabase, web dashboards (HTML), Excel, DIAdem"),
    ("Methods", "Data checks and traceability, filtering, clustering, neural networks (GRU), numerical simulation"),
    ("Tools", "MATLAB, Julia, Wolfram Mathematica, C++ (basics), GitHub, Kaggle, Colab, Cloudflare, MS Office"),
    ("CAD", "Autodesk Inventor, SolidWorks, AutoCAD"),
]

DE_WORK = [
    dict(d="02.2025 – heute", r="Manager im Leitungsteam", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Datenbank aufgebaut, die die ganze Kette von der Lieferung über den Bestand bis zum Verkauf erfasst",
            "Kassendaten (Vectron) automatisch abgerufen und sicher gespeichert; Basis für Auswertungen",
            "Personalführung im Schichtbetrieb, Bestand und Bestellungen; seit 09.2026 in Vollzeit"]),
    dict(d="10.2025 – 08.2026", r="Teamkoordinator Produktion", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Serienanlauf einer neuen Fertigung für Superkondensatoren mit aufgebaut, von der leeren Halle bis zur Serie",
            "Schnittstelle zwischen Bedienern, Ingenieuren und externen Technikern der Anlagenhersteller; dafür eine gemeinsame Kommunikationsplattform, Schichtpläne und tägliche Abstimmungen eingeführt",
            "Datenbanken, Web-Dashboards und Berichte für Prüf- und Produktionsdaten erstellt",
            "Datenerfassung und Rückverfolgbarkeit im MES mit Python und SQL automatisiert",
            "Produkte gegen physikalische Toleranzen geprüft und Abweichungen mit Daten bis zur Ursache verfolgt",
            "Mit den Bedienern digitale Maschinen-Tracker statt Papierlisten eingeführt"]),
    dict(d="08.2024 – 02.2025", r="Wissenschaftliche Hilfskraft", o="Universität Göttingen, Deutsches Primatenzentrum",
         b=["Verhaltensdaten in Tensoren organisiert; Vorhersage mit neuronalen Netzen (GRU); Berichte",
            ]),
    dict(d="10.2024 – 01.2025", r="Pädagogische Assistenz", o="Saxony International School, Reinsdorf",
         b=["Zweisprachiger Physikunterricht, Klassen 6 bis 12; Web-Simulationen für den Unterricht"]),
    dict(d="02.2023 – 04.2024", r="Daten- und Webmanagement (Minijob)", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Start des Datenbankprojekts: Kassendaten sicher speichern und an die Anwendung der Bar anbinden"]),
]

DE_RESEARCH = [
    dict(d="laufend", r="Phyein Usul", o="phyeinusul.com, eigene Physik-Website",
         b=["Simulationen mit Lehrtexten; Daten auf Kaggle und Colab erzeugt; zusammen mit der KI Claude gebaut"]),
    dict(d="07.2022 – 12.2022", r="Bachelorarbeit und Modellentwicklung", o="Universität Leipzig und TROPOS",
         b=["„Collisional Ice Multiplication Processes in Clouds“: Kollisionsgleichung numerisch gelöst (Python)"]),
    dict(d="02.2021 – 04.2022", r="Systemanalytiker", o="Faiveley Transport",
         b=["Stromverbrauch zweier Kühlsysteme Bauteil für Bauteil verglichen; Auswertung in DIAdem automatisiert"]),
    dict(d="10.2018 – 09.2019", r="Wissenschaftliche Hilfskraft", o="Universität Oldenburg",
         b=["Laserinduzierte Plasmaspektroskopie (LIBS) an Seesedimenten; Auswertung atomarer Emissionsspektren"]),
]

DE_EDU = [
    dict(d="04.2024 – 02.2025", r="Masterstudium Physik (ohne Abschluss)", o="Universität Göttingen, u. a. Maschinelles Lernen"),
    dict(d="10.2020 – 12.2022", r="B.Sc. Physik, Note 2,2", o="Universität Leipzig"),
    dict(d="09.2019 – 07.2020", r="Erasmus+", o="Rijksuniversiteit Groningen, Niederlande"),
    dict(d="10.2017 – 10.2019", r="Engineering Physics (ohne Abschluss)", o="Universität Oldenburg"),
]

DE_COMMON = dict(
    lang="de", name="Numa Koudsie", contact=CONTACT,
    skills_h="Kenntnisse", langs_h="Sprachen", other_h="Neben dem Studium",
    skills=DE_SKILLS,
    langs=[("Deutsch", "C1"), ("Englisch", "C2"), ("Arabisch", "Muttersprache")],
    other="Service und Gastronomie, Sicherheitsdienst, Messe- und Veranstaltungsservice",
)

CONTENT = {
    "de_site": dict(DE_COMMON,
        title="Lebenslauf Numa Koudsie",
        sub="Physiker (B.Sc.) · Datenanalyse · Simulation · Produktion",
        profile=("Physiker mit Praxis in Datenanalyse, Simulation und Produktion. Ich führe Daten aus verschiedenen "
                 "Systemen zusammen, prüfe sie auf Qualität und baue Datenbanken, Dashboards und Berichte. In der "
                 "Produktion habe ich gelernt, technische Abläufe für Bediener, Ingenieure und Leitung gleichermaßen "
                 "verständlich zu machen."),
        sections=[dict(h="Berufserfahrung", items=DE_WORK),
                  dict(h="Forschung und Datenprojekte", items=DE_RESEARCH),
                  dict(h="Ausbildung", items=DE_EDU)],
        foot_l="Lebenslauf · Numa Koudsie", foot_r="Stand Dezember 2026"),
}

EN_WORK = [
    dict(d="02.2025 – today", r="Manager, management team", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Built a database that records the whole chain from delivery through stock to sale",
            "Till data (Vectron) fetched automatically and stored securely; basis for analysis",
            "Shift staff leadership, stock and ordering; full-time since 09.2026"]),
    dict(d="10.2025 – 08.2026", r="Production Team Coordinator", o="Skeleton Technologies, Superfactory Markranstädt",
         b=["Helped ramp up a new supercapacitor production from an empty hall to series production",
            "Interface between operators, engineers and the equipment makers' external technicians; set up a shared communication platform, shift schedules and daily on-site meetings",
            "Built databases, web dashboards and reports for test and production data",
            "Automated data capture and traceability in the MES with Python and SQL",
            "Tested products against physical tolerances and traced deviations to their cause with data",
            "Introduced digital machine trackers with the operators in place of paper lists"]),
    dict(d="08.2024 – 02.2025", r="Research Assistant", o="University of Göttingen, German Primate Center",
         b=["Organised behavioural data in tensors; prediction with neural networks (GRU); reports"]),
    dict(d="10.2024 – 01.2025", r="Teaching Assistant", o="Saxony International School, Reinsdorf",
         b=["Bilingual physics teaching, grades 6 to 12; web simulations for class"]),
    dict(d="02.2023 – 04.2024", r="Data and Web Management (part-time)", o="Dhillons Irish Pub & Grill, Leipzig",
         b=["Started the database project: store till data securely and connect it to the bar's application"]),
]
EN_RESEARCH = [
    dict(d="ongoing", r="Phyein Usul", o="phyeinusul.com, personal physics website",
         b=["Simulations with lecture notes; data generated on Kaggle and Colab; built together with the AI Claude"]),
    dict(d="07.2022 – 12.2022", r="Bachelor thesis and model development", o="University of Leipzig and TROPOS",
         b=["“Collisional Ice Multiplication Processes in Clouds”: collision equation solved numerically (Python)"]),
    dict(d="02.2021 – 04.2022", r="Systems Analyst", o="Faiveley Transport",
         b=["Compared the power use of two cooling systems component by component; analysis automated in DIAdem"]),
    dict(d="10.2018 – 09.2019", r="Research Assistant", o="University of Oldenburg",
         b=["Laser-induced breakdown spectroscopy (LIBS) on lake sediments; analysis of atomic emission spectra"]),
]
EN_EDU = [
    dict(d="04.2024 – 02.2025", r="Master's studies in Physics (not completed)", o="University of Göttingen, incl. machine learning"),
    dict(d="10.2020 – 12.2022", r="B.Sc. Physics, grade 2.2", o="University of Leipzig"),
    dict(d="09.2019 – 07.2020", r="Erasmus+", o="University of Groningen, Netherlands"),
    dict(d="10.2017 – 10.2019", r="Engineering Physics (not completed)", o="University of Oldenburg"),
]
CONTENT["en_site"] = dict(
    lang="en", name="Numa Koudsie", contact=CONTACT, title="CV Numa Koudsie",
    sub="Physicist (B.Sc.) · Data analysis · Simulation · Production",
    profile=("Physicist with hands-on experience in data analysis, simulation and production. I bring data from "
             "different systems together, check its quality and build databases, dashboards and reports that "
             "operators, engineers and management can all follow."),
    sections=[dict(h="Experience", items=EN_WORK), dict(h="Research and data projects", items=EN_RESEARCH),
              dict(h="Education", items=EN_EDU)],
    skills_h="Skills", langs_h="Languages", other_h="Alongside studies", skills=EN_SKILLS,
    langs=[("German", "C1"), ("English", "C2"), ("Arabic", "native")],
    other="Service and hospitality, security, trade-fair and event service",
    foot_l="CV · Numa Koudsie", foot_r="As of December 2026")
