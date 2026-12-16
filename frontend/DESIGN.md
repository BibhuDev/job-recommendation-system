# Zero — a world in waiting

## Overview

This is a light, cinematic style for products that invite people into an experience rather than just listing capabilities. Cool white mist, charcoal and sage surround a miniature rendered world, with pockets of warm portrait photography and flashes of electric green. A tightly set regular-weight grotesk carries most of the copy; the page alternates very sparse statements with richly detailed scenes.

### Essentials

- The promise floats in the weather of a place: center a 64px regular headline in two tight lines above the focal object of a full-bleed oblique miniature, with the top quarter dissolving into paper. Use a layered SVG diorama if there is no 3D art.
- Put an object where a word would go: an ink-colored dimensional word at the start of the second hero line, then a tiny tilted artifact interrupting a later 45.8px headline. Keep surrounding type flat and use original lettering and a recognizable product artifact.
- Make the narrator a punctuation mark: end key lines with a roughly 50px circular portrait, a tiny overlapping speaker disc and a localized mint halo. Use a recognizable illustrated guide and an actual short introduction if there is no portrait footage.
- Conversion feels like a handheld controller: one wide charcoal 56px-high key and two white square keys, all with 18px corners, in one frosted bottom-center tray. The opening scroll cue has the first screen to itself.
- Treat the dark section as a screening room: a predominantly cool-white page gives way to one near-black gallery with 383 × 518px edge-cropped portrait cards. Keep strong color in the media, small signals and the final beacon, not in large flat fills.
- Give proof a scale of its own: make one verified number or brief proof statement a centered 123.8px grey typographic scene, then show an actual result as an isolated floating object rather than another paragraph.
- Return to the opening world for the last action: remove most of the mist, light up the center with a green ring of action lettering, and put legal and social controls in separate dark glass capsules along the bottom.

## Colors

### Accent

| Name | Value | Token | Roles | Use |
| --- | --- | --- | --- | --- |
| Mint signal | `#3ecf8e` | `--color-mint-mark` | accent | Tiny integration mark; use this green family for localized luminous detail, not a large section fill. |

### Neutral

| Name | Value | Token | Roles | Use |
| --- | --- | --- | --- | --- |
| Raised charcoal | `#303432` | `--color-key-top` | action | Lit upper face of the primary key. |
| Near-black ink | `#0b0b0c` | `--color-ink` | text, background | Primary copy on paper and the full-width screening-room band. |
| Charcoal rim | `#121413` | `--color-key-edge` | border | Thin dark perimeter of the primary key. |
| Recessed charcoal | `#181a19` | `--color-key-bottom` | action | Shaded lower face of the primary key. |
| Green charcoal | `#1b1d1c` | `--color-charcoal` | text, surface, border | Opening headline, portrait card undercoat and key focus outline. |
| Graphite grey | `#5a5d5b` | `--color-stat` | text | Oversized proof statement, softer than primary copy. |
| Dim inverse label | `#9d9d9e` | `--color-filter-muted` | text | White at 60% over the near-black gallery. |
| Sage ground | `#b9c4bd` | `--color-map-base` | background | Ground color under the fully developed closing map. |
| Blue-white stage | `#f4f6fa` | `--color-stage` | background | Underlay of the opening pinned composition. |
| Cold paper | `#f8f9fb` | `--color-canvas` | background | Open page field and the hue that the hero dissolves into. |
| Frosted white | `#fcfcfd` | `--color-dock-glass` | surface | Approximate appearance over paper; the dock uses white at 56%, so it takes on the scene behind it. |
| White | `#ffffff` | `--color-white` | text, surface | Inverse text, white auxiliary keys, product frames and icon discs. |

### Page-type variants

| Only for | Name | Value | Token | Roles | Use |
| --- | --- | --- | --- | --- | --- |
| product demonstrations | Demo black | `#121212` | `--color-demo-black` | surface | Backing inside a dark product window. |
| product demonstrations | Portrait black | `#141414` | `--color-portrait-base` | surface | Undercoat of the inset coach portrait. |

