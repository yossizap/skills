# Ops

Every change to a deck is an op: a JSON object `{"op": "<name>", …}`. The studio's canvas, its agent panel and the MCP server's `apply_ops` all apply the same 31 ops through `apply` (packages/deck/src/apply.ts), and a slide's TSX is patched surgically: only the attribute or text an op changed is rewritten. An op that cannot be expressed that way (it would rewrite code) is refused and changes nothing.

## `element.add`

Add an element to a slide (at `index` in z-order; default on top).

Required: `slide`, `element`.

```json
{"type":"object","properties":{"op":{"const":"element.add"},"slide":{"type":"string","description":"Slide id"},"element":{"description":"A slide element. `type` selects the variant.","oneOf":[{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"type":{"const":"text"},"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"},"name":{"type":"string"},"opacity":{"type":"number","description":"0..1"},"locked":{"type":"boolean"},"hidden":{"type":"boolean"},"style":{"type":"object","description":"Literal CSS properties, camelCase","additionalProperties":{"type":["string","number"]}},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}},"role":{"type":"string","enum":["hero","title","subtitle","body","caption","label"]},"paragraphs":{"type":"array","items":{"type":"object","properties":{"runs":{"type":"array","items":{"type":"object","properties":{"text":{"type":"string"},"bold":{"type":"boolean"},"italic":{"type":"boolean"},"underline":{"type":"boolean"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"link":{"type":"string"},"source":{"type":"string","description":"Where the number in this run came from: \"<dataset>#<column>@<row>\" (see list_data) or a free-text citation"}},"required":["text"],"additionalProperties":false}},"level":{"type":"integer","description":"List level; 0 = none"},"bullet":{"type":"string","enum":["none","disc","number"]}},"required":["runs"],"additionalProperties":false}},"font":{"type":"string","description":"Font token (\"display\", \"body\", \"mono\") or a CSS stack"},"size":{"type":"number","description":"px; defaults to the theme size for the role"},"weight":{"type":"number"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"align":{"type":"string","enum":["left","center","right","justify"]},"valign":{"type":"string","enum":["top","middle","bottom"]},"lineHeight":{"type":"number"},"letterSpacing":{"type":"number","description":"em"},"fit":{"type":"string","enum":["fixed","grow","shrink"],"description":"'fixed' keeps the box (overflow is refused), 'grow' grows it, 'shrink' shrinks the text"}},"required":["id","type","x","y","w","h","paragraphs"],"additionalProperties":false},{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"type":{"const":"shape"},"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"},"name":{"type":"string"},"opacity":{"type":"number","description":"0..1"},"locked":{"type":"boolean"},"hidden":{"type":"boolean"},"style":{"type":"object","description":"Literal CSS properties, camelCase","additionalProperties":{"type":["string","number"]}},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}},"shape":{"type":"string","enum":["rect","ellipse","line","arrow","triangle","diamond","star","blob"]},"fill":{"type":"string","description":"Token, CSS colour or gradient"},"stroke":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"strokeWidth":{"type":"number"},"radius":{"type":"number"},"text":{"type":"array","items":{"type":"object","properties":{"runs":{"type":"array","items":{"type":"object","properties":{"text":{"type":"string"},"bold":{"type":"boolean"},"italic":{"type":"boolean"},"underline":{"type":"boolean"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"link":{"type":"string"},"source":{"type":"string","description":"Where the number in this run came from: \"<dataset>#<column>@<row>\" (see list_data) or a free-text citation"}},"required":["text"],"additionalProperties":false}},"level":{"type":"integer","description":"List level; 0 = none"},"bullet":{"type":"string","enum":["none","disc","number"]}},"required":["runs"],"additionalProperties":false}}},"required":["id","type","x","y","w","h","shape"],"additionalProperties":false},{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"type":{"const":"image"},"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"},"name":{"type":"string"},"opacity":{"type":"number","description":"0..1"},"locked":{"type":"boolean"},"hidden":{"type":"boolean"},"style":{"type":"object","description":"Literal CSS properties, camelCase","additionalProperties":{"type":["string","number"]}},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}},"src":{"type":"string","description":"\"asset:<name>\" or a URL"},"alt":{"type":"string"},"fit":{"type":"string","enum":["cover","contain"]},"focal":{"type":"object","properties":{"x":{"type":"number"},"y":{"type":"number"}},"required":["x","y"],"additionalProperties":false}},"required":["id","type","x","y","w","h","src","alt"],"additionalProperties":false},{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"type":{"const":"component"},"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"},"name":{"type":"string"},"opacity":{"type":"number","description":"0..1"},"locked":{"type":"boolean"},"hidden":{"type":"boolean"},"style":{"type":"object","description":"Literal CSS properties, camelCase","additionalProperties":{"type":["string","number"]}},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}},"component":{"type":"string","description":"Registry name (see list_components), or \"custom:<Name>\""},"props":{"type":"object","description":"The component's props, as JSON (see list_components for each schema)"}},"required":["id","type","x","y","w","h","component","props"],"additionalProperties":false},{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"type":{"const":"group"},"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"},"name":{"type":"string"},"opacity":{"type":"number","description":"0..1"},"locked":{"type":"boolean"},"hidden":{"type":"boolean"},"style":{"type":"object","description":"Literal CSS properties, camelCase","additionalProperties":{"type":["string","number"]}},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}},"children":{"type":"array","items":{"type":"object","description":"An element (same shape as this one)"}}},"required":["id","type","x","y","w","h","children"],"additionalProperties":false}]},"index":{"type":"integer","description":"0-based position"}},"required":["op","slide","element"],"additionalProperties":false}
```

