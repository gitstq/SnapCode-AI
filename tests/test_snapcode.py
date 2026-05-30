"""
SnapCode-AI Test Suite
Tests for syntax highlighting, themes, presets, and renderer
"""

import os
import sys
import tempfile
import unittest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from snapcode_ai.highlighter import SyntaxHighlighter
from snapcode_ai.themes import ThemeEngine
from snapcode_ai.presets import SocialPresets
from snapcode_ai.renderer import ScreenshotRenderer


class TestSyntaxHighlighter(unittest.TestCase):
    """Test syntax highlighting functionality"""

    def test_python_highlighting(self):
        """Test Python code highlighting"""
        h = SyntaxHighlighter("python")
        code = 'def hello():\n    print("Hello, World!")\n    return True'
        result = h.highlight(code)
        self.assertIn("hl-keyword", result)  # def, return
        self.assertIn("hl-function", result)  # hello, print
        self.assertIn("hl-string", result)    # "Hello, World!"
        self.assertIn("hl-builtin", result)   # True, print

    def test_javascript_highlighting(self):
        """Test JavaScript code highlighting"""
        h = SyntaxHighlighter("javascript")
        code = 'const x = 42;\nfunction foo() {\n    return x;\n}'
        result = h.highlight(code)
        self.assertIn("hl-keyword", result)   # const, function, return
        self.assertIn("hl-number", result)    # 42
        self.assertIn("hl-function", result)  # foo

    def test_go_highlighting(self):
        """Test Go code highlighting"""
        h = SyntaxHighlighter("go")
        code = 'package main\n\nfunc main() {\n    fmt.Println("hello")\n}'
        result = h.highlight(code)
        self.assertIn("hl-keyword", result)   # package, func
        self.assertIn("hl-string", result)    # "hello"
        self.assertIn("hl-builtin", result)   # fmt

    def test_rust_highlighting(self):
        """Test Rust code highlighting"""
        h = SyntaxHighlighter("rust")
        code = 'fn main() {\n    let x: i32 = 42;\n    println!("{}", x);\n}'
        result = h.highlight(code)
        self.assertIn("hl-keyword", result)   # fn, let
        self.assertIn("hl-number", result)    # 42
        self.assertIn("hl-string", result)    # "{}"

    def test_python_comments(self):
        """Test Python comment highlighting"""
        h = SyntaxHighlighter("python")
        code = '# This is a comment\nx = 1  # inline comment'
        result = h.highlight(code)
        self.assertIn("hl-comment", result)

    def test_python_triple_quotes(self):
        """Test Python triple quote string highlighting"""
        h = SyntaxHighlighter("python")
        code = '"""This is a docstring"""\ndef foo():\n    """Another docstring"""'
        result = h.highlight(code)
        self.assertIn("hl-string", result)

    def test_python_decorators(self):
        """Test Python decorator highlighting"""
        h = SyntaxHighlighter("python")
        code = '@app.route("/")\ndef index():\n    return "Hello"'
        result = h.highlight(code)
        self.assertIn("hl-decorator", result)

    def test_sql_highlighting(self):
        """Test SQL highlighting"""
        h = SyntaxHighlighter("sql")
        code = 'SELECT * FROM users WHERE id = 1 ORDER BY name'
        result = h.highlight(code)
        self.assertIn("hl-keyword", result)  # SELECT, FROM, WHERE, ORDER BY
        self.assertIn("hl-number", result)   # 1

    def test_bash_highlighting(self):
        """Test Bash highlighting"""
        h = SyntaxHighlighter("bash")
        code = '#!/bin/bash\necho "Hello"\nif [ -f file ]; then\n    cat file\nfi'
        result = h.highlight(code)
        self.assertIn("hl-comment", result)
        self.assertIn("hl-builtin", result)

    def test_empty_code(self):
        """Test empty code handling"""
        h = SyntaxHighlighter("python")
        result = h.highlight("")
        self.assertEqual(result, "")

    def test_language_aliases(self):
        """Test language alias resolution"""
        h = SyntaxHighlighter("js")
        self.assertEqual(h.language, "javascript")
        h2 = SyntaxHighlighter("ts")
        self.assertEqual(h2.language, "typescript")
        h3 = SyntaxHighlighter("py")
        self.assertEqual(h3.language, "python")

    def test_supported_languages(self):
        """Test supported languages list"""
        langs = SyntaxHighlighter.supported_languages()
        self.assertIn("python", langs)
        self.assertIn("javascript", langs)
        self.assertIn("go", langs)
        self.assertIn("rust", langs)
        self.assertTrue(len(langs) >= 20)

    def test_unknown_language(self):
        """Test unknown language handling"""
        h = SyntaxHighlighter("unknown_lang")
        code = "x = 1"
        result = h.highlight(code)
        # Should still produce output without crashing
        self.assertIsNotNone(result)

    def test_numbers_highlighting(self):
        """Test number highlighting"""
        h = SyntaxHighlighter("python")
        code = "x = 42\ny = 3.14\nz = 0xFF"
        result = h.highlight(code)
        self.assertIn("hl-number", result)

    def test_operators_highlighting(self):
        """Test operator highlighting"""
        h = SyntaxHighlighter("python")
        code = "x = 1 + 2 * 3\nif x == 6:\n    pass"
        result = h.highlight(code)
        self.assertIn("hl-operator", result)


