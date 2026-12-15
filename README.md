# Dancheong

An Obsidian theme with a palette drawn from **dancheong** (단청), the painted patterns on the eaves of Korean palaces and temples. Five pigments carry the accents; the page stays quiet ink on paper.

![Dancheong in light and dark mode](docs/split.png)

## Install

Until the theme is listed in Obsidian's community themes:

1. Download `theme.css` and `manifest.json` from this repository.
2. Put them in `<your vault>/.obsidian/themes/Dancheong/`.
3. In Obsidian, open **Settings → Appearance → Themes** and choose **Dancheong**.

The options below need the [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) plugin. Without it, the theme uses the defaults.

## Features

| Feature | What it does |
|---|---|
| Pigment palette | Vermilion, red-brown, yellow, verdigris, blue-green, indigo, purple and rouge pink, tuned for light and dark mode. Every text color passes WCAG AA (4.5:1) on the page background. |
| Dancheong band | A five-pigment line under the inline title. |
| Rainbow folders | A top-level folder takes its pigment from the first digit of its name (`0.` to `5.`), which fits PARA-style vaults. |
| Callout pigments | Built-in callout types each get their own pigment. |
| Block boxes | Quotes, nested lists, task lists, code, callouts and tables sit in the same rounded box. |
| Timeline callouts | `> [!stream]` draws its list as beads on one vertical line, for a time log. |
| Done tasks | Checked tasks fade to muted ink with a strikethrough, links included, in reading view, live preview and source mode. |
| Bases | Table headers, groups and cards follow the palette. |
| Typography | Proportional body text, tight headings close to body size, and a 760px reading column. |

## Style Settings options

| Option | Default |
|---|---|
| Accent pigment: Juhong (vermilion), Noerok (verdigris green), Samcheong (indigo blue), or follow Obsidian's accent | Juhong |
| Five-pigment headings | Off |
| Hide dancheong band | Off |
| Plain folders | Off |
| Obsidian default callouts | Off |
| Monospace body text | Off |
| No block boxes | Off |
| Keep done tasks bright | Off |
| Plain Bases | Off |
| Striped table rows | Off |

## Dark mode

![Dancheong in dark mode](docs/dark.png)

## Customizing

All colors are defined once, as `R, G, B` triplets in the TOKENS section of `theme.css`. See [AGENTS.md](AGENTS.md) for where each feature lives and the checks to run after an edit (`python3 scripts/check-contrast.py`).

## License

[MIT](LICENSE)