## `element.update`

Change an element's properties (not its id or type). Text overflow is refused with the word budget.

Required: `slide`, `id`, `set`.

```json
{"type":"object","properties":{"op":{"const":"element.update"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"set":{"type":"object","properties":{"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"},"name":{"type":"string"},"opacity":{"type":"number","description":"0..1"},"locked":{"type":"boolean"},"hidden":{"type":"boolean"},"style":{"type":"object","description":"Literal CSS properties, camelCase","additionalProperties":{"type":["string","number"]}},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}},"role":{"type":"string","enum":["hero","title","subtitle","body","caption","label"]},"paragraphs":{"type":"array","items":{"type":"object","properties":{"runs":{"type":"array","items":{"type":"object","properties":{"text":{"type":"string"},"bold":{"type":"boolean"},"italic":{"type":"boolean"},"underline":{"type":"boolean"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"link":{"type":"string"},"source":{"type":"string","description":"Where the number in this run came from: \"<dataset>#<column>@<row>\" (see list_data) or a free-text citation"}},"required":["text"],"additionalProperties":false}},"level":{"type":"integer","description":"List level; 0 = none"},"bullet":{"type":"string","enum":["none","disc","number"]}},"required":["runs"],"additionalProperties":false}},"font":{"type":"string","description":"Font token (\"display\", \"body\", \"mono\") or a CSS stack"},"size":{"type":"number","description":"px; defaults to the theme size for the role"},"weight":{"type":"number"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"align":{"type":"string","enum":["left","center","right","justify"]},"valign":{"type":"string","enum":["top","middle","bottom"]},"lineHeight":{"type":"number"},"letterSpacing":{"type":"number","description":"em"},"fit":{"type":"string","enum":["cover","contain"]},"shape":{"type":"string","enum":["rect","ellipse","line","arrow","triangle","diamond","star","blob"]},"fill":{"type":"string","description":"Token, CSS colour or gradient"},"stroke":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"strokeWidth":{"type":"number"},"radius":{"type":"number"},"text":{"type":"array","items":{"type":"object","properties":{"runs":{"type":"array","items":{"type":"object","properties":{"text":{"type":"string"},"bold":{"type":"boolean"},"italic":{"type":"boolean"},"underline":{"type":"boolean"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"link":{"type":"string"},"source":{"type":"string","description":"Where the number in this run came from: \"<dataset>#<column>@<row>\" (see list_data) or a free-text citation"}},"required":["text"],"additionalProperties":false}},"level":{"type":"integer","description":"List level; 0 = none"},"bullet":{"type":"string","enum":["none","disc","number"]}},"required":["runs"],"additionalProperties":false}},"src":{"type":"string","description":"\"asset:<name>\" or a URL"},"alt":{"type":"string"},"focal":{"type":"object","properties":{"x":{"type":"number"},"y":{"type":"number"}},"required":["x","y"],"additionalProperties":false},"component":{"type":"string","description":"Registry name (see list_components), or \"custom:<Name>\""},"props":{"type":"object","description":"The component's props, as JSON (see list_components for each schema)"}},"required":[],"additionalProperties":false,"description":"Only the properties to change"}},"required":["op","slide","id","set"],"additionalProperties":false}
```

## `element.move`

Move and/or resize an element: give only the box fields that change.

Required: `slide`, `id`, `box`.

```json
{"type":"object","properties":{"op":{"const":"element.move"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"box":{"type":"object","properties":{"x":{"type":"number","description":"Left, in stage pixels"},"y":{"type":"number","description":"Top, in stage pixels"},"w":{"type":"number","description":"Width, in stage pixels"},"h":{"type":"number","description":"Height, in stage pixels"},"rotation":{"type":"number","description":"Degrees"}},"required":[],"additionalProperties":false,"description":"x, y, w, h, rotation — any subset"}},"required":["op","slide","id","box"],"additionalProperties":false}
```

## `element.delete`

Delete an element.

Required: `slide`, `id`.

```json
{"type":"object","properties":{"op":{"const":"element.delete"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"}},"required":["op","slide","id"],"additionalProperties":false}
```

## `element.reorder`

Move an element in z-order (later paints over earlier).

Required: `slide`, `id`, `index`.

```json
{"type":"object","properties":{"op":{"const":"element.reorder"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"index":{"type":"integer","description":"0-based position"}},"required":["op","slide","id","index"],"additionalProperties":false}
```