## Typography

- **Zero Sans** — All marketing copy and controls, including headline-size numerals. Rounded, geometric grotesk with a clean single-storey feel and unusually close regular-weight display setting. OpenType features: "cv11", "ss01". If unavailable, use **Manrope**. Use 400 for display; check the two-line wrap and use 600 only for the selected filter. Font stack: "Zero Sans", "Manrope", "Google Sans Flex", -apple-system, "system-ui", "Helvetica Neue", Arial, sans-serif.
- **Zero Serif** (only for in-product portrait demonstrations) — A person's name over a dark video portrait. Editorial serif, used as a personal signature rather than a parallel heading family. If unavailable, use **Source Serif 4**. Use the regular cut and keep the compact line box. Font stack: "Zero Serif", "Source Serif 4", "STK Bureau Serif", Georgia, serif.

| Recipe | Font | Weight | Size | Line height | Tracking | Use |
| --- | --- | --- | --- | --- | --- | --- |
| proof-display | Zero Sans | 400 | 123.8px | 0.86 | -0.075em | One oversized proof phrase or number and its continuation, centered in graphite. |
| display | Zero Sans | 400 | 64px | 0.96 | -0.055em | Two-line centered opening promise, with one word treated as an object. |
| heading | Zero Sans | 400 | 45.8px | 1.05 | -0.045em | Centered chapter statements, white in the dark gallery and ink on light. |
| chapter-label | Zero Sans | 400 | 28.8px | 1.12 | -0.035em | Short, left-aligned step beside a demonstration. |
| portrait-title | Zero Sans | 400 | 21.3px | 1.06 | -0.04em | White bottom-left caption on a portrait card. |
| action | Zero Sans | 400 | 18.1px | 1.5 | -0.012em | Short primary key label. |
| body | Zero Sans | 400 | 15.7px | 1.5 | -0.008em | Default prose and the scale for compact supporting copy. |
| micro-label | Zero Sans | 400 | 12px | 1 | -0.008em | Scroll cue, status tag and inactive category. |

### Page-type variants

| Only for | Recipe | Font | Weight | Size | Line height | Tracking | Use |
| --- | --- | --- | --- | --- | --- | --- | --- |
| in-product portrait demonstrations | person-name | Zero Serif | 400 | 39.4px | 1 | -0.02em | A name over video, with much smaller sans-serif metadata below. |
| gallery category controls | selected-filter | Zero Sans | 600 | 12px | 1 | -0.008em | The single selected category. |
| the final map footer | footer-label | Zero Sans | 400 | 12px | 1 | -0.01em | Legal links and ownership label. |

**Notes:**

- Scale and progressively tighter tracking, not heavier weights, make the display hierarchy. Long labels can wrap, but don't turn the step captions into paragraphs.
- Keep headlines in sentence case; the uppercase lettering around the final beacon belongs to the object, not the page's heading system.

## Layout

**Density:** Airy between scenes, compact inside controls. Space is used to isolate moments rather than to box content into evenly padded modules.

### Spacing

| Value | Use | Scales with viewport |
| --- | --- | --- |
| 6px | Tool-disc and small status-tag icon gaps. | fixed |
| 8px | Between keys inside the dock. | fixed |
| 10px | Between the mouse outline and scroll cue. | fixed |
| 12px | Between play glyph and primary key caption. | fixed |
| 16px | Horizontal gap between portrait cards. | fixed |
| 20px | Portrait overlay inset; roughly the title-to-filter separation in the gallery. | fixed |
| 22px | Gap between gallery filters. | fixed |
| 37.4px | Text-to-demo column gutter. | clamp(24px, 2.6vw, 44px) |
| 56px | Side padding in the centered chapter and gallery heading shell. | fixed |
| 63px | Clear space from filter row to image rail. | fixed |
| 216px | Open space between successive demo rows. | fixed |

### Containers and grids

