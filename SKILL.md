---
name: motion-studies
description: Add a scroll-driven motion study (card flip, still life, fluid blobs, line visualizer, cell fill, type cascade, card file, orbit, corner bounce, card unfold, gradient curtain, section stack, stripe swell, ribbon twist) to a web page and restyle it to the project's brand. Use when someone asks for one of these animations by name, wants a scroll animation that reveals an image or card, or wants a moving hero background.
---

# motion-studies

Each study in this repo is a self-contained HTML page (a few also load pictures or a data file from the repo): a sticky stage inside a tall scroll section, with a small script that turns scroll progress (0 to 1) into CSS transforms. No libraries.

| Study | File | What happens |
| --- | --- | --- |
| Card flip | `card-flip/index.html` | A wide photo splits into four strips that flip into playing cards, then fan out |
| Still life | `still-life/index.html` (+ `flowers.js`, `ship.js`) | A picture traced into flat outlined pieces parts into its subjects, then into pieces; the pointer leans the scene. Two pictures, switchable |
| Fluid blobs | `fluid-blobs/index.html` | Drifting circles melt together into thick blobs with blended colors; the pointer is a circle too |
| Line visualizer | `line-visualizer/index.html` | Three glowing-line presets (beams of light, swirling ribbons, a burst of sparks); scroll switches preset, the pointer is the focus |
| Cell fill | `cell-fill/index.html` | A fixed spreadsheet grid animates through cell colors alone; one cell follows the pointer |
| Type cascade | `type-cascade/index.html` | A repeated word swirls inside merging liquid shapes; the pointer pushes words away |
| Card file | `card-file/index.html` | A row of cards turned side-on, laid out as flat layers so none can pass through another; the one under the pointer slides up, a click pulls it out to full size. Cards are listed in `CARDS`; pictures come from `previews/stills/` |
| Orbit | `orbit/index.html` | A ring of pictures circles a headline; scroll turns it once, hovering a picture pauses the ring and shows its caption. Pictures are listed in `THINGS` and live in `assets/orbit/` |
| Corner bounce | `corner-bounce/index.html` | An icon, word or image bounces around the stage, changing color at each edge; swiping nudges it |
| Card unfold | `card-unfold/index.html` | A card folded in three opens flap by flap, then grows to fill the screen |
| Gradient curtain | `gradient-curtain/index.html` | A dark curtain with a soft curved edge of color covers one section and uncovers the next on scroll; two edge styles |
| Section stack | `section-stack/index.html` | Full-screen page sections that slide up over each other (CSS `position: sticky`); the covered one shrinks, dims and sits on a dark backdrop, so sections feel like cards being shuffled |
| Stripe swell | `stripe-swell/index.html` | A column of stripes swells and pinches, then widens to fill the screen |
| Ribbon twist | `ribbon-twist/index.html` | A ribbon of color bands glides down the page, then turns over |

The two card studies move DOM elements with CSS transforms and only change when the page scrolls. The other five draw on a `<canvas>`: `draw(p, t)` takes scroll progress `p` (0 to 1) and the time `t` in seconds, so they keep drifting between scrolls. Type cascade, cell fill, corner bounce and card file ignore `p`: their sections are one screen tall, and they only play and react to the pointer.

## Adding a study to a project

1. **Read the study file first.** Keep its structure: the tall section (`height: 420vh`), the sticky `.stage`, and the `render()` function that reads scroll progress.
2. **Map the theme variables to the project's tokens.** Every color and font comes from the variables at the top of the stylesheet (`--bg`, `--ink`, `--surface`, `--accent`, `--accent-2`, `--muted`, `--dark`, the three `--font-*` variables, `--back-mark`). Point them at the project's own tokens; don't hard-code new colors further down. If the project has a design system or DESIGN.md, read it before choosing values.
3. **Swap the content.** Card unfold: edit the `<template id="sheetTpl">` (three rows, one per panel). Card flip: set the `PHOTOS` entry for your theme to a wide image, about 3:1, and change `N` for more or fewer cards (also extend `FAN_R` and `FAN_Y` to match).
4. **Port it into the project's stack.** In React or Vue, render the markup in a component and run the same `render()` logic in an effect on scroll and resize, with cleanup. Keep `requestAnimationFrame` throttling. Scope the class names if they could collide.
4a. **Canvas studies.** Keep `readTheme()`, `size()`, `draw(p, t)` and the `frame()` loop together. Colors come from `C`, which `readTheme()` fills from the CSS variables, so call it again whenever the project's theme changes. Content is the constants at the top of the study script (`K`, `N`, `WORDS`, `TURNS`, `PER_COLOR`), and `LOOP` is the number of seconds before the motion repeats. To use one as a background with no scroll section, call `draw()` with a fixed `p` and the running time. In a component, cancel the `requestAnimationFrame` loop and remove the pointer listeners on cleanup.
5. **Retime only through the timing block.** Each step is `ease(seg(p, start, end))`. Overlapping ranges make steps blend; gaps make pauses.
6. **Keep reduced motion.** When `prefers-reduced-motion: reduce` is set, render the end state and skip the animation.

## Check before handing back

- Scroll through the whole section at desktop and phone widths and look at the start, the middle of each step and the end.
- When the pieces sit flat, there are no visible seams or gaps between slices.
- Text inside the card stays readable at every size the card passes through.
- Nothing else on the page jumps when the sticky stage starts and ends.
- Canvas studies: the drawing is sharp on a high-density screen, it stops redrawing once it's scrolled off screen, and type cascade and fluid blobs hold a smooth frame rate (raise `PX` if they don't).

## Tracing a new picture for still life

When someone wants their own picture in still life, trace it with `tools/trace.py` (needs `numpy`, `pillow`, `opencv-python-headless`, `scikit-image`). Run `python3 tools/trace.py --help` for every option.

1. **Look at the picture first** and choose a starting point:
   - Objects on a plain dark background: `--backdrop dark --detail 260 --smallest 140`, and `colors: 'hue'` in the study.
   - A full scene, or soft edges and little color: the defaults (`--backdrop none --detail 120 --smallest 90 --smooth 14`), and `colors: 'tone'`.
2. **Run it and read what it prints.** If it warns that one piece covers more than a quarter of the picture, halve `--detail` and run again. If it warns about more than 900 pieces, raise `--detail` or `--smallest`. Aim for roughly 250 to 600 pieces.
3. **Look at the result before wiring it in.** Draw the pieces (load the output file in a page and fill each outline) and compare with the original. The subject should be recognizable from the flat shapes alone. If it is not, say so plainly: busy textures, faces, fine print and low-contrast photos do not trace well, and no setting fixes that.
4. **Group it by hand if the picture has clear subjects.** Write a groups file like `tools/ship-groups.json`: one oval per subject, in picture pixels, most specific first, with an optional `light` range to separate a dark subject from a light background behind it. Draw the groups in different colors to check them, then pass `--groups`.
5. **Wire it in** in `still-life/index.html`: a `<script>` tag for the new file, an entry in `PICTURES` (`start`, `mid`, `view`, `colors`, `back`), and a button with `data-picture`.
6. **Credit the source** with `--credit`, and only use pictures the person has the right to use.