## `element.group`

Group elements under a new group id.

Required: `slide`, `ids`, `groupId`.

```json
{"type":"object","properties":{"op":{"const":"element.group"},"slide":{"type":"string","description":"Slide id"},"ids":{"type":"array","items":{"type":"string"}},"groupId":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"}},"required":["op","slide","ids","groupId"],"additionalProperties":false}
```

## `element.ungroup`

Dissolve a group, keeping its children.

Required: `slide`, `id`.

```json
{"type":"object","properties":{"op":{"const":"element.ungroup"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"}},"required":["op","slide","id"],"additionalProperties":false}
```

## `text.set`

Replace a text element's content: an array of plain strings (one per paragraph) or rich paragraphs. Refused with a word budget when it will not fit the box.

Required: `slide`, `id`, `paragraphs`.

```json
{"type":"object","properties":{"op":{"const":"text.set"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"paragraphs":{"anyOf":[{"type":"array","items":{"type":"string"}},{"type":"array","items":{"type":"object","properties":{"runs":{"type":"array","items":{"type":"object","properties":{"text":{"type":"string"},"bold":{"type":"boolean"},"italic":{"type":"boolean"},"underline":{"type":"boolean"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"link":{"type":"string"},"source":{"type":"string","description":"Where the number in this run came from: \"<dataset>#<column>@<row>\" (see list_data) or a free-text citation"}},"required":["text"],"additionalProperties":false}},"level":{"type":"integer","description":"List level; 0 = none"},"bullet":{"type":"string","enum":["none","disc","number"]}},"required":["runs"],"additionalProperties":false}}],"description":"One entry per paragraph"}},"required":["op","slide","id","paragraphs"],"additionalProperties":false}
```

## `effects.set`

Replace an element's effects (entrance, text, number, emphasis, image).

Required: `slide`, `id`, `effects`.

```json
{"type":"object","properties":{"op":{"const":"effects.set"},"slide":{"type":"string","description":"Slide id"},"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"effects":{"type":"array","items":{"type":"object","properties":{"preset":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]},"trigger":{"type":"string","enum":["enter","click","with-previous","after-previous"]},"delay":{"type":"number","description":"ms"},"duration":{"type":"number","description":"ms"},"easing":{"type":"string","description":"CSS easing"},"stagger":{"type":"number","description":"ms, per letter/word/line for text presets and per item for a list, grid or chart"},"staggerFrom":{"type":"string","enum":["first","last","center","edges","random"],"description":"Where a cascade starts. Omit for plain reading order. first/last: a diagonal wave from the top-left/bottom-right item across the grid the items sit on; center: from the middle out (a bento grid, an icon wall, a hero word); edges: from the outside in; random: a shuffled order, the same on every render"},"loop":{"type":"boolean"}},"required":["preset"],"additionalProperties":false}}},"required":["op","slide","id","effects"],"additionalProperties":false}
```

## `slide.add`

Add a new slide with the given id (optionally from a template).

Required: `slide`.

```json
{"type":"object","properties":{"op":{"const":"slide.add"},"slide":{"type":"string","description":"New slide id"},"index":{"type":"integer","description":"0-based position"},"template":{"type":"string"},"title":{"type":"string"}},"required":["op","slide"],"additionalProperties":false}
```

## `slide.duplicate`

Duplicate a slide under a new id.

Required: `slide`, `newId`.

```json
{"type":"object","properties":{"op":{"const":"slide.duplicate"},"slide":{"type":"string","description":"Slide id"},"newId":{"type":"string"},"index":{"type":"integer","description":"0-based position"}},"required":["op","slide","newId"],"additionalProperties":false}
```

## `slide.delete`

Delete a slide.

Required: `slide`.

```json
{"type":"object","properties":{"op":{"const":"slide.delete"},"slide":{"type":"string","description":"Slide id"}},"required":["op","slide"],"additionalProperties":false}
```

## `slide.move`

Move a slide in the deck order.

Required: `slide`, `index`.

```json
{"type":"object","properties":{"op":{"const":"slide.move"},"slide":{"type":"string","description":"Slide id"},"index":{"type":"integer","description":"0-based position"}},"required":["op","slide","index"],"additionalProperties":false}
```

## `slide.update`

Set a slide's background, transition, speaker notes, title, or how long it holds in a video.

Required: `slide`, `set`.

```json
{"type":"object","properties":{"op":{"const":"slide.update"},"slide":{"type":"string","description":"Slide id"},"set":{"type":"object","properties":{"background":{"type":"string","description":"Token, colour, gradient or \"asset:...\""},"transition":{"type":"object","properties":{"kind":{"type":"string","enum":["cut","fade","push","slide-over","zoom","flip","morph"]},"duration":{"type":"number","description":"ms"},"after":{"type":"number","description":"Arrive by itself: ms after the slide before this one appeared (once its click steps are done); a click still advances sooner. Omit to wait for the presenter."}},"required":["kind"],"additionalProperties":false},"notes":{"type":"string"},"title":{"type":"string"},"duration":{"type":["number","null"],"description":"ms the slide holds in a video; null clears it (then narration, effects or the time to read its text decide)"}},"required":[],"additionalProperties":false}},"required":["op","slide","set"],"additionalProperties":false}
```