- **Centered chapter shell**: max width 1322px · side padding 56px. Centered outer shell yields about 1210px of usable content at 1440px wide; align the demonstration rail and footer controls to that inner edge.
- **Demo split**: 2 columns · gap 37.4px. A 40:60 split of the space after the gutter. Vertically center the short label on the left and the media on the right.
- **Portrait rail**: 4 columns · gap 16px. One overflow track, not a wrapping grid. At desktop the first three tall cards read in full and the next peeks through the right edge.

## Corner radius

| Element | Radius |
| --- | --- |
| Dock tray | 24px |
| Dock keys | 18px |
| Portrait gallery cards | 22px |
| Demo frames | 20px |
| Status and footer capsules | 9999px (pill) |
| Guide and tool discs | 50% |

## Surfaces and depth

### Shadows

| Name | Value | Use |
| --- | --- | --- |
| Demo frame edge and lift | `rgba(255, 255, 255, 0.94) 0px 0px 0px 2px, rgba(12, 16, 28, 0.06) 0px 0px 0px 3px, rgba(12, 16, 28, 0.2) 0px 10px 22px -16px, rgba(12, 16, 28, 0.36) 0px 44px 80px -48px` | Bright perimeter, faint outside hairline and long feathered drop under demonstration windows. |

### Surfaces

#### Cold paper · level 0

**Use:** Unbroken field behind sparse headings and product demonstrations.

**CSS:** `background-color: #f8f9fb`

#### Opening mist · level 1

**Use:** Overlay between the opening map and the promise.

**CSS:** `background-image: linear-gradient(#f8f9fb 0%, #f8f9fb 24%, rgba(248,249,251,0.9) 36%, rgba(248,249,251,0.62) 47%, rgba(248,249,251,0.22) 60%, rgba(248,249,251,0) 72%)`

**Observed:** The middle of the world retains some color while the peripheral buildings are markedly milkier than the center.

**Transfer:** Pair the top fade with softer peripheral haze so the object arrives out of the page rather than looking like a rectangular image.

#### Screening room · level 0

**Use:** Full-bleed inverse stage around the portrait rail.

**CSS:** `background-color: #0b0b0c; color: #ffffff`

#### Portrait caption scrim · level 2

**Use:** Keep text readable over full-bleed photography without making a separate footer on each card.

**CSS:** `background-image: linear-gradient(to top, rgba(14,15,14,0.9) 0%, rgba(14,15,14,0.8) 30%, rgba(14,15,14,0.62) 54%, rgba(14,15,14,0.28) 78%, rgba(14,15,14,0) 100%)`

**Observed:** The scrim covers the lower 207px of a 518px card; face and warm room lighting remain clear above it.

#### Map footing · level 1

**Use:** Darken the bottom of the final scene underneath the footer controls.

**CSS:** `background-image: linear-gradient(to top, rgba(8,20,16,0.7), rgba(8,20,16,0.3) 45%, rgba(8,20,16,0))`

**Transfer:** Keep the water, streets or model legible in the middle. The base shade should not look like a discrete footer band.

## Components

### Floating dock

**Use:** Persistent conversion, menu and help after the opening scene.

**CSS:** `position: fixed; display: flex; align-items: center; gap: 8px; padding: 7px; border-radius: 24px; background-color: rgba(255,255,255,0.56); backdrop-filter: blur(22px) saturate(1.4); box-shadow: rgba(12,16,28,0.06) 0px 0px 0px 1px, rgba(12,16,28,0.42) 0px 18px 36px -24px`

**Observed:** A single short tray centered near the bottom of the viewport with the wide Play key first and the two Utility keys beside it. It stays visually separate from the document and makes way for the map controls at the end.

### Play key

**Use:** Dominant action inside the dock.

**CSS:** `width: 252px; height: 56px; padding: 0 40px; gap: 12px; border-radius: 18px; background-image: linear-gradient(#303432 0%, #181a19 100%); color: #ffffff; box-shadow: rgba(255,255,255,0.16) 0px 1px 0px 0px inset, rgba(0,0,0,0.5) 0px -3px 0px 0px inset, #121413 0px 0px 0px 1px, rgba(18,20,19,0.5) 0px 14px 24px -14px`

