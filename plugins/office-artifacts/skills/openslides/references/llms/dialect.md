# The slide dialect

A slide is a `.tsx` file a person can read and write and a canvas can edit. It
is ordinary React, in a shape the editor understands.

```tsx
import { Slide, Text, Shape, Image, Group } from '@openslides/deck';
import { BarChart, Kpi } from '@openslides/components';
import { Spinner } from '../components/Spinner'; // the user's own component

export default function Q2Revenue() {
  return (
    <Slide id="q2-revenue" background="bg" transition={{ kind: 'morph', duration: 700 }}
           notes="Open with the number.">
      <Text id="title" role="title" x={128} y={96} w={1200} h={200}
            effects={[{ preset: 'letters-slam', stagger: 30 }]}>
        Q2 was our first quarter above <span color="accent">$180M</span>.
      </Text>
      <Kpi id="kpi-rev" x={128} y={420} w={640} h={360} value={184.6} unit="$M"
           label="Revenue" effects={[{ preset: 'count-up', delay: 400 }]} />
      <BarChart id="chart" x={880} y={420} w={912} h={480}
                data={[{ q: 'Q1', v: 139.8 }, { q: 'Q2', v: 184.6 }]} x-key="q" y-key="v" />
      <Shape id="rule" shape="rect" x={128} y={340} w={1664} h={6} fill="text"
             effects={[{ preset: 'wipe-right', delay: 900 }]} />
      <Spinner id="spinner" x={1500} y={80} w={320} h={320} speed={2} />
    </Slide>
  );
}
```

## The rules

1. **One default-exported function component** returning exactly one `<Slide>`.
   Helpers, constants and imports above it are allowed and kept verbatim.
2. **Every direct child of `<Slide>` (and of `<Group>`) has a literal `id`.**
   The editor addresses elements by id; the parser reports an element without one
   as a diagnostic and treats it as an island with a generated id kept only in
   memory.
3. **Known elements** — `Text`, `Shape`, `Image`, `Group`, and every component in
   the registry — are fully editable when their props are **literals**: numbers,
   strings, booleans, `null`, arrays and objects of literals, and theme-token
   strings. The canvas rewrites only the attribute it changed, in place, keeping
   the author's formatting, order and comments.