## `slide.source`

Replace a slide's whole TSX source (the dialect). Prefer the element ops; use this only for what they cannot express.

Required: `slide`, `source`.

```json
{"type":"object","properties":{"op":{"const":"slide.source"},"slide":{"type":"string","description":"Slide id"},"source":{"type":"string","description":"The complete .tsx file"}},"required":["op","slide","source"],"additionalProperties":false}
```

## `theme.set`

Change theme tokens (merged into the current theme).

Required: `theme`.

```json
{"type":"object","properties":{"op":{"const":"theme.set"},"theme":{"type":"object","properties":{"name":{"type":"string"},"colors":{"type":"object","additionalProperties":{"type":"string"}},"fonts":{"type":"object","additionalProperties":{"type":"string"}},"type":{"type":"object","additionalProperties":{"type":"number"}},"radius":{"type":"number"},"space":{"type":"number"},"motion":{"type":"object","additionalProperties":{"type":"string","enum":["fade","rise","drop","slide-left","slide-right","pop","scale","blur-in","wipe-right","wipe-left","wipe-up","wipe-down","clip-circle","flip","fly-in","typewriter","words","lines","letters-slam","letters-pop","highlight","underline-draw","count-up","grow","draw","pulse","shake","glow","float","drift","blink","ken-burns","parallax"]}},"motionStyle":{"type":"object","properties":{"personality":{"type":"string","enum":["premium","playful","corporate","energetic","calm"]},"durationScale":{"type":"number","description":"Multiplies every default duration"},"easing":{"type":"string","description":"CSS easing replacing the personality’s entrance curve"}},"required":["personality"],"additionalProperties":false}},"required":[],"additionalProperties":false}},"required":["op","theme"],"additionalProperties":false}
```

## `deck.title`

Set the deck's title.

Required: `title`.

```json
{"type":"object","properties":{"op":{"const":"deck.title"},"title":{"type":"string"}},"required":["op","title"],"additionalProperties":false}
```

## `deck.instructions`

Set the deck's standing instructions to the agent (sent with every turn). Change them only when the user asks you to. null or an empty string clears them.

Required: `instructions`.

```json
{"type":"object","properties":{"op":{"const":"deck.instructions"},"instructions":{"type":["string","null"],"description":"The whole text; it replaces what is there"}},"required":["op","instructions"],"additionalProperties":false}
```

## `narration.set`

Set a slide's voiceover: the script per language (the original language defaults to the speaker notes) and its takes. It REPLACES the slide's whole narration: to change a script, send the existing takes back unchanged (a take whose text no longer matches its script is shown as stale). null removes it.

Required: `slide`, `narration`.

```json
{"type":"object","properties":{"op":{"const":"narration.set"},"slide":{"type":"string","description":"Slide id"},"narration":{"type":["object","null"],"properties":{"script":{"type":"object","additionalProperties":{"type":"string"},"description":"Script by BCP 47 language, e.g. {\"en\": \"…\", \"ja\": \"…\"}"},"takes":{"type":"object","description":"Takes by language. Made by the voice panel (recording or text-to-speech); copy existing ones through unchanged, never invent audio.","additionalProperties":{"type":"object","properties":{"audio":{"type":"string","description":"\"asset:<id>\" of the recording"},"duration":{"type":"number","description":"ms"},"source":{"type":"string","enum":["mic","tts","dub"]},"voice":{"type":"string","description":"\"provider:voice\""},"text":{"type":"string","description":"The script this take reads"},"cues":{"type":"array","items":{"type":"object","properties":{"start":{"type":"number","description":"ms"},"end":{"type":"number","description":"ms"},"text":{"type":"string"}},"required":["start","end","text"],"additionalProperties":false}}},"required":["audio","duration","source","text"],"additionalProperties":false}}}}},"required":["op","slide","narration"],"additionalProperties":false}
```

## `interactions.set`

Replace a slide's recorded presenter input (what a video replays). null removes it.

Required: `slide`, `events`.

```json
{"type":"object","properties":{"op":{"const":"interactions.set"},"slide":{"type":"string","description":"Slide id"},"events":{"type":["array","null"],"items":{"type":"object","properties":{"t":{"type":"number","description":"ms since the slide entered"},"element":{"type":"string","description":"Element id"},"key":{"type":"string","description":"State key"},"value":{}},"required":["t","element","key","value"],"additionalProperties":false}}},"required":["op","slide","events"],"additionalProperties":false}
```

## `video.set`

Video settings: frame rate, hold after each slide, languages to render, subtitles, voices, and whether to translate slide text.

Required: `video`.