**Text style:** `action` — Zero Sans 400 · 18.1px/1.5 · tracking -0.012em

**Observed:** Small white play triangle and word centered together, with a beveled top and a darker lower lip.

**States:** Declared: hover lifts 1px with a 4px soft ring; focus-visible 2px solid charcoal outline, offset 3px, radius 6px; active translates down 2px and scales to 0.985.

### Utility key

**Use:** Secondary dock actions.

**CSS:** `width: 56px; height: 56px; background-color: #ffffff; color: #0b0b0c; border-radius: 18px; box-shadow: rgba(0,0,0,0.07) 0px -4px 0px 0px inset, rgba(0,0,0,0.06) 0px 0px 0px 1px, rgba(0,0,0,0.3) 0px 12px 22px -14px`

**Observed:** One centered dark two-bar menu symbol and one centered question mark. Give the icons accessible names without adding visible labels to the tray.

**States:** Declared: hover retains white with no translation; focus-visible 2px solid charcoal outline, offset 3px, radius 6px; active translates down 2px.

### Scroll cue

**Use:** Low-key direction in the first screen and immediately before the closing reveal.

**CSS:** `display: flex; align-items: center; gap: 10px; color: #0b0b0c`

**Text style:** `micro-label` — Zero Sans 400 · 12px/1 · tracking -0.008em

**Observed:** An 18 × 28px mouse outline sits to the left of the tiny copy; center the pair as one unit near the foot of the screen.

### Category filter

**Use:** Compact navigation within the dark gallery.

**CSS:** `height: 30px; padding: 0 1px; background: none; color: rgba(255,255,255,0.6)`

**Text style:** `micro-label` — Zero Sans 400 · 12px/1 · tracking -0.008em

**Observed:** One centered row of unboxed words. The selected word uses selected-filter in white with a short rule directly beneath it.

**States:** Declared: hover turns white without a fill or shadow; focus-visible 2px solid white outline, offset 4px, radius 6px.

### Portrait card

**Use:** Browse concrete examples through faces and environments.

**CSS:** `width: 383px; height: 518px; background-color: #1b1d1c; color: #ffffff; border-radius: 22px; overflow: hidden; box-shadow: rgba(255,255,255,0.82) 0px 0px 0px 0px, rgba(27,29,28,0.05) 0px 0px 0px 1px`

**Text style:** `portrait-title` — Zero Sans 400 · 21.3px/1.06 · tracking -0.04em

**Observed:** Image fills the card. Status tag top left, title low left over the Portrait caption scrim, then a row of white tool discs. Keep all overlays off the face.

### Status tag

**Use:** Flag a highlighted portrait card.

**CSS:** `height: 28px; padding: 0 12px 0 9px; gap: 6px; border-radius: 9999px; background-color: rgba(14,16,15,0.56); color: #ffffff; box-shadow: rgba(255,255,255,0.16) 0px 0px 0px 1px inset`

**Text style:** `micro-label` — Zero Sans 400 · 12px/1 · tracking -0.008em

**Observed:** Small colorful mark followed by a single short label; floats on the image, not in a header row.

### Demo window

**Use:** Give tangible product moments a lit edge and depth on paper.

**CSS:** `width: 703px; height: 440px; background-color: #ffffff; border-radius: 20px; overflow: hidden; box-shadow: rgba(255,255,255,0.94) 0px 0px 0px 2px, rgba(12,16,28,0.06) 0px 0px 0px 3px, rgba(12,16,28,0.2) 0px 10px 22px -16px, rgba(12,16,28,0.36) 0px 44px 80px -48px`

**Observed:** Outer frame wraps the media, whether it is a dark app with a floating live portrait inside or a light document viewer. The scene supplies its own interface chrome.

