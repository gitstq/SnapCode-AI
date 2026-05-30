"""
SnapCode-AI Screenshot Renderer - Generates HTML/CSS for beautiful code screenshots
Pure Python implementation with zero external dependencies
"""

import html
import os
from typing import Dict, List, Optional, Tuple

from .highlighter import SyntaxHighlighter
from .themes import Theme, ThemeEngine
from .presets import SocialPreset, SocialPresets


class ScreenshotRenderer:
    """Renders code into beautiful HTML/CSS screenshots"""

    # Window style options
    WINDOW_STYLES = {
        "macos": "macos",
        "windows": "windows",
        "linux": "linux",
        "none": "none",
    }

    def __init__(
        self,
        theme: Optional[str] = None,
        language: Optional[str] = None,
        window_style: str = "macos",
        title: str = "untitled",
        line_numbers: bool = True,
        highlight_lines: Optional[List[int]] = None,
        first_line: int = 1,
    ):
        self.theme = ThemeEngine.get(theme) if theme else ThemeEngine.get("catppuccin-mocha")
        self.language = language or "python"
        self.window_style = window_style
        self.title = title
        self.line_numbers = line_numbers
        self.highlight_lines = highlight_lines or []
        self.first_line = first_line
        self.highlighter = SyntaxHighlighter(self.language)

    def render_html(self, code: str, width: int = 800, height: Optional[int] = None) -> str:
        """Render code as a complete HTML page for screenshot"""
        highlighted = self.highlighter.highlight(code)
        lines = highlighted.split("\n")

        # Calculate dimensions
        theme = self.theme
        padding = theme.padding
        title_bar_height = 40 if self.window_style != "none" else 0
        line_height = int(theme.font_size * 1.6)
        code_height = len(lines) * line_height
        min_height = code_height + title_bar_height + padding * 2

        actual_height = max(height or min_height, min_height)

        # Generate line numbers
        line_nums_html = ""
        if self.line_numbers:
            nums = []
            for i, line in enumerate(lines):
                line_num = self.first_line + i
                highlight_class = " line-highlight" if line_num in self.highlight_lines else ""
                nums.append(
                    f'<span class="line-num{highlight_class}">{line_num}</span>'
                )
            line_nums_html = "\n".join(nums)

        # Generate code lines with highlight
        code_lines_html = ""
        for i, line in enumerate(lines):
            line_num = self.first_line + i
            highlight_class = " line-highlight" if line_num in self.highlight_lines else ""
            code_lines_html += f'<div class="code-line{highlight_class}">{line or " "}</div>\n'

        # Window controls
        controls_html = self._render_window_controls()

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SnapCode-AI Screenshot</title>
<style>
* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Fira+Code:wght@400;500;600;700&display=swap');

body {{
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 100vh;
    background: {theme.bg_gradient or theme.bg_color};
    font-family: {theme.font_family};
}}

.screenshot-container {{
    width: {width}px;
    min-height: {actual_height}px;
    padding: {padding}px;
    position: relative;
}}

.code-window {{
    background: {theme.window_bg};
    border-radius: {theme.border_radius}px;
    overflow: hidden;
    {"box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);" if theme.shadow else ""}
}}

.window-titlebar {{
    background: {theme.window_title_bg};
    padding: 12px 16px;
    display: flex;
    align-items: center;
    gap: 8px;
    min-height: {title_bar_height}px;
}}

.window-controls {{
    display: flex;
    gap: 8px;
}}

.window-control {{
    width: 12px;
    height: 12px;
    border-radius: 50%;
}}

