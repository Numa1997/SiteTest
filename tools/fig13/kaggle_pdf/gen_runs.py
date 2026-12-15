"""Write runs.tex for the Fig. 13 Kaggle computation document: a register of all jobs and one card per job, read from the JOBS tables of
the six record notebooks (jobs.py). Reads files only; nothing is run."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jobs

HERE = os.path.dirname(os.path.abspath(__file__))


def tex(s):
    s = str(s or '')
    for a, b in (('\\', '\\textbackslash{}'), ('_', '\\_'), ('&', '\\&'), ('#', '\\#'), ('%', '\\%'), ('$', '\\$'), ('~', '\\textasciitilde{}'),
                 ('^', '\\textasciicircum{}'), ('{', '\\{'), ('}', '\\}')):
        s = s.replace(a, b)
    return s.replace('\\textbackslash\\{\\}', '\\textbackslash{}')


def path(s):
    """a path or name that may break after a slash or an underscore"""
    t = tex(s).replace('/', '/\\allowbreak{}').replace('\\_', '\\_\\allowbreak{}').replace('.', '.\\allowbreak{}').replace('-', '-\\allowbreak{}')
    if len(s) == 64 and all(c in '0123456789abcdef' for c in s):
        t = '\\allowbreak{}'.join(s[i:i + 16] for i in range(0, 64, 16))
    return '\\code{' + t + '}'


def mach(m):
    return {'GPU T4 x2': 'two Tesla T4', 'CPU': 'processor only'}.get(m, m)


FIELDS = [('What', 'what', tex), ('Script', 'script', path), ('Commit', 'commit', path), ('Setting line', 'set_line', path),
          ('Machine', 'machine', lambda v: tex(mach(v))), ('Wall time', 'wall', tex), ('Earlier notebook', 'old', tex),
          ('Needs first', 'needs', tex), ('Output in R2', 'r2', path), ('Pinned copy', 'path', path), ('SHA-256 of the pin', 'sha256', path)]

out = []
N = jobs.load()
out.append('\\chapter{The register: every job on one table}\\label{ch:register}')
out.append('Thirty-five jobs in six record notebooks. The wall time is what the run reported (a tilde marks a time taken from the project\'s '
           'audit, a blank a run that was not timed). The next chapter gives one card per job.\n')
out.append('\\begin{small}\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{0.10\\linewidth}>{\\raggedright\\arraybackslash}p{0.44\\linewidth}'
           '>{\\raggedright\\arraybackslash}p{0.20\\linewidth}>{\\raggedright\\arraybackslash}p{0.14\\linewidth}@{}}\\toprule')
out.append('Run & What & Machine, wall & Commit\\\\\\midrule\\endhead')
for nb in N:
    out.append('\\multicolumn{4}{@{}l}{\\textbf{%s}}\\\\[1pt]' % tex(nb['title']))
    for j in nb['jobs']:
        out.append('%s & %s & %s, %s & \\code{%s}\\\\' % (tex(j['name']), tex(j['what']), tex(mach(j['machine'])), tex(j['wall']) or 'not timed', tex(j['commit'])))
    out.append('\\addlinespace')
out.append('\\bottomrule\\end{longtable}\\end{small}\n')

out.append('\\chapter{One card per job}\\label{ch:cards}')
out.append('Each card is read from the job\'s row in its record notebook. \\emph{Commit} is the git commit that holds the code that ran; '
           '\\emph{Pinned copy} is the copy of that script kept in the repository, with its SHA-256. To repeat a job, open its record notebook on Kaggle, '
           'set \\code{JOB} to the job\'s name and run it on a pair of Tesla T4 cards (chapter~\\ref{ch:repeat}).\n')
for nb in N:
    out.append('\\section{%s}' % tex(nb['title']))
    out.append('Kaggle: \\code{https://www.kaggle.com/code/numakoudsie/%s} (private to the owner). Repository folder: \\code{tools/kaggle/figures/fig-13/%s/}.\n' % (
        tex(nb['kaggle']).replace('\\_', '\\_'), tex(nb['slug'])))
    for j in nb['jobs']:
        out.append('\\subsection*{%s}' % tex(j['name']))
        out.append('\\begin{center}\\small\\begin{tabular}{@{}>{\\raggedright\\arraybackslash}p{0.22\\linewidth}>{\\raggedright\\arraybackslash}p{0.73\\linewidth}@{}}\\toprule')
        for label, key, f in FIELDS:
            v = j.get(key)
            if v:
                out.append('%s & %s\\\\' % (label, f(v)))
        out.append('\\bottomrule\\end{tabular}\\end{center}\n')
open(os.path.join(HERE, 'runs.tex'), 'w').write('\n'.join(out) + '\n')
print('runs.tex:', sum(len(n['jobs']) for n in N), 'jobs')
