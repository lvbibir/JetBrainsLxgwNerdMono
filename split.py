import argparse
import re
import sys
import json
import shutil
import subprocess
import logging
from pathlib import Path
from typing import List, Optional

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from build import get_config_value, load_config

logger = logging.getLogger(__name__)

# Mapping from style key to display name for local() matching
STYLE_DISPLAY_NAMES = {
    "Regular": "Regular",
    "Medium": "Medium",
    "Italic": "Italic",
    "MediumItalic": "Medium Italic",
    "Bold": "Bold",
    "BoldItalic": "Bold Italic",
}

# All supported style keys, sorted by length descending for matching
STYLE_KEYS = ["MediumItalic", "BoldItalic", "Medium", "Italic", "Bold", "Regular"]


def check_cn_font_split_installed() -> bool:
    """Check if cn-font-split is installed."""
    return shutil.which("cn-font-split") is not None


def enhance_local_font_matching(css_path: Path, family_name: str, style_key: str) -> None:
    """Enhance local() values in CSS for better local font matching.

    Browsers may use different font names for local() matching:
    - Family name: "JetBrainsLxgwNerdMono"
    - Full name: "JetBrainsLxgwNerdMono Regular"
    - PostScript name: "JetBrainsLxgwNerdMono-Regular"

    This function replaces single local() with multiple local() values.
    """
    if not css_path.exists():
        logger.warning(f"CSS file not found: {css_path}")
        return

    display_name = STYLE_DISPLAY_NAMES.get(style_key, "Regular")
    # PostScript name uses hyphen, no space
    postscript_name = f"{family_name}-{style_key}"
    # Full name uses space
    full_name = f"{family_name} {display_name}"

    # Build replacement with multiple local() values
    # Order: PostScript name first (most specific), then full name, then family name
    local_values = f'local("{postscript_name}"),local("{full_name}"),local("{family_name}")'

    content = css_path.read_text(encoding="utf-8")

    # Replace local("FamilyName") with multiple local() values
    # Pattern matches: local("FamilyName"),url(
    pattern = rf'local\("{re.escape(family_name)}"\),url\('
    replacement = f'{local_values},url('

    new_content = re.sub(pattern, replacement, content)

    if new_content != content:
        css_path.write_text(new_content, encoding="utf-8")
        logger.info(f"Enhanced local() matching in {css_path.name}")


def split_font(
    font_path: Path,
    output_base_dir: Path,
    family_name: str,
    test_html: bool = True,
) -> Path:
    """Split a single font file using cn-font-split.

    Args:
        font_path: Path to the font file
        output_base_dir: Base directory for output (e.g., output/split)
        family_name: Font family name used in CSS
        test_html: Whether to generate a test HTML file

    Returns:
        Path to the output directory for this font
    """
    if not check_cn_font_split_installed():
        raise RuntimeError(
            "cn-font-split is not installed. Please run 'npm install -g cn-font-split' first (requires Node.js >= 22)."
        )

    font_name = font_path.stem
    output_dir = output_base_dir / font_name

    # Determine font weight and style for CSS
    style_key = None
    # Use pre-sorted style keys (longest first) to ensure proper matching
    for key in STYLE_KEYS:
        if key in font_name:
            style_key = key
            break

    # Default values
    font_weight = "400"
    font_style = "normal"

    if style_key:
        if "Bold" in style_key:
            font_weight = "700"
        elif "Medium" in style_key:
            font_weight = "500"
        if "Italic" in style_key:
            font_style = "italic"

    logger.info(f"Splitting font: {font_path}")
    logger.info(f"Output directory: {output_dir}")

    cmd = [
        "cn-font-split",
        "run",
        "-i", str(font_path),
        "-o", str(output_dir),
        "--css.fontFamily", family_name,
        "--css.fontWeight", font_weight,
        "--css.fontStyle", font_style,
        "--css.fontDisplay", "swap",
        "--renameOutputFont", "[index].[ext]",
        "--testHtml", str(test_html).lower(),
    ]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        logger.info(f"Successfully split {font_name}")
    except subprocess.CalledProcessError as e:
        logger.error(f"Failed to split {font_name}: {e.stderr}")
        raise

    # Enhance local() matching in generated CSS
    css_path = output_dir / "result.css"
    enhance_local_font_matching(css_path, family_name, style_key or "Regular")

    return output_dir


