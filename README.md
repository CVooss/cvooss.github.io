# cvooss.github.io

Caroline Vooss's portfolio. Plain HTML, CSS, and a little JavaScript, served by GitHub Pages.

## How to edit
The HTML files are the site. Edit them directly:

| Page | File |
|---|---|
| Home | `index.html` |
| Work (all projects) | `work/index.html` |
| A project | `work/<project-name>/index.html` |
| About | `about/index.html` |
| Contact | `contact/index.html` |

Open a file in any text editor (or click the pencil icon on github.com), change the words **between** the `<` `>` tags, and save. Don't change the tags themselves.

Colors and fonts are all in `assets/css/style.css` (the `:root` block at the top).
Images go in `assets/img/<project>/`, videos in `assets/video/`, PDFs in `assets/docs/`.

The nav and footer are repeated on every page, so a change to them needs making on each page.

## Publish
Commit and push (GitHub Desktop: write a summary, click Commit, then Push origin). The site updates in a minute or two.

## Preview locally

    python3 -m http.server 8000

Then open http://localhost:8000.