```json
{"type":"object","properties":{"op":{"const":"video.set"},"video":{"type":"object","properties":{"fps":{"type":"number","description":"1–120, default 30"},"hold":{"type":"number","description":"ms after narration or effects end, default 800"},"languages":{"type":"array","items":{"type":"string","description":"BCP 47"},"description":"First is the original"},"subtitles":{"type":"string","enum":["burn","sidecar","none"]},"voices":{"type":"object","additionalProperties":{"type":"string"},"description":"provider:voice per language"},"translateSlides":{"type":"boolean"}},"required":[],"additionalProperties":false}},"required":["op","video"],"additionalProperties":false}
```

## `music.set`

The music under the video: how loud, how far it drops under the narration, fades, where in the track the video starts, and whether slides change on the beat. Merges into the track the person added (only they can add a file); null removes it. Before snap, read the track's beats confidence in get_deck: below 0.5 the music has no steady beat to cut on.

Required: `music`.

```json
{"type":"object","properties":{"op":{"const":"music.set"},"music":{"type":["object","null"],"properties":{"level":{"type":"number","description":"LUFS the music plays at on its own, −60 to 0; default −16"},"duck":{"type":"number","description":"dB it drops while narration plays, −60 to 0; default −12"},"offset":{"type":"number","description":"ms into the track where the video starts"},"fadeIn":{"type":"number","description":"ms, default 500"},"fadeOut":{"type":"number","description":"ms, default 2000"},"loop":{"type":"boolean"},"snap":{"type":"string","enum":["beat","bar"],"description":"Change slides on the next beat or bar of the music (video and autoplay); omit for their own timing"}}}},"required":["op","music"],"additionalProperties":false}
```

## `translations.set`

Set one language's translated slide text: an overlay of paragraphs by slide id and element id (text elements and shapes with text). The slides' own text stays the original and is never changed; a video in that language, and the studio's language preview, show the overlay. It REPLACES the language's whole overlay: send every translated element each time. null removes the language.

Required: `lang`, `texts`.

```json
{"type":"object","properties":{"op":{"const":"translations.set"},"lang":{"type":"string","description":"BCP 47 language, e.g. \"de\""},"texts":{"type":["object","null"],"description":"Slide id → element id → paragraphs in that language","additionalProperties":{"type":"object","additionalProperties":{"type":"array","items":{"type":"object","properties":{"runs":{"type":"array","items":{"type":"object","properties":{"text":{"type":"string"},"bold":{"type":"boolean"},"italic":{"type":"boolean"},"underline":{"type":"boolean"},"color":{"type":"string","description":"Theme colour token (\"accent\", \"text\", \"muted\", \"surface\", \"bg\") or a CSS colour"},"link":{"type":"string"},"source":{"type":"string","description":"Where the number in this run came from: \"<dataset>#<column>@<row>\" (see list_data) or a free-text citation"}},"required":["text"],"additionalProperties":false}},"level":{"type":"integer","description":"List level; 0 = none"},"bullet":{"type":"string","enum":["none","disc","number"]}},"required":["runs"],"additionalProperties":false}}}}},"required":["op","lang","texts"],"additionalProperties":false}
```

## `plan.set`

Replace the deck's plan (its storyboard: one card per slide, in order — role, message, content, the registry components it uses, motion, notes). It REPLACES the whole plan: send every card, copying each card's slideId and built through unchanged. null removes the plan. Never changes a slide.

Required: `plan`.