class TestThemeEngine(unittest.TestCase):
    """Test theme engine functionality"""

    def test_theme_loading(self):
        """Test theme loading"""
        ThemeEngine.init_themes()
        self.assertTrue(len(ThemeEngine.THEMES) >= 20)

    def test_get_theme(self):
        """Test getting a specific theme"""
        theme = ThemeEngine.get("dracula")
        self.assertIsNotNone(theme)
        self.assertEqual(theme.name, "dracula")

    def test_get_unknown_theme(self):
        """Test getting unknown theme"""
        theme = ThemeEngine.get("nonexistent")
        self.assertIsNone(theme)

    def test_theme_css_generation(self):
        """Test CSS generation"""
        theme = ThemeEngine.get("catppuccin-mocha")
        css = theme.to_css()
        self.assertIn("catppuccin-mocha", css)
        self.assertIn("--bg-color", css)
        self.assertIn("--keyword-color", css)

    def test_all_themes_css(self):
        """Test all themes CSS generation"""
        css = ThemeEngine.generate_all_css()
        self.assertIn("catppuccin-mocha", css)
        self.assertIn("dracula", css)

    def test_theme_names_list(self):
        """Test theme names list"""
        names = ThemeEngine.list_theme_names()
        self.assertIn("catppuccin-mocha", names)
        self.assertIn("dracula", names)
        self.assertTrue(len(names) >= 20)


class TestSocialPresets(unittest.TestCase):
    """Test social media presets"""

    def test_preset_loading(self):
        """Test preset loading"""
        SocialPresets.init_presets()
        self.assertTrue(len(SocialPresets.PRESETS) >= 15)

    def test_get_preset(self):
        """Test getting a specific preset"""
        preset = SocialPresets.get("twitter-x")
        self.assertIsNotNone(preset)
        self.assertEqual(preset.width, 1200)
        self.assertEqual(preset.height, 675)

    def test_chinese_presets(self):
        """Test Chinese social platform presets"""
        self.assertIsNotNone(SocialPresets.get("wechat-moments"))
        self.assertIsNotNone(SocialPresets.get("xiaohongshu"))
        self.assertIsNotNone(SocialPresets.get("bilibili-dynamic"))
        self.assertIsNotNone(SocialPresets.get("douyin"))

    def test_preset_aspect_ratio(self):
        """Test aspect ratio calculation"""
        preset = SocialPresets.get("twitter-x")
        self.assertEqual(preset.aspect_ratio, "16:9")

    def test_find_by_dimensions(self):
        """Test finding preset by dimensions"""
        preset = SocialPresets.find_by_dimensions(1200, 675)
        self.assertIsNotNone(preset)


class TestScreenshotRenderer(unittest.TestCase):
    """Test screenshot rendering"""

    def test_basic_render(self):
        """Test basic HTML rendering"""
        renderer = ScreenshotRenderer(theme="dracula", language="python")
        code = 'print("Hello, World!")'
        html = renderer.render_html(code)
        self.assertIn("print", html)
        self.assertIn("hl-string", html)
        # Dracula theme uses #282a36 as background
        self.assertIn("#282a36", html)

    def test_render_with_line_numbers(self):
        """Test rendering with line numbers"""
        renderer = ScreenshotRenderer(line_numbers=True)
        code = "line1\nline2\nline3"
        html = renderer.render_html(code)
        self.assertIn("line-numbers", html)
        self.assertIn("line-num", html)

    def test_render_without_line_numbers(self):
        """Test rendering without line numbers"""
        renderer = ScreenshotRenderer(line_numbers=False)
        code = "line1\nline2"
        html = renderer.render_html(code)
        # No line-numbers div should be rendered (only CSS class definition)
        self.assertNotIn('<div class="line-numbers">', html)

    def test_render_with_highlight_lines(self):
        """Test rendering with highlighted lines"""
        renderer = ScreenshotRenderer(highlight_lines=[2])
        code = "line1\nline2\nline3"
        html = renderer.render_html(code)
        self.assertIn("line-highlight", html)

    def test_render_to_file(self):
        """Test rendering to file"""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = os.path.join(tmpdir, "test_output.html")
            renderer = ScreenshotRenderer(theme="dracula")
            code = 'print("test")'
            result = renderer.render_to_file(code, output_path)
            self.assertTrue(os.path.exists(output_path))
            with open(output_path, "r") as f:
                content = f.read()
            self.assertIn("print", content)

    def test_render_with_preset(self):
        """Test rendering with social preset"""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = os.path.join(tmpdir, "test_preset.html")
            renderer = ScreenshotRenderer()
            code = "x = 1"
            result = renderer.render_to_file(code, output_path, preset="twitter-x")
            self.assertTrue(os.path.exists(output_path))

    def test_render_empty_code(self):
        """Test rendering empty code"""
        renderer = ScreenshotRenderer()
        html = renderer.render_html("")
        self.assertIsNotNone(html)

    def test_window_styles(self):
        """Test different window styles"""
        for style in ["macos", "windows", "linux", "none"]:
            renderer = ScreenshotRenderer(window_style=style)
            html = renderer.render_html("x = 1")
            self.assertIsNotNone(html)

    def test_custom_dimensions(self):
        """Test custom dimensions"""
        renderer = ScreenshotRenderer()
        html = renderer.render_html("x = 1", width=1200, height=600)
        self.assertIn("1200px", html)
        self.assertIn("600px", html)


class TestCLI(unittest.TestCase):
    """Test CLI argument parsing"""

    def test_import_cli(self):
        """Test CLI module import"""
        from snapcode_ai.cli import main
        self.assertTrue(callable(main))

    def test_import_webui(self):
        """Test WebUI module import"""
        from snapcode_ai.webui import WebUIServer
        server = WebUIServer(port=9999)
        self.assertEqual(server.port, 9999)


if __name__ == "__main__":
    unittest.main()
