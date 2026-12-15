# Working on Dancheong with an AI agent

This file is for coding agents (Claude Code, Codex, Cursor) and for people
asking one to customize the theme. Everything lives in one file, `theme.css`.

## Where to change what

| You want to change | Edit | Section in `theme.css` |
|---|---|---|
| Any color, light or dark | the `--dc-*` triplet in `.theme-light` / `.theme-dark` | 1. TOKENS |
| Which Obsidian surface uses which color | the `--background-*`, `--text-*`, `--color-*` lines | 2. MAPPING |
| Accent pigment choices | `body.dc-accent-*` rules and the `dc-accent` option | 3. OPTIONS, `@settings` |
| Heading colors, title band | `4a`, `4b` | 4. FEATURES |
| Bases tables, groups, cards | `4c` | 4. FEATURES |
| Folder colors (by first digit of the folder name) | `4d` | 4. FEATURES |
| Callout colors per type | `4e` | 4. FEATURES |
| Body and heading typography | `4f` | 4. FEATURES |
| Rounded boxes for quotes, lists, code, tables | `4g` | 4. FEATURES |
| `[!tray]` / `[!stream]` timeline callouts | `4h` | 4. FEATURES |
| Done tasks (fade and strikethrough) | `4i` | 4. FEATURES |
| Heading letter-spacing, reading width | `4j` | 4. FEATURES |

Rules that keep the theme coherent:

- **Colors are defined once, in TOKENS, as `R, G, B` triplets.** Everywhere
  else uses `rgb(var(--dc-x))` or `rgba(var(--dc-x), a)`. Do not write a hex
  value outside TOKENS. Obsidian's `--color-*-rgb` variables are fed from the
  same triplets, so callouts and plugins that read them (terminal plugins
  such as O-Terminal read these) follow automatically.
- Every user-facing option is a Style Settings `class-toggle` or
  `class-select` on `body`, and the CSS checks for the class. With Style
  Settings absent, no class is set, so the default look must need no class.
- Keep the four sections in order. Add a new feature as `4d`, `4e`, ...

## Checks to run after every edit

```bash
python3 scripts/check-contrast.py        # WCAG AA 4.5:1 for text tokens; exits 1 on failure
scripts/dev-sync.sh <path-to-test-vault> # copies the theme; Obsidian reloads it live
```

Do not symlink the theme folder into a vault for development: Obsidian
loads a symlinked theme but does not hot-reload it.

## Not in scope for this theme

Terminal color presets. Terminal plugins that follow the theme read the
`--color-*-rgb` variables, which TOKENS already sets.