.window-control.close {{ background: #ff5f57; }}
.window-control.minimize {{ background: #febc2e; }}
.window-control.maximize {{ background: #28c840; }}

.window-title {{
    flex: 1;
    text-align: center;
    color: {theme.window_title_color};
    font-size: 13px;
    font-weight: 500;
    opacity: 0.7;
    margin-right: 68px;
}}

.code-content {{
    display: flex;
    padding: 16px 0;
    font-size: {theme.font_size}px;
    line-height: {line_height}px;
    overflow-x: auto;
}}

.line-numbers {{
    padding: 0 16px;
    text-align: right;
    user-select: none;
    min-width: 48px;
    border-right: 1px solid rgba(255,255,255,0.06);
}}

.line-num {{
    display: block;
    color: {theme.line_number_color};
    font-size: {theme.font_size - 1}px;
    line-height: {line_height}px;
    opacity: 0.6;
}}

.code-area {{
    flex: 1;
    padding: 0 20px;
    overflow-x: auto;
    white-space: pre;
    color: {theme.code_color};
}}

.code-line {{
    min-height: {line_height}px;
    line-height: {line_height}px;
}}

.line-highlight {{
    background: rgba(255, 255, 255, 0.04);
    margin: 0 -20px;
    padding: 0 20px;
    display: block;
    border-left: 3px solid rgba(255, 255, 255, 0.15);
}}

/* Syntax Highlighting */
.hl-keyword {{ color: {theme.keyword_color}; font-weight: 500; }}
.hl-string {{ color: {theme.string_color}; }}
.hl-comment {{ color: {theme.comment_color}; font-style: italic; }}
.hl-number {{ color: {theme.number_color}; }}
.hl-builtin {{ color: {theme.builtin_color}; }}
.hl-function {{ color: {theme.function_color}; }}
.hl-type {{ color: {theme.type_color}; }}
.hl-operator {{ color: {theme.operator_color}; }}
.hl-decorator {{ color: {theme.decorator_color}; }}
</style>
</head>
<body>
<div class="screenshot-container">
    <div class="code-window">
        <div class="window-titlebar">
            {controls_html}
            <div class="window-title">{html.escape(self.title)}</div>
        </div>
        <div class="code-content">
            {"<div class='line-numbers'>" + line_nums_html + "</div>" if self.line_numbers else ""}
            <div class="code-area">
                {code_lines_html}
            </div>
        </div>
    </div>
</div>
</body>
</html>"""

    def _render_window_controls(self) -> str:
        """Render window control buttons"""
        if self.window_style == "none":
            return ""

        if self.window_style == "macos":
            return """<div class="window-controls">
                <div class="window-control close"></div>
                <div class="window-control minimize"></div>
                <div class="window-control maximize"></div>
            </div>"""
        elif self.window_style == "windows":
            return """<div class="window-controls">
                <div class="window-control minimize" style="background: transparent; border: 1.5px solid rgba(255,255,255,0.4); border-radius: 2px; width: 14px; height: 14px;"></div>
                <div class="window-control maximize" style="background: transparent; border: 1.5px solid rgba(255,255,255,0.4); border-radius: 2px; width: 14px; height: 14px;"></div>
                <div class="window-control close" style="background: transparent; border: 1.5px solid rgba(255,255,255,0.4); border-radius: 2px; width: 14px; height: 14px;"></div>
            </div>"""
        else:  # linux
            return """<div class="window-controls">
                <div class="window-control minimize" style="background: rgba(255,255,255,0.3); width: 14px; height: 14px; border-radius: 50%;"></div>
                <div class="window-control maximize" style="background: rgba(255,255,255,0.3); width: 14px; height: 14px; border-radius: 50%;"></div>
                <div class="window-control close" style="background: #ff5f57; width: 14px; height: 14px; border-radius: 50%;"></div>
            </div>"""

    def render_to_file(
        self,
        code: str,
        output_path: str,
        width: int = 800,
        height: Optional[int] = None,
        preset: Optional[str] = None,
    ) -> str:
        """Render code screenshot to HTML file"""
        if preset:
            sp = SocialPresets.get(preset)
            if sp:
                width = sp.width
                height = sp.height

        rendered = self.render_html(code, width, height)

        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(rendered)

        return output_path

    @staticmethod
    def export_to_png_html(code: str, theme_name: str = "catppuccin-mocha",
                           language: str = "python", width: int = 800,
                           height: Optional[int] = None) -> str:
        """Quick export: render code to HTML string"""
        renderer = ScreenshotRenderer(theme=theme_name, language=language)
        return renderer.render_html(code, width, height)