4. **Anything else is an island**: a prop that is an expression (`w={W * 2}`), a
   child that is `{items.map(...)}`, or a component not in the registry (the
   user's own). Islands render live. If `x`, `y`, `w`, `h` are literals the canvas
   can move and resize them; otherwise it shows them locked with a note "geometry
   is code". The editor never rewrites an island's contents.
5. **Text content** is the children of `<Text>`: plain text, `<b>`, `<i>`, `<u>`,
   `<a href>`, `<span color="…" source="…">`, and `<br/>`. Paragraphs are separate `<p>`
   children (`<p level={1}>` for list levels); a `<Text>` with bare text is one
   paragraph. Other markup inside `<Text>` makes the text an island.
6. **Style** is the `style={{ … }}` prop with literal values (camelCase CSS). The
   inspector edits it like any other literal prop. It is always an object: a
   string `style` is not CSS — on a registry component it is passed to the
   component as a prop (an old name some components used, e.g. WorldMap's
   `style="dots"`, now `mapStyle`), on anything else it is ignored with a
   warning.
7. **Effects and transitions** are literal props (`effects`, `transition`) using
   the presets in `types.ts`. Bespoke `@keyframes` are allowed in a `<style>`
   inside the slide; such a slide keeps them as an island.
8. **Order is z-order**: later children paint over earlier ones.
9. **The element's attributes are reserved**: `id`, `name`, `x`, `y`, `w`, `h`,
   `rotation`, `opacity`, `locked`, `hidden`, `frozen`, `style` and `effects`
   belong to the element on every tag, so a component never receives them as
   props, and no component declares a prop by one of those names
   (`packages/components/src/registry/reserved.ts`; the component validator
   fails a schema that does). A background's centre is `centerX`/`centerY`,
   a grid's turn is `angle`, a map's look is `mapStyle`.

## Surgical writeback

Every visual edit is a patch to the source at the range of the thing it
changed — one attribute value, one text span, one inserted or removed element —
built from the parser's ranges (`@babel/parser`, node `start`/`end`). Nothing is
re-printed. A person who fine-tunes a slide by hand can keep editing it on the
canvas and their code stays theirs. The same principle is why the .pptx engine
only rewrites the bytes it changed.

## Community components

A component someone else wrote, from the community index or the person's own
"Mine" shelf, is referenced by the hash of its source and always runs in a
sandboxed frame (`packages/components/SANDBOX.md`):

```tsx
import { Community } from '@openslides/components';

<Community id="aurora" src="community:AuroraRibbons@a15721b3fa516dea"
           x={0} y={0} w={1920} h={1080} ribbons={4} colorA="accent" />
```

- `src` is `community:<Name>@<hash>`: the component's name and the first 16
  hex digits (at least 8) of the SHA-256 of its `index.tsx`. It must be a
  literal string; anything else makes the element an island, with an error.
- Every other literal attribute is a prop, exactly as for a registry component,
  and the canvas edits it the same way.
- The source itself is not in the slide. The studio keeps it by hash in the
  browser's component store; a slide whose reference is not installed shows a
  placeholder saying so rather than fetching anything.

### Community components travel with the deck

The source is not in the slide, but it is in the deck. `deck.json` carries
every community component the slides use (decided 28 September 2026):

```jsonc
"community": {
  "AuroraRibbons@a15721b3fa516dea": {
    "name": "AuroraRibbons",
    "hash": "a15721b3fa516dea…",      // the full SHA-256 of `source`, hex
    "source": "import { useSlideTime } …",  // index.tsx
    "manifest": { "name": "AuroraRibbons", "motion": { … }, … }  // component.json
  }
}
```

- **Why deck.json, not an asset:** it is exactly what the community index
  holds for an entry, a contribution is capped at 48 KB of source, and the
  deck's other readers (the video CLI, the MCP server, the zip) already
  carry every field of deck.json through untouched. An asset would need a
  second file, a MIME type and an id for no gain.
- **Written on save** (`embedDeckCommunity`, packages/components
  `community/sources.ts`): the studio's zip gets exactly the sources the slides
  reference, from this page or the browser's store; entries no slide uses are
  dropped.
- **Checked on load** (`registerDeckCommunity`): the studio (a zip, the
  autosave), the presenter view and the render page recompute the SHA-256 of
  each `source`; it must equal `hash` and begin with the key's hash (the one
  the slides pinned), and `name` must match the key. A source that fails is
  refused, and its elements show "was not run" with the reason; nothing
  unverified ever runs. One that passes is registered for that page only (the
  browser's store is not written).
- **The video CLI** (`openslides-render`) refuses a deck folder whose slides
  use a community component that deck.json does not carry, or whose carried
  source does not match its hash, before it draws a frame.
- It still only ever runs in the sandboxed frame. Carrying the code changes
  where it comes from, not how it runs.

## Data bindings and cited numbers (1 Oct 2026)

A registry component's prop may draw from one of the deck's datasets
(`deck.json` → `data`, types.ts `Dataset`). The binding is an ordinary literal
object, so the canvas and the inspector edit it like any other prop:

```tsx
<BarChart id="rev" x={128} y={260} w={1200} h={600}
          data={{ $data: 'sales', x: 'quarter', y: ['apac', 'emea'], sort: { by: 'apac', dir: 'desc' }, top: 4, note: true }} />
<Kpi id="kpi" x={128} y={300} w={700} h={400} value={{ $data: 'sales', y: 'apac', pick: 'last' }} label="APAC" />
```

- `$data` names the dataset; `x` the label column; `y` the value column(s);
  `filter` (`{ column, op, value }`, ops `= != > >= < <= in contains`),
  `aggregate` (by `x`: `sum avg min max count first last`), `sort`, `top`,
  `map` (output field ← column, for Sankey links and item shapes) and `pick`
  (a single number) are a fixed vocabulary — nothing is evaluated.
- It is resolved when the slide is drawn (`resolveComponentProps`, src/data.ts),
  never written back: changing the data changes every bound chart. The props
  a binding implies (a chart's `xKey` and `series`, a table's `columns`, a
  race's `periods`, a Sankey's `nodes`) are filled in when the element does not
  set them. A binding to a dataset the deck does not carry draws a placeholder
  saying so.
- `note: true` writes "Source: <label> (<file>), retrieved <date>" under the
  element.

A number in text can say where it came from: `<span source="…">` (types.ts
`Run.source`), alone or with `color`:

```tsx
<Text id="t" …>APAC reached <span source="sales#apac@1">1,410</span> units.</Text>
```

The value is a dataset reference — `id`, `id#column`, `id#column@row` (the
column URI-encoded) — or a free-text citation ("Gartner, March 2026"). The
studio collects every slide's sources into a closing "Sources:" block of its
notes (`notesWithSources`).

## open-slide decks

A file that default-exports an array of page components (open-slide's format)
opens as a deck whose every page is one full-slide island: it renders and
presents exactly as written, and a page can be "adopted" into the dialect
element by element.

---

# Implementation notes (`src/tsx/`)

Refinements made while building the parser, patcher and printer. Where they
narrow a rule above, they are the rule.

## Ranges

Offsets in `Diagnostic` and the `SourceMap` are **JS string indices (UTF-16
code units)**, not bytes: what Babel, CodeMirror and `String.slice` all use.

## Reading (`parseSlide`, `parseSlideWithMap`)

- The default export may be a function declaration, an arrow, a `const`
  referenced by name, or wrapped in `memo(…)`/`forwardRef(…)`. The first
  `<Slide>` it contains is the slide; a second one is a warning.
- **Generated ids** are memory-only and deterministic: `~<tag>-<n>` for an
  element without a literal id (the n-th such tag in document order, so it
  survives attribute edits) and `~code-<hash>` for an expression child such as
  `{items.map(…)}` (hashed from its code, which the editor never rewrites).
- **Geometry of islands.** An island is movable only when `x`, `y`, `w` and `h`
  are all present and literal. Otherwise the parser gives it the whole stage
  and sets `locked: true`, and any geometry edit is refused ("geometry is code").
  A known element with literal props but a missing `w`/`h` gets 0 and a warning.
- A registry component's props are all its literal attributes except the base
  ones (`id name x y w h rotation opacity locked hidden style effects`);
  hyphenated names (`x-key`) are kept as written. A registry component with
  children is an island. An unknown component is `custom:<Tag>` (dotted tags as
  written, lowercase HTML tags too); `<style>` is an island with a zero box and
  no missing-id warning.
- Text: `<strong>`/`<em>` are read as `<b>`/`<i>`; `{'…'}` and backtick strings
  without expressions are text; `<br/>` is `"\n"` inside a run; `<p>` takes
  literal `level` and `bullet` (`none | disc | number`). Whitespace follows JSX
  exactly: runs of whitespace that contain a line break collapse, but a space
  on the same line is text (`<b> </b>` is one space). Adjacent runs with the
  same marks are merged.
- `<Slide duration={ms}>` is how long a video holds the slide (types.ts,
  `Slide.duration`; the timeline is in `src/timeline.ts`). It must be a
  positive number literal: anything else is ignored with a warning, and an
  expression is code. `slide.update` with `duration` writes it in place, and
  `duration: null` removes it.
- Attributes a known element does not use (e.g. `className` on `<Text>`) are
  kept in the source and reported as info; the model ignores them.
- `id` duplicates are an error; the duplicate gets a generated id.
- `<Community>` is always a component (`component: "Community"`), whether or
  not the host's registry lists it; its `src` must match
  `community:<Name>@<hex 8–64>` (`COMMUNITY_SRC_RE`) or the element is an
  island with an error diagnostic. Tests: `src/tsx/community.test.ts`.

## Writing (`patchSlide`, `patchSlideWithRanges`)

`patchSlide(source, op)` computes the new model with `apply` itself (so the
source always agrees with the canvas) and then writes the difference:

1. **Structure** (`element.add/delete/reorder/group/ungroup`) splices element
   texts as they are. An element alone on its lines moves as whole lines; the
   JSX comment lines (`{/* … */}`) directly above it are part of it and travel
   with it (move, group, delete). New elements go before `</Slide>` or before
   the element at `index`, indented like their siblings. Group wraps the members
   in `<Group id x y w h>` at the position of the topmost member, re-indented one
   level (template literals are never re-indented); ungroup unwraps in place.
2. **Attributes and text.** Each element is compared with the new model; only
   differing attribute values are rewritten, in their own form (`x="…"` stays a
   string while it can, `{…}` stays an expression, a bare `locked` stays bare).
   A missing attribute is added after the last one — on its own line when the
   tag's attributes are one per line. A removed attribute is cut with the
   whitespace before it. Text children are replaced keeping the author's layout
   (inline, or on their own lines at the same indentation); edge spaces that JSX
   would trim are written as `{' '}`.

Conventions it inherits from `apply`: group children are **relative to the
group**, so grouping, ungrouping and resizing a group rewrite the children's
`x`/`y` (and `w`/`h` when scaled); `element.update` with `props` replaces the
props (attributes absent from the new props are removed).

Imports for new elements are added to an existing `import { … }` from the same
module in that list's own style (`a, b` or `a,b`, one per line if it is), or as
a new line after the last import. CRLF files stay CRLF.

Refusals: an op that would rewrite code — an island's text or contents, a prop
whose value is an expression, the geometry of a code-geometry island, anything
on an expression island — throws `OpError` ("… is code"). Ops that do not touch
a slide's source (deck, theme, comments, slide order) return it unchanged.

`syncSlideSource(source, slide)` writes the attribute/text difference for a
model with the same element structure (for hosts that computed the model
themselves).

## Printing (`printSlide`)

Imports for what is used (`@openslides/deck`, then `@openslides/components`,
then `../components/<Name>` for `custom:<Name>`), a default-exported function
named after the slide id, attributes in the order id, name, role/shape/src/alt,
x y w h rotation, the rest, style, effects; one line while the tag fits in 100
columns, else one attribute per line. Single quotes, two-space indents.

## Adopt into dialect (`adoptIsland`, `canAdopt`)

On request only. Adoptable: a known element that is an island only for lack of
an id (an id is added); an absolutely positioned `<div|p|span|h1–h6>` with a
literal style and dialect text children → `<Text>` (fontSize, fontWeight,
color, textAlign, lineHeight, fontFamily become props; the rest stays in
`style`); a positioned `<img>` → `<Image>`; a positioned empty `<div>` with a
literal background → `<Shape>`.

## Source stamps (`stamp.ts`, editor only)

After Base44's visual-edit plugin: when the studio's canvas compiles an
island, `stampedIslandSource(source, map, id, slideId)` adds to every host JSX
element (lowercase tags; components are left alone) of the island's module —
helpers above the default export included:

- `data-os-src="<slide>:<from>-<to>"`: the element's range in the **slide's**
  source (the island module's offsets are mapped back through
  `islandSourceWithMap`);
- `data-os-dynamic`: an attribute (other than `key`) or a child is a
  non-literal expression;
- `data-os-item="<from>-<to>"`: for an element rendered inside `.map(…)` over
  a literal array (inline, or a `const` declared once), the range of the array
  entry it came from. A callback without an index parameter gains one
  (`__osI<n>`).

Only `LiveIsland` with `stamp` set compiles them, and only the canvas sets it:
present, thumbnails, the export renderer, the video CLI and publish never do.

`islandTextTarget(source, range, item)` says what the text of a stamped
element is: one JSX text node, one string literal (`{'…'}`), or — for
`{t}`, `{t.label}` or a destructured `{label}` inside a literal-array map —
that entry's string. Anything else is `{ editable: false }` ("This text is
computed in code", or "in several pieces"). `patchIslandText` rewrites just
that literal, in its own quotes; JSX text that cannot hold the new text
(`{ } < >`, entities, edge spaces) becomes a `{'…'}` string. The studio sends
the result as one `slide.source` op, so it is one undo step. Tests:
`src/tsx/stamp.test.ts`, `e2e/island-edit.studio.spec.ts`.

## Live compile (`compileModule`)

sucrase strips types and compiles JSX to `react/jsx-runtime`; import
specifiers are rewritten to URLs — bare ones from a module table
(`registerHostModules` / `islandModules`), relative ones by compiling the file
the host's `resolve` returns — and the module is imported from a blob URL.
Compile, resolve and evaluation errors come back as `{ ok: false, error }`
with file, line and column; nothing throws.

An island renders from `islandSource(source, map, id)`: the slide's own module
with the `<Slide>`'s children replaced by that one element, so its helpers,
constants and hooks stay in scope. In that module `@openslides/deck` is a small
shim (`DECK_ISLAND_SHIM`) whose `Slide` just renders children. `LiveIsland`
(`@openslides/deck/tsx/island`) wraps each island in its own error boundary and
shows compile and runtime errors inline.

## open-slide decks (`parseOpenSlideDeck`)

Each page becomes a slide whose generated source is itself dialect:

```tsx
import { Slide } from '@openslides/deck';
import { OpenSlidePage } from '@open-slide/core';
import * as deck from '../components/open-slide';

export default function CoverSlide() {
  return (
    <Slide id="cover" transition={{ kind: 'morph', duration: 1250 }}>
      <OpenSlidePage id="cover-page" x={0} y={0} w={1920} h={1080} module={deck} index={0} />
    </Slide>
  );
}
```

The host stores the original file at `components/open-slide.tsx` (the
specifier is an option) and maps `@open-slide/core` to `OPEN_SLIDE_CORE_SHIM`:
steps render revealed, `MorphElement` sets a view-transition name, and
`OpenSlidePage` sets the design's `--osd-*` variables. `design` maps to the
Theme (palette → bg/text/accent, with surface and muted mixed from them; type
scale hero/body, with title/subtitle/caption derived; radius); `meta.title` is
the deck title; the module or per-page `transition` becomes `morph` when it
morphs and `fade` otherwise; `notes[i]` become speaker notes.
