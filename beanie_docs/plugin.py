"""Sets up what every JustBeanie docs site shares.

A site picks a yarn and a knitting chart; the Markdown extensions, the colors
and the knitted band all come from here, so the sites cannot drift apart.
"""

from __future__ import annotations

from urllib.parse import quote

from material.extensions.emoji import to_svg, twemoji
from mkdocs.config import base, config_options
from mkdocs.config.defaults import MkDocsConfig
from mkdocs.exceptions import PluginError
from mkdocs.plugins import BasePlugin
from mkdocs.structure.pages import Page

# Yarn name -> (main color, light color for links and active text).
YARNS = {
    "ember": ("#f07a3c", "#ffb48a"),
    "marigold": ("#e8b339", "#f7d583"),
    "moss": ("#7fae5a", "#b5d899"),
    "lagoon": ("#3fb0ac", "#8fdcd8"),
    "sky": ("#5a9be6", "#a5cbf7"),
    "heather": ("#a883dd", "#d0b8f4"),
    "berry": ("#df5f86", "#f6a5be"),
}

# A chart is read like a real one: each character is a stitch. "#" is the main
# yarn, "o" the light yarn, and "." the background.
DEFAULT_CHART = """
################
................
..o.....o.....o.
.ooo...ooo...ooo
..o.....o.....o.
................
#.#.#.#.#.#.#.#.
"""

EXTENSIONS: dict[str, dict[str, object]] = {
    "admonition": {},
    "attr_list": {},
    "md_in_html": {},
    "tables": {},
    "toc": {"permalink": True},
    "pymdownx.details": {},
    "pymdownx.emoji": {"emoji_index": twemoji, "emoji_generator": to_svg},
    "pymdownx.highlight": {"anchor_linenums": True},
    "pymdownx.superfences": {},
    "pymdownx.tabbed": {"alternate_style": True},
}

STITCH_WIDTH = 12
STITCH_HEIGHT = 10


def _stitch(column: int, row: int) -> str:
    """Return the path of one knit stitch: two leaning loops that form a V."""
    x, y = column * STITCH_WIDTH, row * STITCH_HEIGHT
    return (
        f"M{x + 6} {y + 13}C{x + 1} {y + 10} {x} {y + 5} {x + 1} {y + 1}"
        f"C{x + 5} {y + 3} {x + 6} {y + 8} {x + 6} {y + 13}"
        f"C{x + 6} {y + 8} {x + 7} {y + 3} {x + 11} {y + 1}"
        f"C{x + 12} {y + 5} {x + 11} {y + 10} {x + 6} {y + 13}Z"
    )


def knit(chart: str, main: str, light: str) -> tuple[str, int, int]:
    """Knit a chart into a repeating SVG tile; return it with its size."""
    rows = chart.split()
    if not rows or len({len(row) for row in rows}) != 1:
        raise PluginError("beanie: every row of the chart must be the same length")
    if unknown := set("".join(rows)) - set("#o."):
        raise PluginError(f"beanie: unknown stitches in the chart: {sorted(unknown)}")
    yarns = {"#": main, "o": light, ".": "#30354d"}
    paths = "".join(
        f'<path fill="{color}" d="'
        + "".join(
            _stitch(column, index)
            for index, row in enumerate(rows)
            for column, stitch in enumerate(row)
            if stitch == symbol
        )
        + '"/>'
        for symbol, color in yarns.items()
    )
    width, height = len(rows[0]) * STITCH_WIDTH, len(rows) * STITCH_HEIGHT
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}">{paths}</svg>'
    )
    return "data:image/svg+xml," + quote(svg), width, height


class BeanieConfig(base.Config):
    """What a site can choose."""

    yarn = config_options.Choice(tuple(YARNS), default="ember")
    chart = config_options.Type(str, default=DEFAULT_CHART)
    card = config_options.Type(str, default="")
    card_alt = config_options.Type(str, default="")


class BeaniePlugin(BasePlugin[BeanieConfig]):
    """Apply the shared setup to a site."""

    def on_page_context(self, context, page: Page, config: MkDocsConfig, nav):
        """Stop on a banner that motion.js could not move."""
        layers = (page.meta.get("hero") or {}).get("layers") or []
        if len(layers) > 4:
            raise PluginError("beanie: a banner can have at most four layers")
        return context

    def on_config(self, config: MkDocsConfig) -> MkDocsConfig:
        """Add the shared extensions and hand the colors to the templates."""
        if config.theme.name != "beanie":
            raise PluginError("beanie: set `theme: name: beanie` as well")
        for name, options in EXTENSIONS.items():
            if name not in config.markdown_extensions:
                config.markdown_extensions.append(name)
            config.mdx_configs[name] = {
                **options,
                **(config.mdx_configs.get(name) or {}),
            }
        if self.config.card and not (config.site_url and self.config.card_alt):
            raise PluginError("beanie: `card` also needs `card_alt` and the site's `site_url`")
        main, light = YARNS[self.config.yarn]
        tile, width, height = knit(self.config.chart, main, light)
        config.extra["beanie"] = {
            "main": main,
            "light": light,
            "tile": tile,
            "width": width,
            "height": height,
            "card": self.config.card,
            "card_alt": self.config.card_alt,
        }
        return config
