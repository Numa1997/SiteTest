# German and Arabic for the menu, contents panel and Data log of 16 December 2026. English -> (de, ar). Terms: docs/glossary.md.
# Stored with: python3 notes/fig13/visual-nav/tr_nav.py (writes one TR file per language and runs tools/i18n/fill.py).
L, R = '⁦', '⁩'   # LRI … PDI around a number with its unit on the Arabic page
def mb(x): return L + x + R
T = {
"16 data sets · 430.6 MB": ("16 Datensätze · 430.6 MB", "16 مجموعة بيانات · " + mb("430.6 MB")),
"17 data sets · 612.8 MB": ("17 Datensätze · 612.8 MB", "17 مجموعة بيانات · " + mb("612.8 MB")),
"3 data sets · 50.4 MB": ("3 Datensätze · 50.4 MB", "3 مجموعات بيانات · " + mb("50.4 MB")),
"31 data sets · 5.5 GB": ("31 Datensätze · 5.5 GB", "31 مجموعة بيانات · " + mb("5.5 GB")),
"32 data sets · 2.6 GB": ("32 Datensätze · 2.6 GB", "32 مجموعة بيانات · " + mb("2.6 GB")),
"6 · Data log": ("6 · Datenprotokoll", "6 · سجلّ البيانات"),
"7 · Downloads": ("7 · Downloads", "7 · التنزيلات"),
"99 data sets, 9.2 GB in all, are stored once in Cloudflare R2. Each has an index file in the repository that lists its files, their sizes and SHA-256 checksums, and how it was made. The descriptions are the ones written when the data were stored, in English.":
 ("99 Datensätze, zusammen 9.2 GB, liegen je einmal in Cloudflare R2. Zu jedem gibt es im Repository eine Indexdatei, die seine Dateien, ihre Größen und SHA-256-Prüfsummen auflistet und sagt, wie er entstand. Die Beschreibungen sind die, die beim Ablegen der Daten geschrieben wurden, auf Englisch.",
  "99 مجموعة بيانات، مجموعها " + mb("9.2 GB") + "، مخزَّنة مرةً واحدة في " + L + "Cloudflare R2" + R + ". لكلٍّ منها ملفّ فهرس في المستودع يسرد ملفاتها وأحجامها ومجاميع التحقق " + L + "SHA-256" + R + " وكيف صُنعت. والأوصاف هي التي كُتبت حين خُزِّنت البيانات، بالإنجليزية."),
"<i>1</i>Watch": ("<i>1</i>Ansehen", "<i>1</i>شاهد"),
"<i>2</i>Explore": ("<i>2</i>Erkunden", "<i>2</i>استكشف"),
"<i>3</i>Understand": ("<i>3</i>Verstehen", "<i>3</i>افهم"),
"<i>4</i>Derivations": ("<i>4</i>Herleitungen", "<i>4</i>الاشتقاقات"),
"<i>5</i>Computing": ("<i>5</i>Rechnen", "<i>5</i>الحساب"),
"<i>6</i>Data log": ("<i>6</i>Datenprotokoll", "<i>6</i>سجلّ البيانات"),
"<i>7</i>Downloads": ("<i>7</i>Downloads", "<i>7</i>التنزيلات"),
"All fifteen films": ("Alle fünfzehn Filme", "الأفلام الخمسة عشر كلها"),
"Appendix A: what your browser computes while you watch, and its checks.": ("Anhang A: was Ihr Browser rechnet, während Sie zusehen, und seine Prüfungen.", "الملحق A: ما يحسبه متصفّحك وأنت تشاهد، وفحوصه."),
"Appendix D: the 35 recorded jobs (Table D.1), the machine they ran on, the eye run in full.": ("Anhang D: die 35 protokollierten Rechenjobs (Tabelle D.1), die Maschine, auf der sie liefen, und der Lauf des Auges vollständig.", "الملحق D: المهامّ الـ35 المسجَّلة (الجدول D.1)، والآلة التي جرت عليها، وتشغيل العين كاملًا."),
"Close": ("Schließen", "إغلاق"),
"Data log": ("Datenprotokoll", "سجلّ البيانات"),
"Derived arrays and studies": ("Abgeleitete Felder und Studien", "مصفوفات ودراسات مشتقّة"),
"Documents": ("Dokumente", "المستندات"),
"Every recorded film, its versions, and the data each was drawn from.": ("Jeder aufgezeichnete Film, seine Fassungen und die Daten, aus denen er gezeichnet wurde.", "كل فيلم مسجَّل، ونسخه، والبيانات التي رُسم منها."),
"Every run, its code and its results, 162 kB PDF.": ("Jeder Lauf, sein Code und seine Ergebnisse, PDF mit 162 kB.", "كل تشغيل، وشيفرته، ونتائجه، ملف PDF بحجم " + mb("162 kB") + "."),
"Film 14: the eye appears": ("Film 14: das Auge entsteht", "الفيلم 14: العين تظهر"),
"Film 15: the story in plain words": ("Film 15: die Geschichte in einfachen Worten", "الفيلم 15: القصة بكلمات بسيطة"),
"Films and film data": ("Filme und Filmdaten", "الأفلام وبياناتها"),
"Five stations": ("Fünf Stationen", "خمس محطات"),
"Kaggle runs and sweeps": ("Kaggle-Läufe und Durchläufe", "تشغيلات Kaggle والمسوح"),
"Painted maps, previews, contact sheets and the colour-scale tests.": ("Gemalte Karten, Vorschauen, Kontaktbögen und die Tests der Farbskala.", "خرائط ملوَّنة، ومعاينات، وأوراق تلامس، واختبارات سلّم الألوان."),
"Pictures and maps": ("Bilder und Karten", "صور وخرائط"),
"The Kaggle runs": ("Die Kaggle-Läufe", "تشغيلات Kaggle"),
"The Kaggle runs (Appendix D) and every data set they left.": ("Die Kaggle-Läufe (Anhang D) und jeder Datensatz, den sie hinterließen.", "تشغيلات Kaggle (الملحق D) وكل مجموعة بيانات خلّفتها."),
"The PDFs: the story, the short book, the Kaggle computations.": ("Die PDFs: die Geschichte, das kurze Buch, die Kaggle-Rechnungen.", "ملفات PDF: القصة، والكتاب القصير، وحسابات Kaggle."),
"The code the page itself runs, the table from each equation to the screen, and the sources. The Kaggle runs and the data they left are in the Data log.":
 ("Der Code, den die Seite selbst ausführt, die Tabelle von jeder Gleichung bis zum Bildschirm und die Quellen. Die Kaggle-Läufe und die Daten, die sie hinterließen, stehen im Datenprotokoll.",
  "الشيفرة التي تشغّلها الصفحة نفسها، والجدول من كل معادلة إلى الشاشة، والمصادر. أما تشغيلات Kaggle والبيانات التي خلّفتها ففي سجلّ البيانات."),
"The computations as a document": ("Die Rechnungen als Dokument", "الحسابات في مستند"),
"The data sets": ("Die Datensätze", "مجموعات البيانات"),
"The live sheet": ("Das lebende Blatt", "الورقة الحيّة"),
"The page’s own computing": ("Was die Seite selbst rechnet", "ما تحسبه الصفحة بنفسها"),
"The raw output of every long computation: arrays of parting times, final states, logs.": ("Die Rohausgabe jeder langen Rechnung: Felder der Trennzeiten, Endzustände, Protokolle.", "المخرجات الخام لكل حساب طويل: مصفوفات أزمنة الافتراق، والحالات النهائية، والسجلّات."),
"The record of every computation": ("Das Protokoll jeder Rechnung", "سجلّ كل حساب"),
"What was computed from the raw runs: merged arrays, borders, indicators, tests.": ("Was aus den Rohläufen berechnet wurde: zusammengeführte Felder, Ränder, Indikatoren, Tests.", "ما حُسب من التشغيلات الخام: مصفوفات مدموجة، وحدود، ومؤشرات، واختبارات."),
"Where each number on this page was computed, and every data set the computations left behind.": ("Wo jede Zahl dieser Seite berechnet wurde, und jeder Datensatz, den die Rechnungen hinterließen.", "أين حُسب كل رقم في هذه الصفحة، وكل مجموعة بيانات خلّفتها الحسابات."),
"index": ("Index", "الفهرس"),
"Contents": ("Inhalt", "المحتويات"),
}
if __name__ == '__main__':
    import os, sys, subprocess, json
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    sys.path.insert(0, os.path.join(root, 'tools/i18n')); import build as B
    src = open(os.path.join(root, 'public/simulations/momentum-spirographs.html'), encoding='utf-8').read()
    pieces, attrs = B.cut(src, True)
    on = {B.norm(x): B.key(x) for x in [p[2] for p in pieces] + [a[3] for a in attrs]}
    for li, lang in enumerate(('de', 'ar')):
        TR = {}
        for en, tr in T.items():
            if en in on: TR[on[en]] = tr[li]
            else: print('not on the page:', en)
        f = '/tmp/tr_nav_%s.py' % lang
        open(f, 'w', encoding='utf-8').write('TR = ' + json.dumps(TR, ensure_ascii=False, indent=0))
        subprocess.run([sys.executable, os.path.join(root, 'tools/i18n/fill.py'), lang, 'simulations/momentum-spirographs.html', f], check=True)