```json
{"type":"object","properties":{"op":{"const":"plan.set"},"plan":{"type":["object","null"],"properties":{"slides":{"type":"array","items":{"type":"object","properties":{"id":{"type":"string","description":"Short kebab-case id, unique in the plan: \"revenue\"."},"role":{"type":"string","enum":["title","agenda","section","statement","big-number","kpis","chart","quote","timeline","comparison","bullets","steps","closing"]},"message":{"type":"string","description":"The one thing this slide says, as the speaker would say it."},"content":{"type":"object","properties":{"title":{"type":"string","description":"The headline — a sentence where it can be one (≤ 110 characters)."},"emphasis":{"type":"string","description":"A phrase copied exactly from the title to set in the accent."},"eyebrow":{"type":"string","description":"A one-to-three word section label (≤ 32 characters)."},"body":{"type":"string","description":"One short supporting paragraph (≤ 300 characters)."},"points":{"type":"array","description":"agenda, bullets, steps, closing: 2–6 points.","items":{"type":"object","properties":{"title":{"type":"string","description":"Point."},"detail":{"type":"string","description":"One sentence."}},"required":["title"],"additionalProperties":false}},"stat":{"type":"object","properties":{"value":{"type":"number","description":"The number, without its unit: 184.6 for \"$184.6M\"."},"prefix":{"type":"string","description":"Before the number: \"$\"."},"suffix":{"type":"string","description":"After it: \"M\", \"%\", \" MW\"."},"decimals":{"type":"integer","description":"Decimal places shown."},"label":{"type":"string","description":"What it is (≤ 48 characters)."},"delta":{"type":"string","description":"Change, e.g. \"+32% on Q2 2025\"."}},"required":["value","label"],"additionalProperties":false,"description":"big-number: the number the slide is about."},"stats":{"type":"array","items":{"type":"object","properties":{"value":{"type":"number","description":"The number, without its unit: 184.6 for \"$184.6M\"."},"prefix":{"type":"string","description":"Before the number: \"$\"."},"suffix":{"type":"string","description":"After it: \"M\", \"%\", \" MW\"."},"decimals":{"type":"integer","description":"Decimal places shown."},"label":{"type":"string","description":"What it is (≤ 48 characters)."},"delta":{"type":"string","description":"Change, e.g. \"+32% on Q2 2025\"."}},"required":["value","label"],"additionalProperties":false},"description":"kpis: 2–4 numbers; big-number: up to 3 supporting numbers."},"chart":{"type":"object","description":"chart: 2–8 values.","properties":{"kind":{"type":"string","enum":["bar","line"]},"data":{"type":"array","items":{"type":"object","properties":{"label":{"type":"string","description":"Category or period."},"value":{"type":"number","description":"Its value."}},"required":["label","value"],"additionalProperties":false}},"prefix":{"type":"string","description":"Before each value."},"suffix":{"type":"string","description":"After each value."},"decimals":{"type":"integer"},"highlight":{"type":"string","description":"The label to feature."},"caption":{"type":"string","description":"Unit and source."}},"required":["kind","data"],"additionalProperties":false},"quote":{"type":"object","description":"quote: in their own words, without quotation marks.","properties":{"text":{"type":"string","description":"The quote."},"author":{"type":"string","description":"Who said it."},"role":{"type":"string","description":"Their role and organisation."}},"required":["text","author"],"additionalProperties":false},"timeline":{"type":"array","description":"timeline: 2–6 dated milestones.","items":{"type":"object","properties":{"when":{"type":"string","description":"Date or period."},"title":{"type":"string","description":"Milestone."},"detail":{"type":"string","description":"One sentence."}},"required":["when","title"],"additionalProperties":false}},"columns":{"type":"array","description":"comparison: 2 or 3 columns of 1–5 points.","items":{"type":"object","properties":{"title":{"type":"string","description":"Column head."},"tone":{"type":"string","enum":["good","bad","neutral","accent"]},"items":{"type":"array","items":{"type":"string"}}},"required":["title","items"],"additionalProperties":false}}},"required":["title"],"additionalProperties":false,"description":"What the slide shows; which fields apply depends on the role."},"components":{"type":"array","items":{"type":"object","properties":{"name":{"type":"string","description":"A registry component name, exactly as listed (\"BarChart\")."},"props":{"type":"object","description":"Its props as JSON, per the component's schema. Leave out what the card's content supplies (a chart's data, a number, a quote)."},"purpose":{"type":"string","description":"Why it is on the slide, in a phrase."}},"required":["name","purpose"],"additionalProperties":false},"description":"The registry components the slide uses (0–3), the main one first."},"motion":{"type":"string","description":"How it should move, in a phrase."},"notes":{"type":"string","description":"Speaker notes, or their gist."},"slideId":{"type":"string","description":"The slide built from this card."},"built":{"type":"object","properties":{"plan":{"type":"string","description":"Card fingerprint."},"slide":{"type":"string","description":"Slide fingerprint."},"at":{"type":"string","description":"ISO time."}},"required":["plan","slide"],"additionalProperties":false,"description":"Set by the studio when it builds; copy it through unchanged."}},"required":["id","role","message","content","components"],"additionalProperties":false}},"brief":{"type":"object","description":"The brief it was drafted from."},"look":{"type":"object","description":"The look new slides are built in."},"updatedAt":{"type":"string","description":"ISO time."}},"required":["slides"],"additionalProperties":false}},"required":["op","plan"],"additionalProperties":false}
```

## `plan.update`

Change one plan card's fields (null clears an optional one) and/or move it to `index`. Never changes a slide; the studio builds slides from cards when the user asks.

Required: `id`.

