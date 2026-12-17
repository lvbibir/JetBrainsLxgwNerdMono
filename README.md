# JetBrainsLxgwNerdMono

[English](README.md) | [中文](README_zh.md)

JetBrains Mono NerdFont + LXGW WenKai = 2:1 CJK Monospace Font + proportional family

## Features

- English characters and NerdFont icons from JetBrains Mono NerdFont
- CJK characters from LXGW WenKai GB Screen (Regular/Medium) and LXGW ZhenKai Slab GB (Bold)
- Two font families:
  - `JetBrainsLxgwNerdMono`: 2:1 CJK monospace; NerdFont icons scaled to CJK width (Powerline symbols keep original vertical bounds, regular icons scaled 1.4x and centered)
  - `JetBrainsLxgwNerd`: non-monospace variant preserving natural source glyph widths (UPM-normalized only, no 2:1 remapping or icon scaling)
- Perfect 2:1 width ratio in the monospace family (CJK 1200, English 600 FUnit)
- Styles: Regular, Medium, Italic, MediumItalic, Bold, BoldItalic
- YAML configuration support with CLI override
- Multi-weight Chinese font mapping (optional)

## Download

### Quick Selection

| Use Case | Download |
|----------|----------|
| 💻 **Local Install** (Monospace) | `JetBrainsLxgwNerdMono.zip` |
| 💻 **Local Install** (Proportional) | `JetBrainsLxgwNerd.zip` |
| 🌐 **Web Usage** (Monospace) | `JetBrainsLxgwNerdMono-split-woff2.zip` |
| 🌐 **Web Usage** (Proportional) | `JetBrainsLxgwNerd-split-woff2.zip` |
| 📄 **Single Weight Only** | Choose the corresponding `.ttf` file |

### File Description

#### `JetBrainsLxgwNerdMono.zip`
> **Monospace family (2:1)**

Contains 6 complete TTF font files with all weights, suitable for:
- ✅ VSCode / JetBrains IDE / Sublime Text and other editors
- ✅ Windows Terminal / iTerm2 / Alacritty and other terminals
- ✅ System-wide installation

Included weights: Regular, Medium, Italic, MediumItalic, Bold, BoldItalic

#### `JetBrainsLxgwNerdMono-split-woff2.zip`
> **Monospace web fonts**

