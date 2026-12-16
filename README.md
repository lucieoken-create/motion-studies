# motion-studies

Small motion pieces for websites and digital pages. Some are driven by scroll, some by the pointer, and some by both. Open one in a browser, change a few variables, and drop it into your own site. There are no libraries and no build step: most studies are a single HTML file, and a few bring their pictures along.

**See them live:** [lucieoken-create.github.io/motion-studies](https://lucieoken-create.github.io/motion-studies/)

## The studies

### 01 · Card flip

`Scroll`

A wide photo splits into four strips. Each strip flips over, one after another, and lands as a playing card with its back showing. Then the cards fan out into a hand. You can try it with your own photo right on the page.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Card flip, neutral theme](previews/card-flip-neutral.gif) | ![Card flip, hijinx theme](previews/card-flip-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/card-flip/) · [Code](card-flip/index.html)

### 02 · Still life

`Scroll` `Pointer`

A 17th-century painting, redrawn as a few hundred flat shapes with dark outlines. Scrolling parts it into its main subjects, then opens each into its own pieces, all drifting toward you. Your pointer leans the scene and nudges nearby pieces aside. There are two pictures to switch between, a bouquet of flowers and a ship in a storm, and a button for the painting's own colors.

To use your own picture, trace it with [`tools/trace.py`](tools/trace.py). See [Trace your own picture](#trace-your-own-picture).

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Still life, neutral theme](previews/still-life-neutral.gif) | ![Still life, hijinx theme](previews/still-life-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/still-life/) · [Code](still-life/index.html)

### 03 · Fluid blobs

`Scroll` `Pointer`

It starts as plain circles of color drifting past each other. Scrolling melts them: neighbors pool into thick blobs, and their colors bleed where they meet. Your pointer is a circle too.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Fluid blobs, neutral theme](previews/fluid-blobs-neutral.gif) | ![Fluid blobs, hijinx theme](previews/fluid-blobs-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/fluid-blobs/) · [Code](fluid-blobs/index.html)

### 04 · Line visualizer

`Scroll` `Pointer`

Three presets, like an old music visualizer, each drawn in thin bright lines on a dark screen. **Beams:** bands of close lines that all cross at one point, fan out with a slight bow, and slowly sweep around it; every third band is drawn as bits of light flowing outward. **Swirl:** ribbons of parallel lines sent up the jet between pairs of whirlpools, where they split and curl back on both sides, like mushroom caps of smoke. **Burst:** sparks thrown outward, each a short streak with a glowing dot, and a dark sphere drifting in front. Scrolling switches between them, and all three gather around your pointer. A built-in pulse every two seconds stands in for the music; it does not listen to sound.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Line visualizer, neutral theme](previews/line-visualizer-neutral.gif) | ![Line visualizer, hijinx theme](previews/line-visualizer-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/line-visualizer/) · [Code](line-visualizer/index.html)

### 05 · Cell fill

`Pointer`

A spreadsheet where nothing ever moves. Only the fill color of each cell changes, a few times a second, and that is enough for round wipes, stripes that fold into a tunnel, pulsing rings and a word spelled out in cells. One cell is special: it follows your pointer, and the patterns form around it. It loops every 14 seconds and does not use scroll. You can type your own word right on the page.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Cell fill, neutral theme](previews/cell-fill-neutral.gif) | ![Cell fill, hijinx theme](previews/cell-fill-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/cell-fill/) · [Code](cell-fill/index.html)

### 06 · Type cascade

`Pointer`

One word, repeated, turns slowly like oil on water: quicker in the middle, slower at the rim. The swirl is lumpy, with more layers in some directions than others, like the teeth of a gear. The shapes around the words melt together and pull apart, while the words stay sharp. Move your pointer through it and the words get out of the way. This one does not use scroll: it is one screen tall and just plays. You can type your own word right on the page.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Type cascade, neutral theme](previews/type-cascade-neutral.gif) | ![Type cascade, hijinx theme](previews/type-cascade-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/type-cascade/) · [Code](type-cascade/index.html)

### 07 · Card file

`Pointer`

Cards stand in a row like a file drawer seen from the side. The one under your pointer slides up out of the row and turns a little toward you; click it to pull it out and look, and again to put it back. It works from the keyboard too: tab to a card, press Enter. The cards here are the studies in this collection, so it doubles as an index. No scroll.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Card file, neutral theme](previews/card-file-neutral.gif) | ![Card file, hijinx theme](previews/card-file-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/card-file/) · [Code](card-file/index.html)

### 08 · Orbit

`Scroll` `Pointer`

Ten things circle a headline, a mix of photos and small drawn icons, drifting slowly on their own. Scrolling speeds the ring up until it has turned once around, then it settles back to its drift. Rest your pointer on one and the ring holds still while it steps forward and its caption appears in the middle.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Orbit, neutral theme](previews/orbit-neutral.gif) | ![Orbit, hijinx theme](previews/orbit-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/orbit/) · [Code](orbit/index.html)