```json
{"type":"object","properties":{"op":{"const":"plan.update"},"id":{"type":"string","description":"Card id"},"set":{"type":"object","properties":{"role":{"type":"string","enum":["title","agenda","section","statement","big-number","kpis","chart","quote","timeline","comparison","bullets","steps","closing"]},"message":{"type":"string","description":"The one thing this slide says, as the speaker would say it."},"content":{"type":"object","properties":{"title":{"type":"string","description":"The headline — a sentence where it can be one (≤ 110 characters)."},"emphasis":{"type":"string","description":"A phrase copied exactly from the title to set in the accent."},"eyebrow":{"type":"string","description":"A one-to-three word section label (≤ 32 characters)."},"body":{"type":"string","description":"One short supporting paragraph (≤ 300 characters)."},"points":{"type":"array","description":"agenda, bullets, steps, closing: 2–6 points.","items":{"type":"object","properties":{"title":{"type":"string","description":"Point."},"detail":{"type":"string","description":"One sentence."}},"required":["title"],"additionalProperties":false}},"stat":{"type":"object","properties":{"value":{"type":"number","description":"The number, without its unit: 184.6 for \"$184.6M\"."},"prefix":{"type":"string","description":"Before the number: \"$\"."},"suffix":{"type":"string","description":"After it: \"M\", \"%\", \" MW\"."},"decimals":{"type":"integer","description":"Decimal places shown."},"label":{"type":"string","description":"What it is (≤ 48 characters)."},"delta":{"type":"string","description":"Change, e.g. \"+32% on Q2 2025\"."}},"required":["value","label"],"additionalProperties":false,"description":"big-number: the number the slide is about."},"stats":{"type":"array","items":{"type":"object","properties":{"value":{"type":"number","description":"The number, without its unit: 184.6 for \"$184.6M\"."},"prefix":{"type":"string","description":"Before the number: \"$\"."},"suffix":{"type":"string","description":"After it: \"M\", \"%\", \" MW\"."},"decimals":{"type":"integer","description":"Decimal places shown."},"label":{"type":"string","description":"What it is (≤ 48 characters)."},"delta":{"type":"string","description":"Change, e.g. \"+32% on Q2 2025\"."}},"required":["value","label"],"additionalProperties":false},"description":"kpis: 2–4 numbers; big-number: up to 3 supporting numbers."},"chart":{"type":"object","description":"chart: 2–8 values.","properties":{"kind":{"type":"string","enum":["bar","line"]},"data":{"type":"array","items":{"type":"object","properties":{"label":{"type":"string","description":"Category or period."},"value":{"type":"number","description":"Its value."}},"required":["label","value"],"additionalProperties":false}},"prefix":{"type":"string","description":"Before each value."},"suffix":{"type":"string","description":"After each value."},"decimals":{"type":"integer"},"highlight":{"type":"string","description":"The label to feature."},"caption":{"type":"string","description":"Unit and source."}},"required":["kind","data"],"additionalProperties":false},"quote":{"type":"object","description":"quote: in their own words, without quotation marks.","properties":{"text":{"type":"string","description":"The quote."},"author":{"type":"string","description":"Who said it."},"role":{"type":"string","description":"Their role and organisation."}},"required":["text","author"],"additionalProperties":false},"timeline":{"type":"array","description":"timeline: 2–6 dated milestones.","items":{"type":"object","properties":{"when":{"type":"string","description":"Date or period."},"title":{"type":"string","description":"Milestone."},"detail":{"type":"string","description":"One sentence."}},"required":["when","title"],"additionalProperties":false}},"columns":{"type":"array","description":"comparison: 2 or 3 columns of 1–5 points.","items":{"type":"object","properties":{"title":{"type":"string","description":"Column head."},"tone":{"type":"string","enum":["good","bad","neutral","accent"]},"items":{"type":"array","items":{"type":"string"}}},"required":["title","items"],"additionalProperties":false}}},"required":["title"],"additionalProperties":false,"description":"What the slide shows; which fields apply depends on the role."},"components":{"type":"array","items":{"type":"object","properties":{"name":{"type":"string","description":"A registry component name, exactly as listed (\"BarChart\")."},"props":{"type":"object","description":"Its props as JSON, per the component's schema. Leave out what the card's content supplies (a chart's data, a number, a quote)."},"purpose":{"type":"string","description":"Why it is on the slide, in a phrase."}},"required":["name","purpose"],"additionalProperties":false},"description":"The registry components the slide uses (0–3), the main one first."},"motion":{"type":["string","null"],"description":"How it should move, in a phrase."},"notes":{"type":["string","null"],"description":"Speaker notes, or their gist."},"slideId":{"type":["string","null"],"description":"The slide built from this card."},"built":{"type":["object","null"],"properties":{"plan":{"type":"string","description":"Card fingerprint."},"slide":{"type":"string","description":"Slide fingerprint."},"at":{"type":"string","description":"ISO time."}},"required":["plan","slide"],"additionalProperties":false,"description":"Set by the studio when it builds; copy it through unchanged."}},"required":[],"additionalProperties":false,"description":"Only the fields to change (not id); null clears slideId, built, motion or notes"},"index":{"type":"integer","description":"0-based position"}},"required":["op","id"],"additionalProperties":false}
```

## `kits.set`

Set which kits the deck follows (docs/kits/FORMAT.md): one deck kit, at most one brand kit, any number of style kits — and their embedded files (kit.json, KIT.md, references/…) with version and SHA-256, so the deck travels with them. null clears every kit; an embedded entry set to null is removed, and embedded kits no slot names are dropped. The person's to do: the studio's agent never gets this op.

Required: `kits`.

```json
{"type":"object","properties":{"op":{"const":"kits.set"},"kits":{"type":["object","null"],"properties":{"deck":{"type":"string","description":"Deck kit id"},"brand":{"type":"string","description":"Brand kit id"},"styles":{"type":"array","items":{"type":"string"},"description":"Style kit ids"}},"additionalProperties":false,"description":"Kit ids by slot, or null to clear"},"embedded":{"type":"object","description":"Kit id → { id, version, kind, hash, files } (null removes it)","additionalProperties":{"type":["object","null"],"properties":{"id":{"type":"string"},"version":{"type":"string"},"kind":{"type":"string","enum":["deck","brand","style"]},"hash":{"type":"string","description":"SHA-256 (hex) of the canonical file list"},"files":{"type":"object","additionalProperties":{"type":"string"},"description":"Relative path → text"}},"required":["id","version","kind","hash","files"],"additionalProperties":false}}},"required":["op","kits"],"additionalProperties":false}
```

