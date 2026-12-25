# beanie-docs-theme

The dark docs theme every JustBeanie project shares, built on
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/). Each site
picks a yarn color and a small knitting chart, and gets its own knitted band.
Everything else is the same everywhere.

## Use it

```yaml
theme:
  name: beanie

plugins:
  - material/search
  - beanie:
      yarn: ember
      chart: |
        ................
        ...##......##...
        ..####....####..
        ################
```

Yarns: `ember`, `marigold`, `moss`, `lagoon`, `sky`, `heather`, `berry`.

In a chart, `#` is the main yarn, `o` is the light yarn and `.` is the
background. Every row must be the same length, and it repeats sideways. Leave
`chart` out for the default pattern.

The plugin turns on the Markdown extensions, so a site doesn't list them.

## Home page

Put a `hero` in the front matter of `docs/index.md`:

```yaml
hero:
  title: Run your Volcano from Home Assistant
  text: One or two plain sentences.
  image: images/volcano.png # optional
  alt: What the image shows
  actions:
    - label: Install it
      url: install/
```

### A banner in layers

Give the hero `layers` in place of `image`, and it becomes a full-width banner
whose layers move at different speeds as the page scrolls:

```yaml
hero:
  title: |
    Beanie’s
    Home Assistant
  accent: Apps # optional last line, in the yarn color
  text: One or two plain sentences.
  size: [1945, 809] # of the pictures; 1942 x 809 when left out
  layers: # back to front, up to four
    - images/sky.webp
    - images/range.webp
    - images/forest.webp
    - images/cabin.webp
  actions:
    - label: See the apps
      url: "#apps"
```

The layers are pictures of the same size. Each one keeps everything below its
own skyline, so nothing shows when it sinks behind the next. Keep one object on
one layer. The words sit on the left, so put what matters on the right.

Set `--ground` in the site's CSS to the picture's darkest color. `--title-size`
and `--title-size-small` change the size of the title.

## Pictures in layers

A `bn-window` drifts a little in its frame as the page scrolls. Inside a link,
it zooms when somebody points at the link:

```html
<a href="apps/tonewatch/">
  <span class="bn-window" role="img" aria-label="The radio tower on the ridge">
    <img src="images/tonewatch-back.webp" alt="">
    <img src="images/tonewatch-mid.webp" alt="" style="transform-origin: 49% 94%">
    <img src="images/tonewatch-front.webp" alt="" style="transform-origin: 85% 94%">
  </span>
  ToneWatch
</a>
```

Use three layers, back to front. The frame is 8:5 and each layer has 7% of spare
picture on every side, so draw them at 730 x 456. `transform-origin` is the point
a layer grows from. Fill in what the front layers cover on the ones behind.

## On every site

- Buttons rise and catch the light. So does a My Home Assistant badge.
- The copy button shows a check mark once the text is copied.
- Links to a place on the page glide there.
- Nothing moves when a visitor asks for reduced motion.

To show a picture when somebody shares a link, set `card` and `card_alt` under
the `beanie` plugin. The picture is best at 1200 pixels wide.

```yaml
plugins:
  - beanie:
      yarn: lagoon
      card: images/card.jpg
      card_alt: A lit cabin by a lake at night
```

## Material for MkDocs ends in 2027

Material for MkDocs reaches end of life on May 5, 2027. Its successor is
[Zensical](https://zensical.org/). The look lives only in this repository, so
the move happens here once and not in every project.