**Transfer:** Fill the frame with one legible task or finished artifact; keep dense UI typography inside the window.

### Footer capsule

**Use:** Compact utility groups over the closing world.

**CSS:** `height: 44px; padding: 0 6px; border-radius: 9999px; background-color: rgba(18,26,22,0.62); color: #ffffff; backdrop-filter: blur(14px) saturate(1.2); box-shadow: rgba(255,255,255,0.1) 0px 0px 0px 1px inset, rgba(0,0,0,0.55) 0px 12px 26px -14px`

**Text style:** `footer-label` — Zero Sans 400 · 12px/1 · tracking -0.01em

**Observed:** One capsule with legal links and muted ownership at lower left, another with three 32px square icon hits at lower right.

**States:** Declared: legal links hover with 14% white fill and no underline, icon links with 16% white fill; focus-visible 2px solid white outline, offset 1px, radius 6px.

## Imagery and graphics

### Diorama in two exposures

**Use:** Unify the opening and exit in a recognizable place.

**Observed:** An oblique bird's-eye miniature city fills and exceeds the frame. Trees, roads and coastal water are naturally colored; buildings include sculptural shapes, mostly in pale materials with occasional bold color panels. A rounded landmark anchors the center. The opening is almost monochrome toward the edges; the exit has daylight contrast, green landscape and blue water.

**Transfer:** For another product make an original landscape of its objects, stages or destinations. Repeat the same landmark in two exposures; a convincing dimensional SVG is enough if no rendered scene is available.

**Build:** Set a full-bleed clipped stage. On a wide SVG plane, arrange roads on two diagonal axes, tree clusters as small overlapping circles and 12–20 extruded silhouettes as three-tone polygons, with pale tops, grey-green sidewalls and short soft shadows. Cluster detail toward the center and place one rounded landmark there at roughly a sixth of viewport width. Add Opening mist over it and a feathered paper veil toward the sides; in the exit remove most of the veil, keep a shallow top fade and use Map footing at the base.

### Exit beacon

**Use:** Place the final conversion within the landscape rather than on top as a banner.

**Observed:** Bright lime and white light circles the landmark; dark green repeated action lettering and separating dots follow the near lip. A vertical shaft of green light rises into the city, with a few white waypoint dots elsewhere.

**Transfer:** Make the central product object the destination. Render the artwork as a visual affordance with a real labeled action at its center.

**Build:** Lay a roughly 240 × 125px projected ellipse around the landmark. Stroke two thin lime ellipses and layer a white-green radial bloom above the landmark at about 60% opacity with 18px blur. Feather a translucent vertical green beam upward about 200px. Set dark green action text with interpuncts on a front-arc SVG text path, and place 12px white points with soft outer rings on a few nearby objects.

### Guide medallion

**Use:** A recurring human point of contact at the end of important headlines and step labels.

**Observed:** A tiny warm headshot is inline with the copy, set in a round crop with a little black speaker badge overlapping the lower right. Later stops show one bright mint rim and softer, wider rings, not a glow behind the whole heading.

**Transfer:** Use one consistent person or illustrated guide and a short accessible audio introduction; don't advertise audio on an inert image.

**Build:** Use a roughly 50px image circle with a 22px overlapping speaker disc. Center two fine mint rings around the portrait at roughly 70px and 100px diameter. Feather the outer edge with a 6px blur and lower its opacity; leave the face and glyph sharp.

### Physical typography inserts

**Use:** Turn one word or interruption in a sentence into a tactile object.

**Observed:** The opening special word looks like dark polished raised lettering with a fine specular edge, on the same baseline as the surrounding text. Later, a small tilted white document with check seal, ruling and a signature sits between words.

**Transfer:** Use a short original word and an artifact meaningful to the new promise: a pass, finished work, receipt or stamp. Read the headline as uninterrupted text for assistive technology.

