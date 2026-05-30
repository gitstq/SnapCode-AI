"""
SnapCode-AI Theme Engine - Built-in themes for code screenshot beautification
20+ beautiful themes with zero external dependencies
"""

from typing import Dict, Optional


class Theme:
    """Represents a visual theme for code screenshots"""

    def __init__(
        self,
        name: str,
        display_name: str,
        bg_color: str,
        bg_gradient: Optional[str] = None,
        window_bg: str = "#1e1e2e",
        window_title_bg: str = "#181825",
        window_title_color: str = "#cdd6f4",
        window_controls: str = "macos",
        padding: int = 40,
        border_radius: int = 12,
        shadow: bool = True,
        line_numbers: bool = True,
        line_number_color: str = "#585b70",
        font_family: str = "JetBrains Mono, Fira Code, Consolas, monospace",
        font_size: int = 14,
        code_color: str = "#cdd6f4",
        keyword_color: str = "#cba6f7",
        string_color: str = "#a6e3a1",
        comment_color: str = "#6c7086",
        number_color: str = "#fab387",
        builtin_color: str = "#f9e2af",
        function_color: str = "#89b4fa",
        type_color: str = "#f9e2af",
        operator_color: str = "#89dceb",
        decorator_color: str = "#f5c2e7",
    ):
        self.name = name
        self.display_name = display_name
        self.bg_color = bg_color
        self.bg_gradient = bg_gradient
        self.window_bg = window_bg
        self.window_title_bg = window_title_bg
        self.window_title_color = window_title_color
        self.window_controls = window_controls
        self.padding = padding
        self.border_radius = border_radius
        self.shadow = shadow
        self.line_numbers = line_numbers
        self.line_number_color = line_number_color
        self.font_family = font_family
        self.font_size = font_size
        self.code_color = code_color
        self.keyword_color = keyword_color
        self.string_color = string_color
        self.comment_color = comment_color
        self.number_color = number_color
        self.builtin_color = builtin_color
        self.function_color = function_color
        self.type_color = type_color
        self.operator_color = operator_color
        self.decorator_color = decorator_color

    def to_css(self) -> str:
        """Generate CSS for this theme"""
        return f"""
/* Theme: {self.display_name} */
.theme-{self.name} {{
    --bg-color: {self.bg_color};
    --bg-gradient: {self.bg_gradient or 'none'};
    --window-bg: {self.window_bg};
    --window-title-bg: {self.window_title_bg};
    --window-title-color: {self.window_title_color};
    --padding: {self.padding}px;
    --border-radius: {self.border_radius}px;
    --line-number-color: {self.line_number_color};
    --font-family: {self.font_family};
    --font-size: {self.font_size}px;
    --code-color: {self.code_color};
    --keyword-color: {self.keyword_color};
    --string-color: {self.string_color};
    --comment-color: {self.comment_color};
    --number-color: {self.number_color};
    --builtin-color: {self.builtin_color};
    --function-color: {self.function_color};
    --type-color: {self.type_color};
    --operator-color: {self.operator_color};
    --decorator-color: {self.decorator_color};
}}
"""