## `data.set`

Attach, replace or (null) remove one of the deck's datasets: columns, rows, where it came from and when, and its SHA-256. Charts bound to it follow it. The person's to do: the studio's agent never gets this op (data comes from the person's files, never from the model).

Required: `id`, `dataset`.

```json
{"type":"object","properties":{"op":{"const":"data.set"},"id":{"type":"string","description":"Dataset id, kebab-case"},"dataset":{"type":["object","null"],"properties":{"name":{"type":"string"},"kind":{"type":"string","enum":["csv","tsv","xlsx","json","paste","url"]},"columns":{"type":"array","items":{"type":"object","properties":{"name":{"type":"string"},"type":{"type":"string","enum":["number","string","date"]},"label":{"type":"string"},"unit":{"type":"string"}},"required":["name","type"],"additionalProperties":false}},"rows":{"type":"array","items":{"type":"array","items":{"type":["string","number","null"]}},"description":"Row-major, aligned with columns"},"source":{"type":"object","properties":{"label":{"type":"string"},"file":{"type":"string"},"url":{"type":"string"},"sheet":{"type":"string"},"retrievedAt":{"type":"string","description":"ISO 8601"}},"required":["label","retrievedAt"],"additionalProperties":false},"hash":{"type":"string","description":"SHA-256 of the columns and rows, hex"},"truncated":{"type":"object"}},"required":["name","kind","columns","rows","source","hash"],"additionalProperties":false}},"required":["op","id","dataset"],"additionalProperties":false}
```

## `critique.set`

Replace the deck's critique history: the critic's reviews (each a critique ledger — rounds, findings, verdicts, the measured results that gated, costs), newest last, at most 5 reviews and 200 kB (capCritique in @openslides/deck makes a list fit). null clears it. The person's to do: the studio's critic writes it after each review; the studio's agent never gets this op.

Required: `critique`.

```json
{"type":"object","properties":{"op":{"const":"critique.set"},"critique":{"type":["object","null"],"properties":{"ledgers":{"type":"array","items":{"type":"object","properties":{"id":{"type":"string","description":"Review id"},"startedAt":{"type":"string","description":"ISO 8601"},"status":{"type":"string","description":"Where it ended: passed, measured-fail, open-findings, capped, budget, stopped, error"},"summary":{"type":"string","description":"One line for the person"}},"required":["id","startedAt","status","summary"],"additionalProperties":true},"description":"Reviews, oldest first"}},"required":["ledgers"],"additionalProperties":false}},"required":["op","critique"],"additionalProperties":false}
```

## `comment.add`

Add a comment pin.

Required: `comment`.

```json
{"type":"object","properties":{"op":{"const":"comment.add"},"comment":{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"slideId":{"type":"string"},"elementId":{"type":"string"},"at":{"type":"object","properties":{"x":{"type":"number"},"y":{"type":"number"}},"required":["x","y"],"additionalProperties":false},"author":{"type":"string"},"body":{"type":"string"},"createdAt":{"type":"string","description":"ISO 8601"},"resolved":{"type":"boolean"},"replies":{"type":"array","items":{"type":"object"}},"forAgent":{"type":"boolean"}},"required":["id","slideId","author","body","createdAt"],"additionalProperties":false}},"required":["op","comment"],"additionalProperties":false}
```

## `comment.reply`

Reply to a comment thread (the agent replies with what it changed).

Required: `id`, `reply`.

```json
{"type":"object","properties":{"op":{"const":"comment.reply"},"id":{"type":"string","description":"Comment id"},"reply":{"type":"object","properties":{"id":{"type":"string","description":"Element or slide id: kebab-case, unique within the slide"},"slideId":{"type":"string"},"elementId":{"type":"string"},"at":{"type":"object","properties":{"x":{"type":"number"},"y":{"type":"number"}},"required":["x","y"],"additionalProperties":false},"author":{"type":"string"},"body":{"type":"string"},"createdAt":{"type":"string","description":"ISO 8601"},"resolved":{"type":"boolean"},"replies":{"type":"array","items":{"type":"object"}},"forAgent":{"type":"boolean"}},"required":["id","slideId","author","body","createdAt"],"additionalProperties":false}},"required":["op","id","reply"],"additionalProperties":false}
```

## `comment.resolve`

Resolve (or reopen) a comment thread.

Required: `id`, `resolved`.

```json
{"type":"object","properties":{"op":{"const":"comment.resolve"},"id":{"type":"string","description":"Comment id"},"resolved":{"type":"boolean"}},"required":["op","id","resolved"],"additionalProperties":false}
```
