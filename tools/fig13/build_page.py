"""Fig. 13: the page's lecture note. Since 12 December 2026 this only hands over to tools/fig13/story_build.py.

Until 12 December 2026 this script joined five sources (tools/fig13/fig13_note.html, butterfly-dashboard.html's note with
tools/fig13/butterfly_note.html, flower-hunt.html's note, tools/fig13/catch_note_body.html, tools/fig13/organiser/part5.html) into the
article of public/simulations/momentum-spirographs.html, in 53 sections and five Parts. The article is now the rewritten story,
21 chapters and appendices A to C, built from notes/fig13/readability/chapters/*.md by story_build.py; the chapters are its only source.
The old article can be read at commit d453a15. The five sources stay in the repository: the catch note body is still the body of
butterfly-catch.html, and the others are the notes of their own pages.

    python3 tools/fig13/build_page.py          # = python3 tools/fig13/story_build.py
    python3 tools/fig13/build_page.py --check  # = python3 tools/fig13/story_build.py --check
"""
import pathlib, runpy, sys

sys.argv[0] = str(pathlib.Path(__file__).with_name('story_build.py'))
runpy.run_path(sys.argv[0], run_name='__main__')