def generate_merged_css(split_dirs: List[Path], output_file: Path) -> None:
    """Generate a merged CSS file that imports all font subsets.

    This function reads the result.css from each split directory and creates a new
    CSS file that imports them.
    """
    logger.info(f"Generating merged CSS: {output_file}")

    import_statements = []

    for split_dir in split_dirs:
        css_file = split_dir / "result.css"
        if not css_file.exists():
            logger.warning(f"CSS file not found: {css_file}")
            continue

        font_name = split_dir.name
        # Use relative path for import
        import_path = f"./{font_name}/result.css"
        import_statements.append(f'@import "{import_path}";')

    output_file.write_text("\n".join(import_statements), encoding="utf-8")
    logger.info("Merged CSS generated successfully")


def split_all_fonts(
    input_dir: Path,
    output_dir: Path,
    family_name: str,
) -> None:
    """Split all fonts in the input directory.

    Args:
        input_dir: Directory containing font files (e.g., output/fonts)
        output_dir: Base directory for split output (e.g., output/split)
        family_name: Font family name used in CSS
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    font_files = sorted(input_dir.glob("*.ttf"))
    if not font_files:
        logger.warning(f"No .ttf files found in {input_dir}")
        return

    split_dirs = []
    for font_file in font_files:
        try:
            split_dir = split_font(font_file, output_dir, family_name)
            split_dirs.append(split_dir)
        except Exception as e:
            logger.error(f"Error processing {font_file}: {e}")

    # Generate merged CSS
    if split_dirs:
        generate_merged_css(split_dirs, output_dir / "all.css")


def resolve_family_name(input_dir: Path, fallback: str) -> str:
    """Read family name from build manifest, falling back to config value."""
    manifest_path = input_dir / "fonts-manifest.json"
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest.get("family_name"):
                return manifest["family_name"]
        except (OSError, json.JSONDecodeError) as e:
            logger.warning(f"Failed to read manifest {manifest_path}: {e}")
    return fallback


def main():
    parser = argparse.ArgumentParser(
        description="Split fonts for web use using cn-font-split",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).parent / "config.yaml",
        help="Path to config.yaml (default: config.yaml)",
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=None,
        help="Input directory with built fonts (default: all configured variants)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Output directory for split fonts (default: output/split)",
    )

    args = parser.parse_args()

    # Configure logging
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    yaml_config = load_config(args.config)
    mono_family = (
        get_config_value(yaml_config, "font", "family_name")
        or "JetBrainsLxgwNerdMono"
    )

    targets = []
    if args.input_dir or args.output_dir:
        input_dir = args.input_dir or Path(
            get_config_value(yaml_config, "build", "output_dir") or "output/fonts"
        )
        output_dir = args.output_dir or Path("output/split")
        targets.append(
            (input_dir, output_dir, resolve_family_name(input_dir, mono_family))
        )
    else:
        mono_input_dir = Path(
            get_config_value(yaml_config, "build", "output_dir") or "output/fonts"
        )
        targets.append(
            (
                mono_input_dir,
                mono_input_dir.parent / "split",
                resolve_family_name(mono_input_dir, mono_family),
            )
        )

        proportional_cfg = get_config_value(yaml_config, "proportional") or {}
        if proportional_cfg:
            proportional_input_dir = Path(
                proportional_cfg.get("output_dir") or "output/proportional/fonts"
            )
            proportional_family = (
                proportional_cfg.get("family_name") or "JetBrainsLxgwNerd"
            )
            targets.append(
                (
                    proportional_input_dir,
                    proportional_input_dir.parent / "split",
                    resolve_family_name(
                        proportional_input_dir, proportional_family
                    ),
                )
            )

    try:
        for input_dir, output_dir, family_name in targets:
            print(f"\nSplitting fonts for {family_name}...")
            split_all_fonts(input_dir, output_dir, family_name)
            print(f"Fonts split successfully! Output: {output_dir}")
    except Exception as e:
        print(f"Error splitting fonts: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