WOFF2 format optimized with [cn-font-split](https://github.com/KonghaYao/cn-font-split), suitable for:
- ✅ Website/blog `@font-face` references
- ✅ On-demand loading of CJK character subsets
- ✅ Web projects requiring optimal loading performance

Includes `all.css` for importing all weights at once

#### `JetBrainsLxgwNerd.zip`
> **Proportional family**

Contains 6 complete TTF font files (`JetBrainsLxgwNerd-*.ttf`) for the non-monospace variant with natural glyph widths.

#### `JetBrainsLxgwNerd-split-woff2.zip`
> **Proportional web fonts**

WOFF2 web font subsets for the proportional family, with `all.css` for importing all weights.

#### Single Font Files (`.ttf`)

If you only need a specific weight, download the corresponding file directly (the proportional family uses the same styles with `JetBrainsLxgwNerd-<Style>.ttf` filenames):

| File | Weight | Use Case |
|------|--------|----------|
| `JetBrainsLxgwNerdMono-Regular.ttf` | Regular | Daily coding (Recommended) |
| `JetBrainsLxgwNerdMono-Medium.ttf` | Medium | Prefer slightly bolder font |
| `JetBrainsLxgwNerdMono-Bold.ttf` | Bold | Headings/emphasis |
| `JetBrainsLxgwNerdMono-Italic.ttf` | Italic | Comments/variables |
| `JetBrainsLxgwNerdMono-MediumItalic.ttf` | Medium Italic | - |
| `JetBrainsLxgwNerdMono-BoldItalic.ttf` | Bold Italic | - |

## Quick Start

### Using uv (Recommended)

```bash
# Install dependencies
uv sync

# Build all styles (both JetBrainsLxgwNerdMono and JetBrainsLxgwNerd)
uv run python build.py

# Font Splitting (Web Fonts)
# Splits output/fonts -> output/split and output/proportional/fonts -> output/proportional/split
uv run python split.py
```

### Using Docker

```bash
# Build image
docker build -t jetbrains-lxgw-nerd-mono .

# Run build
docker run --rm \
    -v $(pwd)/fonts:/app/fonts \
    -v $(pwd)/output:/app/output \
    jetbrains-lxgw-nerd-mono

# Build specific styles
docker run --rm \
    -v $(pwd)/fonts:/app/fonts \
    -v $(pwd)/output:/app/output \
    jetbrains-lxgw-nerd-mono --styles Regular,Medium
```

## Release Packaging

```bash
# Build fonts
uv run python build.py

# Split web fonts (requires cn-font-split, Node.js >= 22)
uv run python split.py

# Package release assets
(cd output/fonts && zip -j ../../JetBrainsLxgwNerdMono.zip *.ttf)
(cd output/proportional/fonts && zip -j ../../../JetBrainsLxgwNerd.zip *.ttf)
(cd output/split && zip -r ../../JetBrainsLxgwNerdMono-split-woff2.zip .)
(cd output/proportional/split && zip -r ../../../JetBrainsLxgwNerd-split-woff2.zip .)
```

Then upload all four archives and the individual `.ttf` files to the GitHub release.

## Source Fonts

Place the following fonts in the `fonts/` directory:

### JetBrains Mono NerdFont (v3.5.1)

Download from [Nerd Fonts release](https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/JetBrainsMono.zip), extract and place these files:

- `JetBrainsMonoNLNerdFontMono-Regular.ttf`
- `JetBrainsMonoNLNerdFontMono-Medium.ttf`
- `JetBrainsMonoNLNerdFontMono-Italic.ttf`
- `JetBrainsMonoNLNerdFontMono-MediumItalic.ttf`
- `JetBrainsMonoNLNerdFontMono-Bold.ttf`
- `JetBrainsMonoNLNerdFontMono-BoldItalic.ttf`

### LXGW WenKai Mono GB Screen (v1.530, monospace)

Download directly: [LXGWWenKaiMonoGBScreen.ttf](https://github.com/lxgw/LxgwWenKai-Screen/releases/download/v1.530/LXGWWenKaiMonoGBScreen.ttf)

- `LXGWWenKaiMonoGBScreen.ttf` - Used for monospace Regular/Italic/Medium/MediumItalic styles

### LXGW WenKai GB Screen (v1.530, proportional)

Download directly: [LXGWWenKaiGBScreen.ttf](https://github.com/lxgw/LxgwWenKai-Screen/releases/download/v1.530/LXGWWenKaiGBScreen.ttf)

- `LXGWWenKaiGBScreen.ttf` - Used for proportional Regular/Italic/Medium/MediumItalic styles

### LXGW ZhenKai Slab GB (v0.828, for Bold weights)

Download directly: [LXGWZhenKaiSlabGB-Regular.ttf](https://github.com/lxgw/LxgwZhenKai/releases/download/v0.828/LXGWZhenKaiSlabGB-Regular.ttf)

- `LXGWZhenKaiSlabGB-Regular.ttf` - Used for Bold/BoldItalic styles to provide heavier CJK strokes

## Output

- Monospace fonts: `output/fonts/`
- Proportional fonts: `output/proportional/fonts/`
- Split monospace web fonts: `output/split/`
- Split proportional web fonts: `output/proportional/split/`

## Font Splitting (Web Fonts)

The project includes a `split.py` script that uses [cn-font-split](https://github.com/KonghaYao/cn-font-split) to split fonts into woff2 subsets for web delivery:

```bash
# Install cn-font-split (requires Node.js >= 22)
npm install -g cn-font-split

# Run split script (splits all configured families)
uv run python split.py

# Custom directories
uv run python split.py --input-dir my_fonts --output-dir my_split_fonts
```

Output structure:

```
output/split/                       # JetBrainsLxgwNerdMono (monospace)
├── all.css                  # Merged CSS importing all fonts
├── JetBrainsLxgwNerdMono-Regular/
│   ├── result.css           # Single font CSS
│   ├── index.html           # Test page (contains splitting report)
│   └── *.woff2              # Font subsets
└── ...
output/proportional/split/          # JetBrainsLxgwNerd (proportional)
├── all.css
├── JetBrainsLxgwNerd-Regular/
│   ├── result.css
│   ├── index.html
│   └── *.woff2
└── ...
```

After splitting, you can open `output/split/<FontName>/index.html` to view the splitting report and preview the font.

> **Note**: Due to browser CORS policies, directly opening `index.html` may fail to load font files or JSON reports. Please use a local HTTP server:
>
> ```bash
> uv run python -m http.server 8000
> # Visit http://localhost:8000/output/split/<FontName>/index.html
> ```

## 2:1 Ratio Verification

To verify the perfect 2:1 width ratio between CJK and English characters:

```bash
# Open verification page in browser
uv run python -m http.server 8000
# Then visit http://localhost:8000/verify-2-1.html
```

The verification page supports switching between different font weights using the dropdown menu.

For split web fonts, please visit `http://localhost:8000/verify-2-1-split.html`.

Access the pages through the local HTTP server above; opening them directly via `file://` is blocked by browser CORS policies when loading the manifest and fonts.

To preview the proportional family (`JetBrainsLxgwNerd`), visit `http://localhost:8000/preview-proportional.html`.

![2:1 Ratio Verification](resources/2-1.png)

The vertical bars (`|`) should align perfectly across all lines, demonstrating that each CJK character occupies exactly twice the width of an English character. This verification applies to the monospace family; the proportional family intentionally preserves natural widths instead of a 2:1 grid.

## Command Line Options

### Build Script (build.py)

```
usage: build.py [-h] [--config CONFIG] [--styles STYLES] [--fonts-dir FONTS_DIR]
                [--output-dir OUTPUT_DIR] [--parallel PARALLEL]

options:
  --config CONFIG         Path to config.yaml (default: config.yaml)
  --styles STYLES         Comma-separated styles (default: from config)
  --fonts-dir FONTS_DIR   Source fonts directory (default: fonts/)
  --output-dir OUTPUT_DIR Output directory for monospace family (default: output/fonts/)
  --parallel PARALLEL     Parallel workers (default: 1)
```

Configuration priority: CLI args > config.yaml > defaults

## Configuration

The `config.yaml` file provides centralized configuration for the build process:

```yaml
# Font metadata
font:
  family_name: "JetBrainsLxgwNerdMono"
  version: "1.4"
  author: "lvbibir"
  copyright: "Copyright (c) 2024 lvbibir"
  description: "JetBrains Mono NerdFont + LXGW WenKai Mono merged font with 2:1 CJK ratio."
  url: "https://github.com/lvbibir/JetBrainsLxgwNerdMono"
  license: "This font is licensed under the SIL Open Font License, Version 1.1."
  license_url: "https://openfontlicense.org"

# Source fonts directory
fonts_dir: "fonts"

# Styles configuration
styles:
  Regular:
    en_font: "JetBrainsMonoNLNerdFontMono-Regular.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen.ttf"
    cn_font_proportional: "LXGWWenKaiGBScreen.ttf"
    display_name: "Regular"
  # ... other styles

# Build options
build:
  styles: "Regular,Medium,Italic,MediumItalic,Bold,BoldItalic"
  output_dir: "output/fonts"
  parallel: 6

# Non-monospace variant
proportional:
  family_name: "JetBrainsLxgwNerd"
  output_dir: "output/proportional/fonts"
  description: "JetBrains Mono NerdFont + LXGW WenKai GB merged proportional font."

# Glyph width configuration (2:1 ratio, monospace variant only)
width:
  en_width: 600
  cn_width: 1200
  # CJK visual scale factor (1.0 = no extra scaling, 1.08 = 8% larger)
  visual_scale: 1.08
```

### Multi-Weight Chinese Font Example

For Chinese fonts with multiple weights, specify different `cn_font` for each style:

```yaml
styles:
  Regular:
    en_font: "JetBrainsMonoNLNerdFontMono-Regular.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen-Regular.ttf"
    display_name: "Regular"
  Medium:
    en_font: "JetBrainsMonoNLNerdFontMono-Medium.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen-Medium.ttf"
    display_name: "Medium"
  Bold:
    en_font: "JetBrainsMonoNLNerdFontMono-Bold.ttf"
    cn_font: "LXGWWenKaiMonoGBScreen-Medium.ttf"  # Fallback to Medium
    display_name: "Bold"
```

### Split Script (split.py)

```
usage: split.py [-h] [--config CONFIG] [--input-dir INPUT_DIR]
                [--output-dir OUTPUT_DIR]

options:
  --config CONFIG         Path to config.yaml (default: config.yaml)
  --input-dir INPUT_DIR   Input directory (default: all configured variants)
  --output-dir OUTPUT_DIR Output directory (default: output/split)
```

## Project Structure

```
.
├── fonts/                  # Source fonts
├── output/                 # Output directory
│   ├── fonts/              # Generated monospace TTF fonts
│   │   └── fonts-manifest.json  # Font metadata for verification pages
│   ├── proportional/
│   │   ├── fonts/          # Generated proportional TTF fonts
│   │   │   └── fonts-manifest.json
│   │   └── split/          # Generated proportional Web fonts (WOFF2)
│   └── split/              # Generated monospace Web fonts (WOFF2)
├── src/
│   ├── __init__.py
│   ├── config.py           # Font configuration
│   ├── merge.py            # Core merge logic
│   └── utils.py            # Utility functions
├── build.py                # Main build script
├── split.py                # Font splitting script
├── config.yaml             # Build configuration
├── pyproject.toml          # Python project config
├── Dockerfile              # Docker build
└── README.md
```

## Acknowledgments

- [maple-font](https://github.com/subframe7536/maple-font): Implementation reference and inspiration
- [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts): Developer icons
- [LXGW WenKai](https://github.com/lxgw/LxgwWenKai): Source CJK font for Regular/Medium weights
- [LXGW ZhenKai](https://github.com/lxgw/LxgwZhenKai): Source CJK font for Bold weights
- [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono): Source English font
- [cn-font-split](https://github.com/KonghaYao/cn-font-split): Web font splitting tool

## License

This project is for personal use. Please check the licenses of the source fonts:

- JetBrains Mono: OFL-1.1
- LXGW WenKai: OFL-1.1
- LXGW ZhenKai: OFL-1.1
- Nerd Fonts: MIT