**Build:** For the word, apply a graphite-to-near-black vertical fill to tight SVG lettering, add a thin light edge from the upper left and a small lower shadow. For the inline artifact use a roughly 60 × 80px white card, rotate it about -6 degrees, add a second offset backing, short grey rules, a dark signature stroke, a green check disc at the upper right and a feathered drop.

### Environmental portraits

**Use:** Give the browse rail and inset video a human, not pictogrammatic, tone.

**Observed:** Mostly eye-level, waist-up people look toward the viewer in warmly furnished workrooms. Pendant lights, wood and activity in depth give context; images go edge to edge with the lower scrim protecting type. The inset video crops closer and keeps the face to the right of its serif name.

**Transfer:** Photograph people in the environment where the product matters. Match framing and light across the rail, with enough lower image area for quiet overlays.

### Product artifacts

**Use:** Show the activity in the guided walk and a finished result on a separate proof stage.

**Observed:** The framed examples vary between scene with interface overlay, dark collaboration UI, face video inset and light document. The isolated result is a white rounded profile panel with a dark header and realistic dense content, casting a broad soft shadow onto cold paper.

**Transfer:** Show a representative screen and a completed output, not repeated dashboards or hollow wireframes. If there is no UI, use a convincing artifact with real sample content and the same edge and lift.

### Progress thread

**Use:** Join the chapter opener to the sequence of demonstrations.

**Observed:** A single hairline falls from the center, curves left in one long S-like sweep, and straightens along the inside gutter. A filled dark dot at the active stop contrasts with bleached open dots farther down.

**Transfer:** Use one continuous path to connect the statements, without putting number badges on every row.

**Build:** Draw an SVG cubic Bézier leaving the centered title vertically and meeting a vertical path just inside the left gutter. Use a roughly 1–2px stroke and small centered circles at label heights. Duplicate the pale base path in ink and reveal along the duplicate; fill the current stop while leaving the unreached circles outlined.

### Icons

**Observed:** Compact monochrome controls: a play triangle, two simple menu bars, a question mark, a tiny speaker and a narrow 18 × 28px outlined mouse. Card tools use 14px marks on 26px white circles; color stays in the mark.

**Transfer:** Use plain silhouettes for controls, recognizable marks in the tool row and small white social glyphs at the exit. Reserve outlined circles and soft rings for waypoints and the guide.

## Section recipes

How recurring sections are built.

### First screen: Promise above a misted world

**Observed:** A 900px-tall desktop window is filled edge to edge. From back to front: cold underlay, oversized oblique world, Opening mist, then centered live type and Guide medallion. The upper quarter is nearly pure paper. The centered two-line promise occupies roughly the 31–43% band of the viewport height and one-third of its width; a physical word starts the second line, and the portrait follows the last word. The rounded landmark occupies roughly one-sixth of the width beneath it, with the rest of the city extending out of frame. Within the first 900px there is no separate support paragraph or masthead; the Scroll cue sits near the bottom. The proof statement and dock belong to the scroll beyond this first view.

**Transfer:** Use one outcome in two balanced lines and pick a word with enough meaning to carry the material treatment. Place an original diorama or layered SVG equivalent under it; don't substitute a product-window rectangle. Use this as the default opening for a new marketing experience. A shorter utility page can open with the centered chapter-heading treatment and concentrate the world into a shorter stage.

**Avoid:** A split hero with left-aligned copy, multiple inline CTAs and a self-contained image on the right.

**Text style:** `display` — Zero Sans 400 · 64px/0.96 · tracking -0.055em

### Proof at poster scale

**Observed:** A secondary centered statement belongs to the opening stage but is set as its own display moment: 123.8px graphite, 0.86 line height, compact two-line measure.

**Transfer:** Promote a verified metric or concise concrete proof to poster scale. Do not make up a number to fit the slot.

**Text style:** `proof-display` — Zero Sans 400 · 123.8px/0.86 · tracking -0.075em

### Inverse browse gallery

**Observed:** On Screening room, a centered one-sentence headline ends with the Guide medallion. Category filters follow about 20px below and the Portrait cards begin 63px below the filter row. The rail starts on the inner content edge and continues outside the right boundary. The Floating dock is low in the viewport.

