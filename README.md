# cvooss.github.io

Caroline Vooss's portfolio. Plain HTML, CSS, and a little JavaScript, served by GitHub Pages.

## Edit content
Project text, tags, and images live in `tools/build.py`. After editing, regenerate the pages:

    python3 tools/build.py

Images go in `assets/img/<project>/`. To show Resume buttons, add your resume PDF (without a phone number) as `assets/Caroline-Vooss-Resume.pdf` and rerun the command.

## Preview locally

    python3 -m http.server 8000

Then open http://localhost:8000.
