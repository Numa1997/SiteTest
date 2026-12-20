"""German and Arabic for the sentences the split of the Fig. 13 page added (20 December 2026). Used by i18n_split.py, which stores them in the
tables of the pages that hold them. Terms as in docs/glossary.md and the earlier tables: "The working" = "Die Rechnung" / "خطوات الحساب"."""
import re

BASE = {'de': 'Spirographen im Impulsraum', 'ar': 'رسوم السبيروغراف في فضاء الزخم'}
TEXT = {   # English piece (whitespace collapsed) -> {lang: translation}
    'The whole argument in plain words, from the machine to the fractal border. Pictures, films and results are open; the algebra waits on the working pages, one link at the end of each chapter.': {
        'de': 'Das ganze Argument in einfachen Worten, von der Maschine bis zur fraktalen Grenze. Bilder, Filme und Ergebnisse liegen offen; die Algebra wartet auf den Rechenseiten, ein Link am Ende jedes Kapitels.',
        'ar': 'الحجّة كلها بكلمات بسيطة، من الآلة إلى الحدّ الكسوري. الصور والأفلام والنتائج مفتوحة؛ أما الجبر فينتظر في صفحات خطوات الحساب، برابطٍ واحد في نهاية كل فصل.'},
    'The story · Fig. 13 · six parts and 22 chapters': {
        'de': 'Die Geschichte · Abb. 13 · sechs Teile und 22 Kapitel', 'ar': 'القصة · الشكل 13 · ستة أجزاء و22 فصلًا'},
    'The working of this chapter: derivations, worked examples, problems and data notes': {
        'de': 'Die Rechnung zu diesem Kapitel: Herleitungen, durchgerechnete Beispiele, Aufgaben und Datennotizen',
        'ar': 'خطوات الحساب لهذا الفصل: الاشتقاقات والأمثلة المحلولة والمسائل وملاحظات البيانات'},
    'All the algebra is written out, chapter by chapter, on six pages, one for each part of the story. Every chapter’s working is a set of closed parts: open one with a tap.': {
        'de': 'Die ganze Algebra ist ausgeschrieben, Kapitel für Kapitel, auf sechs Seiten, eine für jeden Teil der Geschichte. Die Rechnung jedes Kapitels besteht aus geschlossenen Teilen: Öffnen Sie einen mit einem Tippen.',
        'ar': 'الجبر كله مكتوب بتفاصيله، فصلًا فصلًا، في ست صفحات، صفحةٌ لكل جزء من القصة. وخطوات الحساب في كل فصل أجزاءٌ مطويّة: افتح أيّها بلمسة.'},
    'The algebra behind the chapters of this part of the story, written out. Every part below is closed: tap one to open it; each chapter links back to its place in the story.': {
        'de': 'Die Algebra hinter den Kapiteln dieses Teils der Geschichte, ausgeschrieben. Jeder Teil unten ist geschlossen: Tippen Sie einen an, um ihn zu öffnen; jedes Kapitel verweist zurück auf seinen Platz in der Geschichte.',
        'ar': 'الجبر الذي تقوم عليه فصول هذا الجزء من القصة، مكتوبًا بتفاصيله. كل جزءٍ أدناه مطويّ: المس أحدها لتفتحه؛ ويرجع كل فصلٍ برابطٍ إلى موضعه في القصة.'},
    'Back to the story': {'de': 'Zurück zur Geschichte', 'ar': 'العودة إلى القصة'},
    'The derivations, appendices and data behind Fig. 13, Spirographs in Momentum Space: every equation written out, how every number was made, every data set.': {
        'de': 'Die Herleitungen, Anhänge und Daten hinter Abb. 13, Spirographen im Impulsraum: jede Gleichung ausgeschrieben, wie jede Zahl entstand, jeder Datensatz.',
        'ar': 'الاشتقاقات والملاحق والبيانات خلف الشكل 13، رسوم السبيروغراف في فضاء الزخم: كل معادلة مكتوبة بتفاصيلها، وكيف نشأ كل رقم، وكل مجموعة بيانات.'},
    'The code the page itself runs, the table from each equation to the screen, and the sources.': {
        'de': 'Der Code, den die Seite selbst ausführt, die Tabelle von jeder Gleichung bis zum Bildschirm und die Quellen.',
        'ar': 'الشيفرة التي تشغّلها الصفحة نفسها، والجدول من كل معادلة إلى الشاشة، والمصادر.'},
    '<i>←</i>The story': {'de': '<i>←</i>Die Geschichte', 'ar': '<i>→</i>القصة'},
    'The working<span class="dot">.</span>': {'de': 'Die Rechnung<span class="dot">.</span>', 'ar': 'خطوات الحساب<span class="dot">.</span>'},
}
PATTERN = [   # (regex on the English piece, {lang: template}); groups are filled in, titles through `pool`
    (r'(\d+) data sets, (.+) in all, stored once in R2, each with its checksums\.', {
        'de': '{1} Datensätze, zusammen {2}, einmal in R2 gespeichert, jeder mit seinen Prüfsummen.',
        'ar': '{1} مجموعة بيانات، {2} في المجموع، مخزَّنة مرة واحدة في R2، لكلٍّ منها مجاميع التحقق الخاصة بها.'}),
    (r'The working of Part ([IVX]+), (.+) · Spirographs in Momentum Space', {
        'de': 'Die Rechnung zu Teil {1}, {T2} · ' + BASE['de'], 'ar': 'خطوات الحساب للجزء {1}، {T2} · ' + BASE['ar']}),
    (r'(Computing|Data log) · Spirographs in Momentum Space', {'de': '{T1} · ' + BASE['de'], 'ar': '{T1} · ' + BASE['ar']}),
    (r'(Computing|Data log)<span class="dot">\.</span>', {'de': '{T1}<span class="dot">.</span>', 'ar': '{T1}<span class="dot">.</span>'}),
    (r'<i>([IVX]+)</i>(.+)', {'de': '<i>{1}</i>{T2}', 'ar': '<i>{1}</i>{T2}'}),
]


def translate(en, lang, pool):
    """The translation of a new piece, or None. `pool` maps English -> translation for the pieces already translated."""
    if en in TEXT: return TEXT[en][lang]
    for rx, tpl in PATTERN:
        m = re.fullmatch(rx, en)
        if not m: continue
        out = tpl[lang]
        for i, g in enumerate(m.groups(), 1):
            if '{T%d}' % i in out:
                if g not in pool: break
                out = out.replace('{T%d}' % i, pool[g])
            out = out.replace('{%d}' % i, g)
        else:
            return out
    return None