**Transfer:** Use browsable, concrete examples with a consistent image grammar, leaving the next card visibly in reach. Keep the inverse background confined to the browsing scene.

**Text style:** `heading` — Zero Sans 400 · 45.8px/1.05 · tracking -0.045em

### Threaded demonstration walk

**Observed:** A centered lead with Guide medallion hands off to Progress thread; the path sweeps into the left gutter in a long open interval. At each stop the chapter-label sits left of a Demo window in a 40:60 split; subsequent 440px-tall rows are separated by 216px. Labels speak in verbs and align around the dots.

**Transfer:** Make each row one visible action plus its consequence. Keep the title close to the path, the media dominant and the path continuous, rather than turning the story into a timeline of cards.

**Text style:** `chapter-label` — Zero Sans 400 · 28.8px/1.12 · tracking -0.035em

### Isolated outcome

**Observed:** A short, balanced section statement and a centered artifact share a long light stage; in the artifact moment the finished profile takes up roughly two-fifths of the viewport width with a wide empty surround and the dock below.

**Transfer:** Present a finished output or handoff as the main object. Let the artifact carry the specifics instead of adding sales callouts around it.

**Text style:** `heading` — Zero Sans 400 · 45.8px/1.05 · tracking -0.045em

### Offer in open space

**Observed:** Center a single outcome sentence on cold paper around mid-screen, with a Physical typography insert inside it and the Guide medallion just beyond it. A muted offer line at roughly 16px sits centered beneath. The Scroll cue is low, above the Floating dock, setting up a further reveal.

**Transfer:** Use a single plain, truthful line for terms or access; give the condition in the same breath. Treat this beat as a pause, not a multi-plan price comparison.

**Text style:** `heading` — Zero Sans 400 · 45.8px/1.05 · tracking -0.045em

### World as final action

**Observed:** The diorama returns almost fully exposed. A shallow pale fade joins it to the prior light scene; a shaded base supports the two Footer capsules on the content edges. The Exit beacon at the central landmark takes over conversion from the dock. There is no separate multi-column footer beneath the art.

**Transfer:** Make the viewer return to a familiar place with a new focal signal. Link the signal to the real next action and keep the footer utilities peripheral.

## Page flow

**Storyline:** Promise in a world → proof at scale → browsable examples → guided product actions → completed result → simple offer → return to the world to act.

### Immersive product introduction and conversion through a guided experience

1. **Promise** — Two-line outcome above a misted miniature.
2. **Quantified proof** — Centered graphite display in the opening stage.
3. **Capability discovery** — Inverse filterable portrait rail with a peeking next card.
4. **Product demonstration** — A drawn thread ties short statements to large windows.
5. **Outcome proof** — One completed artifact floats alone on paper.
6. **Offer** — A short heading, tactile insert and one muted line of terms.
7. **Closing call** — Return to the now-clear world; activate the central landmark and tuck utility links in the corners.

**Transfer:** Keep the contrast between open statements and detailed scenes. Rearrange the beats to answer the new buyer's questions while preserving the world, the recurring guide and the payoff of the final reveal.

## Writing

Plainspoken, conversational and assured. It describes what you will do and what happens next, with an occasional emphatic short claim rather than elaborate sales prose.

**Do not copy:** Do not reuse Zero's name or artwork, city landmarks, third-party marks, people and profiles, exact headlines, hiring network numbers, price or outcome claims. Supply original media, language and verified particulars. The examples below show the pattern only; write new copy for the new product.

- **Addressing the reader:** Use you and your for the participant, we when the product team does something in return. Prefer direct verbs in titles and single-word control labels.
- **Rhythm:** Short sentence-case statements with full stops; often a verb and its object, or two very short clauses separated by a period. Give supporting details their own quiet line.

