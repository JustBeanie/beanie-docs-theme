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

## Material for MkDocs ends in 2027

Material for MkDocs reaches end of life on May 5, 2027. Its successor is
[Zensical](https://zensical.org/). The look lives only in this repository, so
the move happens here once and not in every project.