### 09 · Corner bounce

`Pointer`

One thing drifts around a dark screen, bouncing off the edges and changing color each time. Swipe across it and it veers off course, then settles back to its usual pace. A counter keeps track of bounces and of the rare times it lands exactly in a corner. Choose what bounces: the theme's icon, a word, your own word, or your own image. Turn on Trail and six fainter copies follow behind it. No scroll.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Corner bounce, neutral theme](previews/corner-bounce-neutral.gif) | ![Corner bounce, hijinx theme](previews/corner-bounce-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/corner-bounce/) · [Code](corner-bounce/index.html)

### 10 · Card unfold

`Scroll`

A card folded in three opens on its hinges as you scroll, then grows until it fills the screen.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Card unfold, neutral theme](previews/card-unfold-neutral.gif) | ![Card unfold, hijinx theme](previews/card-unfold-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/card-unfold/) · [Code](card-unfold/index.html)

### 11 · Gradient curtain

`Scroll`

A transition between page sections. Scrolling draws a dark curtain up over one section and lifts it off the next. Its edge is a soft curve of color, with the middle running ahead on the way in and hanging back on the way out. Two edges to switch between: a blurred hill, and a wide horizon that glows. It takes seven screens of scrolling, so it is hard to scroll past by accident.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Gradient curtain, neutral theme](previews/gradient-curtain-neutral.gif) | ![Gradient curtain, hijinx theme](previews/gradient-curtain-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/gradient-curtain/) · [Code](gradient-curtain/index.html)

### 12 · Section stack

`Scroll`

Four full-screen sections of a page, each a different color. As you scroll, the next section slides up over the current one, and the one being covered drops back: it shrinks a little, dims and shows the dark behind it, like a card going to the bottom of the pile. Scroll back up and it comes forward again. The stacking is the stylesheet's `position: sticky`; a few lines of script do the drop-back.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Section stack, neutral theme](previews/section-stack-neutral.gif) | ![Section stack, hijinx theme](previews/section-stack-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/section-stack/) · [Code](section-stack/index.html)

### 13 · Stripe swell

`Scroll`

Bulges drift slowly down a column of stripes, mirrored exactly left and right. Scrolling makes them swell, then widens the column until the stripes are the whole page.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Stripe swell, neutral theme](previews/stripe-swell-neutral.gif) | ![Stripe swell, hijinx theme](previews/stripe-swell-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/stripe-swell/) · [Code](stripe-swell/index.html)

### 14 · Ribbon twist

`Scroll`

One ribbon of color glides down the page in slow curves. Scrolling deepens the curves, then turns the ribbon over so you see its other side.

| Neutral | hijinx theme (default) |
| --- | --- |
| ![Ribbon twist, neutral theme](previews/ribbon-twist-neutral.gif) | ![Ribbon twist, hijinx theme](previews/ribbon-twist-hijinx.gif) |

