# Drive a deck from Claude Code or Codex

OpenSlides decks are folders: `deck.json` (theme, slide order, comments, narration, the community components the slides use) and one readable React file per slide, `slides/<id>.tsx`, in the slide dialect. In the studio, File → Save (⌘S) writes the folder as a `.openslides.zip`; unzip it anywhere.

Agent integrations — an MCP server over a deck folder, a Claude Code plugin and an AG-UI endpoint — ship separately as an add-on; everything below works without them.

## 1. Work the deck

- Edit `slides/*.tsx` in the dialect ([dialect.md](dialect.md)). Keep edits surgical: the editor never re-prints a file, and neither should you. Every direct child of `<Slide>` has a literal id; anything the dialect cannot read is an island the editor renders but never rewrites.
- `deck.json` holds the theme, the slide order, comments, narration and the community components the slides use; its changes follow the ops ([ops.md](ops.md)).
- Components: each one's props schema is in [../llms.txt](../llms.txt). Use theme tokens (`accent`, `text`, `muted`, … and `display`/`body`/`mono`) for colours and fonts.
- The studio's agent panel has a "Claude Code / Codex" menu that copies a ready prompt with the deck folder and the current selection.

## 2. Render and dub

A deck folder renders to MP4 on the same machine with `openslides-render` (packages/video; Node ≥ 22.18 and ffmpeg). Narration scripts (`narration.set`), translated slide text (`translations.set`) and video settings (`video.set`) are ops; the audio takes themselves are recorded or generated in the studio's Voice panel — never invent audio.

```text
openslides-render <deckFolder | --sample> [options]

Renders a deck to MP4, frame by frame, on this computer. Nothing is uploaded.

  --lang en[,ja]         language(s) to render; one MP4 each (default: the
                         deck's first video language, else en)
  --tracks               also write one MP4 with every language as an audio track
  -o, --out out.mp4      output file (several languages: out.<lang>.mp4)
  --engine playwright    frame capture with Playwright + ffmpeg (default)
  --engine hyperframes   render through Hyperframes (npx hyperframes); falls
                         back to playwright when it is not available
  --fps 30               frames per second (default: the deck's, else 30)
  --subtitles sidecar    burn | sidecar (.vtt next to the MP4) | none
  --width 1920 --height 1080
                         output size (default: the deck's size); one alone
                         keeps the deck's aspect ratio
  --slides 2-3           render part of the deck
  --url http://…         use a running studio instead of starting one (with
                         --engine hyperframes it renders only the deck that
                         studio already holds: a studio never loads a deck
                         from a framing page)
  --project <dir>        keep the generated Hyperframes project here
  --no-exact             skip the full repaint after every seek (on by default:
                         a frame's pixels never depend on the order frames are
                         drawn in; it costs about nothing, 0–7% measured)

OpenVidCut's exact render (motion clips drawn by screenshots of their stages):
  --openvidcut job.json  render one OpenVidCut project: {"project": {…} | "p.json",
                         "media": {"<id>": "file"}, "height": 1080, "fps": 30}
  --serve                run as the local helper OpenVidCut's Export finds on
                         http://127.0.0.1:8911 (loopback only; nothing leaves
                         this computer)
  --port 8911            the helper's port
  --app <url|folder>     a running OpenVidCut, or its built app (dist/); default:
                         start its dev server from the sibling openvidcut checkout
  --origin <url>         another web origin the helper answers (repeatable)
  --frames <dir>         also write every composited frame as a PNG

Batch (one video per row):
  --data rows.csv|json   fill {{field}} placeholders in the deck from each row
  -o "out/{name}.mp4"    {field} is the row's value, {index} its number
  --ops ops.json         ops (the edit vocabulary) applied to every row; a row
                         may add its own in a "$ops" column/key

  --quiet                no progress
```
