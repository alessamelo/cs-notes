# CS Notes

Personal Computer Science course notes, organised as a small static website: one landing page per
course, notes grouped into units, and a shared design built for long technical reading.

Open `index.html` in a browser, or serve the folder locally:

```bash
python3 -m http.server 8000   # then visit http://localhost:8000
```

## Courses

| Area | Courses |
|------|---------|
| Artificial Intelligence and Intelligent Systems | Artificial Intelligence, Intelligent Agents |
| Machine Learning and Language Technologies | Machine Learning, Neural Networks, Natural Language Processing |
| Mathematical and Optimization Methods | Optimization Methods |
| Computer Systems and Networks | Computer Architecture, Computer Networks |
| Programming, Software and Web Development | Introduction to Programming, Advanced Programming (C++), Software Engineering, Web Applications, Mobile Application Development, Databases |
| Research and Scientific Communication | Scientific Communication |

## Repository layout

```
index.html                 home page (generated)
style.css                  the only shared stylesheet (design tokens, layout, components)
assets/icon.png            site icon
assets/js/site.js          small enhancements: theme toggle, table-of-contents highlight, copy buttons
tools/site_data.py         manifest: areas, courses, units, page titles and descriptions, references
tools/build.py             wraps every note in the shared template and regenerates course/home pages
<Course>/index.html        course landing page (generated)
<Course>/Notes|Unit_XX/    note pages
Web_Applications/Tools/HTML/  standalone interactive HTML reference (kept as is)
```

## Writing or editing a note

Every note keeps its content inside `<article class="article"> … </article>`. Everything around it
(head, breadcrumb, page header, table of contents, previous/next links, footer) is generated.

1. Edit the content inside the `<article>` of an existing page, or create a new file with this minimal
   skeleton:

   ```html
   <!DOCTYPE html>
   <html lang="en"><head><meta charset="UTF-8"><title>Draft</title></head><body>
   <article class="article" data-math="tex">
     <h2 id="intro">1. Introduction</h2>
     <p>…</p>
   </article>
   </body></html>
   ```

   Add `data-math="tex"` when the page uses LaTeX (`\( … \)` inline, `\[ … \]` display); MathJax is then
   loaded for that page only.

2. Register the page in `tools/site_data.py` (file, title, one-line description and kind:
   `theory`, `practice`, `exercise` or `reference`).
3. Run `python3 tools/build.py` (requires `beautifulsoup4`). The script is idempotent.

### Content components

| Class | Use |
|-------|-----|
| `div.definition` | formal definitions |
| `div.note-box` | side notes, notation remarks |
| `div.important` | key ideas |
| `div.warning` | common mistakes, caveats, theory vs. practice |
| `div.example` | worked examples |
| `div.exercise` + `<details>` | exercises with hidden solutions |
| `div.formula` | displayed equations |
| `pre > code.language-python` (or `cpp`, `bash`, …) | code blocks with a language label |
| `div.flow` with `div.entity` and `span.arrow` | pipelines and flows |
| `div.stack` | layered diagrams (protocol stacks, architectures) |
| `div.timeline` | chronologies |
| `section.references` | references at the end of a note |

Add `data-label="…"` to a callout to print a small heading, e.g.
`<div class="warning" data-label="Common mistake">`.

## Design

The palette keeps the original cozy theme (warm paper background, bark-brown borders, blossom pink,
meadow mint, honey and lavender accents) with contrast-checked text colours, a dark theme that follows
the system setting (with a manual toggle), Baloo 2 for headings, Nunito for body text and JetBrains Mono
for code. Body text is limited to about 74 characters per line; tables, code and diagrams can use the full
card width and scroll horizontally on small screens.