[Open it live](https://lucieoken-create.github.io/motion-studies/ribbon-twist/) · [Code](ribbon-twist/index.html)

## Use one in your project

1. Copy the study's `index.html` (and any image it points to in `assets/`; still life also needs its picture files, `flowers.js` and `ship.js`).
2. Restyle it by changing the variables at the top of the `<style>` block: colors, fonts and the mark on the card backs. Everything else reads from them.
3. Swap the content. The unfold's card face lives in the `<template>` near the bottom of the page; the flip's picture is the `PHOTOS` list at the top of its script, one per theme.
4. Retime it. Each script has a short "timing" block where every step is a slice of scroll progress from 0 to 1. The section's `height` (420vh) sets how much scrolling the whole thing takes.

Fluid blobs, line visualizer, cell fill, type cascade, stripe swell and ribbon twist are drawn on a canvas, so there's no markup to swap. Their content is a few constants at the top of the script: the number of stripes or bands, the word in the swirl (`WORDS`, one per theme), how many circles there are, and `LOOP`, the number of seconds before the motion repeats exactly. Their colors still come from the same theme variables.

Every study respects reduced motion: people who've turned animation off in their settings see the finished state, still.

## Trace your own picture

Still life can show any picture that has been traced into pieces. The tracer is a small Python script, the only part of this repo that is not plain HTML, and you only need it to make a new picture.

```bash
pip install numpy pillow opencv-python-headless scikit-image
```

```bash
python3 tools/trace.py photo.jpg still-life/mine.js --name mine
```

Then, in `still-life/index.html`: load `mine.js` next to the other two picture files, add a `mine` entry to `PICTURES`, and add a button with `data-picture="mine"`.

What works well, from the two pictures here:

- **Objects on a plain dark background** (the flowers): add `--backdrop dark --detail 260 --smallest 140` to cut the subject out and leave the background empty. Use `colors: 'hue'`.
- **A full scene with soft edges** (the ship): the defaults trace the whole frame at finer detail. Use `colors: 'tone'`, which colors by light and dark.
- The script prints a warning if one piece covers more than a quarter of the picture (too coarse: halve `--detail`) or if there are more than 900 pieces (too slow: raise it).
- Pictures with clear shapes and distinct colors trace best. Busy textures, faces and fine print do not.

To make parts of the picture break away as units, pass `--groups` a small JSON file of ovals. [`tools/ship-groups.json`](tools/ship-groups.json) is the one used for the ship. The flowers file was made with an earlier version of this script plus one manual crop, so tracing that painting again will come out close but not identical.

## Themes

Every study ships with two themes. **hijinx**, the palette and type from [hijinx.studio](https://hijinx.studio), is what the pages open in. **Neutral** is a plain monochrome version to start your own from. Switch with the button in the top corner, or add `#neutral` to the URL. A theme changes the art too: neutral draws its placeholders in code (a wireframe globe, a flat landscape, a crosshatch card back), so there are no image files to license, and hijinx uses Lucie's own artwork. To add your own, copy the `[data-theme="hijinx"]` block, rename it and change the values, then add your art for that theme.

## Use them with Claude or another AI coding tool

`SKILL.md` tells an AI agent how these studies are built and how to adapt one to a project's design tokens. In Claude Code, put this folder in your skills directory (or just point Claude at the repo) and ask for something like "add the card flip to the team page using our brand colors."

## How they work

The two card studies draw an image once and slice it into pieces, then move the pieces with 3D CSS transforms. When the pieces sit flat, the seams disappear and it reads as one picture. Scroll position drives everything, so scrolling back up plays it in reverse. Depth comes from flat shades and hard offset shadows, not gradients or blur. Line visualizer is the one exception: it glows. Each frame fades the last instead of wiping it, lines brighten where they cross, and its dots are soft.

The four canvas studies redraw every frame from two numbers: scroll progress (0 to 1) and the time in seconds. Scroll decides the big change and time adds the drift, so each one is still alive when you stop scrolling. Stripe swell and ribbon twist fill shapes between curves. Type cascade and fluid blobs are worked out on a coarse grid: every word or circle spreads into the cells around it, the way a blur would, and then each pixel is made either solid or clear. Where the browser has WebGL2, the graphics chip makes that cut once per real screen pixel, so edges stay crisp on sharp screens. Without it, the grid is drawn on a small canvas and stretched to fit. Where two spreads overlap they add up, which is why shapes reach for each other and merge. Those two also react to the pointer.

Cell fill works differently: it asks one question for every cell, "what color are you right now?", and each scene is a different answer based on how far the cell is from the special one. It only repaints when something changes, eight times a second.

Still life keeps each picture in its own file (`flowers.js`, `ship.js`): each piece is an outline, a color and the group it belongs to, such as one flower or the ship. Every frame, each piece is moved away from the middle of its group, and each group away from the middle of the picture, by amounts that grow with scroll.

Corner bounce is the simplest of all: one ordinary page element with a position and a speed, turned around whenever it reaches an edge.

## Credits

Card file, orbit, gradient curtain and section stack are takes on common web patterns, prompted by previews from [Annnimate](https://annnimate.com). All four are built from scratch.

Still life is traced from two 17th-century paintings in the Rijksmuseum, both in the public domain: Jan Davidsz. de Heem's *Still Life with Flowers in a Glass Vase*, and Willem van de Velde the Younger's *A Ship on the High Seas Caught by a Squall*, known as *The Gust*.

Corner bounce is a take on the bouncing DVD logo screensaver, and line visualizer on the classic iTunes visualizer. Both are built from scratch.

Cell fill was inspired by Spotify's [Spreadbeats](https://ads.spotify.com/spreadbeats), a music video made inside a spreadsheet by FCB New York with music by John Summit. The study borrows the idea of animating with cell fills and is otherwise built from scratch.

Stripe swell, type cascade, fluid blobs and ribbon twist started from pieces on [brik.space](https://brik.space) and were rebuilt from scratch with different motion, color and code: [Le Parc - Visual Blueprint](https://brik.space/tools/remix-of-visual-blueprint-studio-mpzo7ppa) and [Liquid Rainbow Topography Hero](https://brik.space/tools/liquid-topography-hero-remix-remix-mpzo70fv) by Maya Netzer, [type for fun 04](https://brik.space/tools/remix-of-remix-of-cascade-type-msfywfiu) by Clueless studio, and [BLB](https://brik.space/tools/thresholded-fluid-blo-mo8z7jxh) by Or Yogev.

Made by Lucie Oken of [hijinx](https://hijinx.studio), a creative AI enablement studio. The photos in orbit, the marble bust and the ASCII disco ball in the hijinx theme are Lucie's own and are included under the same license. MIT licensed: use these anywhere, including client work, and keep the license notice.
