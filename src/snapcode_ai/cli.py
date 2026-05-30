"""
SnapCode-AI CLI - Command Line Interface
Zero external dependencies, pure Python standard library
"""

import argparse
import os
import sys
from typing import Optional

from . import __version__
from .highlighter import SyntaxHighlighter
from .themes import ThemeEngine
from .presets import SocialPresets
from .renderer import ScreenshotRenderer
from .webui import WebUIServer


def cmd_screenshot(args):
    """Generate a code screenshot"""
    # Read code from file or stdin
    if args.file:
        if args.file == "-":
            code = sys.stdin.read()
        else:
            with open(args.file, "r", encoding="utf-8") as f:
                code = f.read()
    elif args.code:
        code = args.code
    else:
        print("❌ Error: Please provide code via --code or --file")
        sys.exit(1)

    # Parse highlight lines
    highlight_lines = []
    if args.highlight:
        for part in args.highlight.split(","):
            if "-" in part:
                start, end = part.split("-")
                highlight_lines.extend(range(int(start), int(end) + 1))
            else:
                highlight_lines.append(int(part))

    # Determine output path
    output = args.output or "screenshot.html"
    if not output.endswith(".html"):
        output += ".html"

    # Get preset dimensions
    width = args.width or 800
    height = args.height or None

    if args.preset:
        preset = SocialPresets.get(args.preset)
        if preset:
            width = preset.width
            height = preset.height
        else:
            print(f"⚠️  Warning: Unknown preset '{args.preset}', using default dimensions")

    # Create renderer and generate
    renderer = ScreenshotRenderer(
        theme=args.theme,
        language=args.language,
        title=args.title,
        line_numbers=not args.no_line_numbers,
        highlight_lines=highlight_lines,
        first_line=args.first_line,
        window_style=args.window_style,
    )

    output_path = renderer.render_to_file(code, output, width, height)
    print(f"✅ Screenshot saved to: {output_path}")
    print(f"   Theme: {args.theme}")
    print(f"   Language: {args.language}")
    print(f"   Dimensions: {width}×{height or 'auto'}")
    if args.preset:
        print(f"   Preset: {args.preset}")


def cmd_web(args):
    """Launch the Web UI"""
    server = WebUIServer(host=args.host, port=args.port)
    server.start(blocking=True)


def cmd_themes(args):
    """List available themes"""
    themes = ThemeEngine.list_themes()
    print(f"\n🎨 Available Themes ({len(themes)} total):\n")
    print(f"  {'Name':<25} {'Display Name':<30}")
    print(f"  {'─' * 25} {'─' * 30}")
    for name, theme in themes.items():
        print(f"  {name:<25} {theme.display_name}")
    print()


def cmd_presets(args):
    """List available social media presets"""
    presets = SocialPresets.list_presets()
    print(f"\n📐 Available Social Presets ({len(presets)} total):\n")
    print(f"  {'Name':<20} {'Display':<20} {'Size':<15} {'Ratio'}")
    print(f"  {'─' * 20} {'─' * 20} {'─' * 15} {'─' * 10}")
    for name, preset in presets.items():
        print(f"  {name:<20} {preset.icon} {preset.display_name:<16} {preset.width}×{preset.height:<10} {preset.aspect_ratio}")
    print()


def cmd_languages(args):
    """List supported languages"""
    langs = SyntaxHighlighter.supported_languages()
    print(f"\n🌐 Supported Languages ({len(langs)} total):\n")
    # Group by category
    categories = {
        "Popular": ["python", "javascript", "typescript", "go", "rust", "java"],
        "Web": ["html", "css", "json", "yaml", "markdown"],
        "Systems": ["c", "cpp", "ruby", "php", "swift", "kotlin"],
        "Data": ["sql", "bash", "dockerfile"],
    }
    for cat, cat_langs in categories.items():
        available = [l for l in cat_langs if l in langs]
        if available:
            print(f"  📂 {cat}: {', '.join(available)}")
    print(f"\n  📂 Aliases: js, ts, py, rb, rs, sh, shell, golang, jsx, tsx, md, yml\n")


def cmd_version(args):
    """Show version info"""
    print(f"\n🎨 SnapCode-AI v{__version__}")
    print(f"   AI-Powered Code Screenshot Beautification Engine")
    print(f"   Zero core dependencies • 20+ themes • 20+ languages • 20+ presets\n")


def main():
    parser = argparse.ArgumentParser(
        prog="snapcode",
        description="🎨 SnapCode-AI - AI-Powered Code Screenshot Beautification & Social Sharing Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  snapcode screenshot --code "print('hello')" --theme dracula
  snapcode screenshot -f main.py --theme tokyo-night --preset twitter-x
  snapcode screenshot -f app.ts --language typescript --highlight 1-5,10
  snapcode web --port 8080
  snapcode themes
  snapcode presets
  snapcode languages
        """,
    )

    parser.add_argument("-v", "--version", action="store_true", help="Show version info")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # screenshot command
    screenshot_parser = subparsers.add_parser("screenshot", help="Generate a code screenshot")
    screenshot_parser.add_argument("-f", "--file", help="Input code file path (use - for stdin)")
    screenshot_parser.add_argument("-c", "--code", help="Code string to screenshot")
    screenshot_parser.add_argument("-o", "--output", help="Output HTML file path (default: screenshot.html)")
    screenshot_parser.add_argument("-t", "--theme", default="catppuccin-mocha", help="Theme name (default: catppuccin-mocha)")
    screenshot_parser.add_argument("-l", "--language", default="python", help="Programming language (default: python)")
    screenshot_parser.add_argument("--title", default="untitled", help="Window title (default: untitled)")
    screenshot_parser.add_argument("--width", type=int, help="Image width in pixels")
    screenshot_parser.add_argument("--height", type=int, help="Image height in pixels (0=auto)")
    screenshot_parser.add_argument("--preset", help="Social media preset name")
    screenshot_parser.add_argument("--highlight", help="Lines to highlight (e.g. 1-5,10,15)")
    screenshot_parser.add_argument("--first-line", type=int, default=1, help="First line number (default: 1)")
    screenshot_parser.add_argument("--no-line-numbers", action="store_true", help="Hide line numbers")
    screenshot_parser.add_argument("--window-style", default="macos", choices=["macos", "windows", "linux", "none"], help="Window style (default: macos)")

    # web command
    web_parser = subparsers.add_parser("web", help="Launch the interactive Web UI")
    web_parser.add_argument("--host", default="127.0.0.1", help="Host address (default: 127.0.0.1)")
    web_parser.add_argument("--port", type=int, default=8964, help="Port number (default: 8964)")

    # themes command
    subparsers.add_parser("themes", help="List available themes")

    # presets command
    subparsers.add_parser("presets", help="List available social media presets")

    # languages command
    subparsers.add_parser("languages", help="List supported languages")

    # version command
    subparsers.add_parser("version", help="Show version info")

    args = parser.parse_args()

    if args.version:
        cmd_version(args)
    elif args.command == "screenshot":
        cmd_screenshot(args)
    elif args.command == "web":
        cmd_web(args)
    elif args.command == "themes":
        cmd_themes(args)
    elif args.command == "presets":
        cmd_presets(args)
    elif args.command == "languages":
        cmd_languages(args)
    elif args.command == "version":
        cmd_version(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