| Role | Pattern | Typical length | Examples of the pattern |
| --- | --- | --- | --- |
| Opening promise | Lead with a result; overturn the expected prerequisite in the same sentence. | 5–8 words | “Get hired with zero experience.” |
| Demonstration lead | State the principle as a simple action the reader can picture. | 5–8 words | “Learn the job by doing it.” |
| Step caption | One verb, one task or benefit; no explanation attached. | 4–8 words | “Work with your team.”<br>“Build your portfolio.” |
| Outcome bridge | Two compact clauses divide responsibility between reader and service. | 4–6 words | “You learn. We match.” |
| Offer line | State the entry condition and subsequent cost in one breath. | One short sentence | “Start free, then only $99 a month.” |
| Primary and directional controls | Name the next move rather than selling it again. | 1–2 words | “Start”<br>“Scroll down” |

**Words and phrasing to use:** start; build; work with; by doing; your; then

**Avoid:** unlock your potential; next-generation ecosystem; revolutionize; seamlessly empower; click here

**Rules:**

- Put the user-visible result in the first sentence.
- Use the same short action word in the dock and final beacon.
- Let the visual demonstration explain the mechanism; use copy to name the step.
- Quote a number or condition only when it can be verified, and name what it counts.

## Do's and Don'ts

### Do

- Use 400-weight display, letting the tracking tighten from -0.035em in step labels to -0.075em in the oversized proof.
- Keep the stage under the opening art pale through approximately its first quarter.
- Set 12px gallery controls in sentence case, with the selected word underlined and brighter.
- Inset portrait overlays 20px; leave the face outside the text zone.
- Keep the thin demo edge light and the shadow broad and low.
- Give the exit separate 44px utility capsules over the picture.
- Keep the strongest glow on the guide rings and final landmark.

### Don't

- Don't set chapter heads in bold just to compete with the art; use the 45.8px regular treatment.
- Don't make the entire dock or each dock key a pill; the roundness is layered at 24px and 18px.
- Don't turn the photograph rail into equally sized logo tiles or wrap it into multiple rows.
- Don't stretch the portrait scrim to a uniform dark overlay over the face.
- Don't add numbered circles or milestone dates to the progress thread.
- Don't extrapolate the serif name treatment into marketing headlines.
- Don't flatten the final scene into a plain green CTA band or replace the edge controls with a link-directory footer.

## Motion and responsive

### Motion

**Observed:**

- The dock is absent in the opening view, present through the intermediate scenes, and absent in the final map view. The declared tray transform transition is 0.6s cubic-bezier(0.3, 1.15, 0.5, 1).
- Filter background, color and shadow transitions are declared at 0.22s cubic-bezier(0.2, 0.715, 0.205, 0.99).
- The chapter thread has light and dark progress segments; guide halos differ between moments.

**Transfer:**

- Use scroll to reveal the environment and advance the thread, with the dock moving independently of the content. In reduced motion, use two static world exposures and a readable static progression line.

**Unknown:**

- Scroll choreography timings, map hotspot behavior and guide audio playback timing.

### Responsive

**Observed:**

- Declared width breakpoints include 340px, 350px, 480px, 560px, 760px, 761px, 860px, 861px and 901px.

**Transfer:**

- On narrow screens hold the landmark in a centered portrait crop, shorten the headline without losing its physical word and let a single portrait card plus a peek replace the desktop rail.
- Straighten the thread into the left gutter with each label above its demo. Fit the two square keys first, then let the primary key take the remaining tray width.

**Unknown:**

- Exact narrow-screen wraps, dimensions and scene positioning.

## How to use this guide

1. Start from the Essentials and the first-screen recipe; where the guide offers variants, use the default named for a new marketing page.
2. Plan the page before building: map your content onto the section recipes and page flow, then check the plan against the Do's and Don'ts.
3. Build with the tokens and component specs; recreate signature graphics with their build recipes instead of generic decoration, and use the named font substitutes if a font is unavailable.
4. Render the page at desktop and mobile widths, compare it with the Essentials and the Don'ts, and fix the differences before you finish.