class ThemeEngine:
    """Manages and provides access to all built-in themes"""

    THEMES: Dict[str, Theme] = {}

    @classmethod
    def init_themes(cls):
        """Initialize all built-in themes"""
        if cls.THEMES:
            return

        # === Dark Themes ===
        cls.THEMES["catppuccin-mocha"] = Theme(
            name="catppuccin-mocha",
            display_name="🌙 Catppuccin Mocha",
            bg_color="#1e1e2e",
            bg_gradient="linear-gradient(135deg, #1e1e2e 0%, #313244 100%)",
            window_bg="#1e1e2e",
            window_title_bg="#181825",
            code_color="#cdd6f4",
            keyword_color="#cba6f7",
            string_color="#a6e3a1",
            comment_color="#6c7086",
            number_color="#fab387",
            builtin_color="#f9e2af",
            function_color="#89b4fa",
            type_color="#f9e2af",
            operator_color="#89dceb",
            decorator_color="#f5c2e7",
        )

        cls.THEMES["dracula"] = Theme(
            name="dracula",
            display_name="🧛 Dracula",
            bg_color="#282a36",
            bg_gradient="linear-gradient(135deg, #282a36 0%, #44475a 100%)",
            window_bg="#282a36",
            window_title_bg="#21222c",
            code_color="#f8f8f2",
            keyword_color="#ff79c6",
            string_color="#f1fa8c",
            comment_color="#6272a4",
            number_color="#bd93f9",
            builtin_color="#8be9fd",
            function_color="#50fa7b",
            type_color="#8be9fd",
            operator_color="#ff79c6",
            decorator_color="#ffb86c",
        )

        cls.THEMES["one-dark"] = Theme(
            name="one-dark",
            display_name="🌑 One Dark",
            bg_color="#282c34",
            bg_gradient="linear-gradient(135deg, #282c34 0%, #2c313c 100%)",
            window_bg="#282c34",
            window_title_bg="#21252b",
            code_color="#abb2bf",
            keyword_color="#c678dd",
            string_color="#98c379",
            comment_color="#5c6370",
            number_color="#d19a66",
            builtin_color="#e5c07b",
            function_color="#61afef",
            type_color="#e5c07b",
            operator_color="#56b6c2",
            decorator_color="#c678dd",
        )

        cls.THEMES["tokyo-night"] = Theme(
            name="tokyo-night",
            display_name="🌃 Tokyo Night",
            bg_color="#1a1b26",
            bg_gradient="linear-gradient(135deg, #1a1b26 0%, #24283b 100%)",
            window_bg="#1a1b26",
            window_title_bg="#16161e",
            code_color="#a9b1d6",
            keyword_color="#bb9af7",
            string_color="#9ece6a",
            comment_color="#565f89",
            number_color="#ff9e64",
            builtin_color="#e0af68",
            function_color="#7aa2f7",
            type_color="#7dcfff",
            operator_color="#89ddff",
            decorator_color="#c0caf5",
        )

        cls.THEMES["nord"] = Theme(
            name="nord",
            display_name="❄️ Nord",
            bg_color="#2e3440",
            bg_gradient="linear-gradient(135deg, #2e3440 0%, #3b4252 100%)",
            window_bg="#2e3440",
            window_title_bg="#272c36",
            code_color="#d8dee9",
            keyword_color="#81a1c1",
            string_color="#a3be8c",
            comment_color="#616e88",
            number_color="#b48ead",
            builtin_color="#ebcb8b",
            function_color="#88c0d0",
            type_color="#8fbcbb",
            operator_color="#81a1c1",
            decorator_color="#b48ead",
        )

        cls.THEMES["monokai"] = Theme(
            name="monokai",
            display_name="🎨 Monokai",
            bg_color="#272822",
            bg_gradient="linear-gradient(135deg, #272822 0%, #3e3d32 100%)",
            window_bg="#272822",
            window_title_bg="#1e1f1c",
            code_color="#f8f8f2",
            keyword_color="#f92672",
            string_color="#e6db74",
            comment_color="#75715e",
            number_color="#ae81ff",
            builtin_color="#66d9ef",
            function_color="#a6e22e",
            type_color="#66d9ef",
            operator_color="#f92672",
            decorator_color="#fd971f",
        )

        cls.THEMES["github-dark"] = Theme(
            name="github-dark",
            display_name="🐙 GitHub Dark",
            bg_color="#0d1117",
            bg_gradient="linear-gradient(135deg, #0d1117 0%, #161b22 100%)",
            window_bg="#0d1117",
            window_title_bg="#010409",
            code_color="#e6edf3",
            keyword_color="#ff7b72",
            string_color="#a5d6ff",
            comment_color="#8b949e",
            number_color="#79c0ff",
            builtin_color="#ffa657",
            function_color="#d2a8ff",
            type_color="#ffa657",
            operator_color="#79c0ff",
            decorator_color="#d2a8ff",
        )

        cls.THEMES["vscode-dark"] = Theme(
            name="vscode-dark",
            display_name="💎 VS Code Dark+",
            bg_color="#1e1e1e",
            bg_gradient="linear-gradient(135deg, #1e1e1e 0%, #252526 100%)",
            window_bg="#1e1e1e",
            window_title_bg="#2d2d2d",
            code_color="#d4d4d4",
            keyword_color="#569cd6",
            string_color="#ce9178",
            comment_color="#6a9955",
            number_color="#b5cea8",
            builtin_color="#4ec9b0",
            function_color="#dcdcaa",
            type_color="#4ec9b0",
            operator_color="#d4d4d4",
            decorator_color="#c586c0",
        )

        # === Light Themes ===
        cls.THEMES["github-light"] = Theme(
            name="github-light",
            display_name="☀️ GitHub Light",
            bg_color="#ffffff",
            bg_gradient="linear-gradient(135deg, #ffffff 0%, #f6f8fa 100%)",
            window_bg="#ffffff",
            window_title_bg="#f6f8fa",
            window_title_color="#24292f",
            code_color="#24292f",
            keyword_color="#cf222e",
            string_color="#0a3069",
            comment_color="#6e7781",
            number_color="#0550ae",
            builtin_color="#8250df",
            function_color="#8250df",
            type_color="#953800",
            operator_color="#cf222e",
            decorator_color="#953800",
            line_number_color="#b1bac4",
        )

        cls.THEMES["solarized-light"] = Theme(
            name="solarized-light",
            display_name="🌞 Solarized Light",
            bg_color="#fdf6e3",
            bg_gradient="linear-gradient(135deg, #fdf6e3 0%, #eee8d5 100%)",
            window_bg="#fdf6e3",
            window_title_bg="#eee8d5",
            window_title_color="#586e75",
            code_color="#657b83",
            keyword_color="#859900",
            string_color="#2aa198",
            comment_color="#93a1a1",
            number_color="#d33682",
            builtin_color="#b58900",
            function_color="#268bd2",
            type_color="#b58900",
            operator_color="#657b83",
            decorator_color="#6c71c4",
            line_number_color="#93a1a1",
        )

        cls.THEMES["one-light"] = Theme(
            name="one-light",
            display_name="🌤️ One Light",
            bg_color="#fafafa",
            bg_gradient="linear-gradient(135deg, #fafafa 0%, #f0f0f0 100%)",
            window_bg="#fafafa",
            window_title_bg="#e5e5e6",
            window_title_color="#383a42",
            code_color="#383a42",
            keyword_color="#a626a4",
            string_color="#50a14f",
            comment_color="#a0a1a7",
            number_color="#986801",
            builtin_color="#c18401",
            function_color="#4078f2",
            type_color="#c18401",
            operator_color="#383a42",
            decorator_color="#a626a4",
            line_number_color="#a0a1a7",
        )

        # === Gradient Background Themes ===
        cls.THEMES["sunset"] = Theme(
            name="sunset",
            display_name="🌅 Sunset Gradient",
            bg_color="#0f0c29",
            bg_gradient="linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%)",
            window_bg="#1a1a2e",
            window_title_bg="#16162a",
            code_color="#e0def4",
            keyword_color="#c4a7e7",
            string_color="#f6c177",
            comment_color="#6e6a86",
            number_color="#eb6f92",
            builtin_color="#f6c177",
            function_color="#9ccfd8",
            type_color="#c4a7e7",
            operator_color="#ebbcba",
            decorator_color="#f6c177",
        )

        cls.THEMES["aurora"] = Theme(
            name="aurora",
            display_name="🌌 Aurora Borealis",
            bg_color="#0a0a1a",
            bg_gradient="linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 30%, #0a1a2e 60%, #0a2a1a 100%)",
            window_bg="#0d0d20",
            window_title_bg="#08081a",
            code_color="#e0e0f0",
            keyword_color="#bb86fc",
            string_color="#03dac5",
            comment_color="#555580",
            number_color="#ff7043",
            builtin_color="#ffab40",
            function_color="#40c4ff",
            type_color="#bb86fc",
            operator_color="#03dac5",
            decorator_color="#ff80ab",
        )

        cls.THEMES["ocean"] = Theme(
            name="ocean",
            display_name="🌊 Deep Ocean",
            bg_color="#0a1628",
            bg_gradient="linear-gradient(135deg, #0a1628 0%, #0d2137 50%, #0a2a4a 100%)",
            window_bg="#0d1b2a",
            window_title_bg="#0b1520",
            code_color="#e0e1dd",
            keyword_color="#778da9",
            string_color="#2ec4b6",
            comment_color="#415a77",
            number_color="#e07a5f",
            builtin_color="#f2cc8f",
            function_color="#81b29a",
            type_color="#3d405b",
            operator_color="#778da9",
            decorator_color="#f4a261",
        )

        cls.THEMES["rose-pine"] = Theme(
            name="rose-pine",
            display_name="🌹 Rosé Pine",
            bg_color="#191724",
            bg_gradient="linear-gradient(135deg, #191724 0%, #1f1d2e 50%, #26233a 100%)",
            window_bg="#191724",
            window_title_bg="#13111f",
            code_color="#e0def4",
            keyword_color="#c4a7e7",
            string_color="#f6c177",
            comment_color="#6e6a86",
            number_color="#eb6f92",
            builtin_color="#f6c177",
            function_color="#9ccfd8",
            type_color="#c4a7e7",
            operator_color="#ebbcba",
            decorator_color="#f6c177",
        )

        cls.THEMES["cyberpunk"] = Theme(
            name="cyberpunk",
            display_name="⚡ Cyberpunk Neon",
            bg_color="#0a0a0a",
            bg_gradient="linear-gradient(135deg, #0a0a0a 0%, #1a0a2a 50%, #0a0a1a 100%)",
            window_bg="#0d0d0d",
            window_title_bg="#080808",
            code_color="#f0f0f0",
            keyword_color="#ff00ff",
            string_color="#00ff41",
            comment_color="#666666",
            number_color="#ffff00",
            builtin_color="#00ffff",
            function_color="#ff6600",
            type_color="#ff00ff",
            operator_color="#00ffff",
            decorator_color="#ff0080",
        )

        cls.THEMES["forest"] = Theme(
            name="forest",
            display_name="🌲 Forest",
            bg_color="#1a2e1a",
            bg_gradient="linear-gradient(135deg, #1a2e1a 0%, #2e3e2e 50%, #1a2a1a 100%)",
            window_bg="#1e2e1e",
            window_title_bg="#162416",
            code_color="#d4e0d4",
            keyword_color="#87ab87",
            string_color="#b8d4a0",
            comment_color="#5a7a5a",
            number_color="#d4a0a0",
            builtin_color="#c0c080",
            function_color="#a0c8a0",
            type_color="#87ab87",
            operator_color="#a0c8a0",
            decorator_color="#c0a0c0",
        )

        cls.THEMES["candy"] = Theme(
            name="candy",
            display_name="🍬 Candy",
            bg_color="#1a1028",
            bg_gradient="linear-gradient(135deg, #1a1028 0%, #2e1a3e 50%, #1a1030 100%)",
            window_bg="#1e1430",
            window_title_bg="#161028",
            code_color="#f0e0f0",
            keyword_color="#ff69b4",
            string_color="#98fb98",
            comment_color="#8060a0",
            number_color="#ffa07a",
            builtin_color="#ffd700",
            function_color="#87ceeb",
            type_color="#ff69b4",
            operator_color="#dda0dd",
            decorator_color="#ff1493",
        )

        cls.THEMES["monochrome"] = Theme(
            name="monochrome",
            display_name="⬛ Monochrome",
            bg_color="#000000",
            bg_gradient="linear-gradient(135deg, #000000 0%, #1a1a1a 100%)",
            window_bg="#0a0a0a",
            window_title_bg="#050505",
            code_color="#e0e0e0",
            keyword_color="#ffffff",
            string_color="#b0b0b0",
            comment_color="#606060",
            number_color="#d0d0d0",
            builtin_color="#c0c0c0",
            function_color="#a0a0a0",
            type_color="#d0d0d0",
            operator_color="#e0e0e0",
            decorator_color="#b0b0b0",
        )

        # === Minimal Themes ===
        cls.THEMES["minimal-dark"] = Theme(
            name="minimal-dark",
            display_name="✨ Minimal Dark",
            bg_color="#111111",
            window_bg="#1a1a1a",
            window_title_bg="#111111",
            border_radius=8,
            padding=32,
            shadow=False,
            code_color="#cccccc",
            keyword_color="#e0e0e0",
            string_color="#a0a0a0",
            comment_color="#555555",
            number_color="#cccccc",
            builtin_color="#b0b0b0",
            function_color="#909090",
            type_color="#b0b0b0",
            operator_color="#cccccc",
            decorator_color="#a0a0a0",
            line_number_color="#444444",
        )

        cls.THEMES["minimal-light"] = Theme(
            name="minimal-light",
            display_name="📝 Minimal Light",
            bg_color="#f5f5f5",
            window_bg="#ffffff",
            window_title_bg="#f0f0f0",
            window_title_color="#333333",
            border_radius=8,
            padding=32,
            shadow=False,
            code_color="#333333",
            keyword_color="#000000",
            string_color="#666666",
            comment_color="#aaaaaa",
            number_color="#333333",
            builtin_color="#444444",
            function_color="#555555",
            type_color="#444444",
            operator_color="#333333",
            decorator_color="#666666",
            line_number_color="#cccccc",
        )

    @classmethod
    def get(cls, name: str) -> Optional[Theme]:
        """Get a theme by name"""
        cls.init_themes()
        return cls.THEMES.get(name.lower())

    @classmethod
    def list_themes(cls) -> Dict[str, Theme]:
        """Get all available themes"""
        cls.init_themes()
        return cls.THEMES

    @classmethod
    def list_theme_names(cls) -> list:
        """Get list of all theme names"""
        cls.init_themes()
        return list(cls.THEMES.keys())

    @classmethod
    def generate_all_css(cls) -> str:
        """Generate CSS for all themes"""
        cls.init_themes()
        css_parts = []
        for theme in cls.THEMES.values():
            css_parts.append(theme.to_css())
        return "\n".join(css_parts)
