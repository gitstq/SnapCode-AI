"""
SnapCode-AI Web UI - Built-in web server for interactive code screenshot generation
Pure Python HTTP server with zero external dependencies
"""

import json
import os
import sys
import threading
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from typing import Optional

from .highlighter import SyntaxHighlighter
from .themes import ThemeEngine
from .presets import SocialPresets
from .renderer import ScreenshotRenderer


class WebUIHandler(BaseHTTPRequestHandler):
    """HTTP request handler for SnapCode-AI Web UI"""

    def log_message(self, format, *args):
        """Custom log format"""
        sys.stderr.write(f"[SnapCode-AI] {args[0]}\n")

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/" or path == "/index.html":
            self._serve_index()
        elif path == "/api/themes":
            self._serve_themes()
        elif path == "/api/presets":
            self._serve_presets()
        elif path == "/api/languages":
            self._serve_languages()
        elif path == "/api/render":
            self._serve_render(parsed.query)
        else:
            self._serve_404()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/render":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body)
                self._render_screenshot(data)
            except (json.JSONDecodeError, KeyError) as e:
                self._send_json({"error": str(e)}, 400)
        else:
            self._serve_404()

    def _serve_index(self):
        """Serve the main Web UI page"""
        html = self._generate_web_ui()
        self._send_html(html)

    def _serve_themes(self):
        """Return available themes as JSON"""
        themes = {}
        for name, theme in ThemeEngine.list_themes().items():
            themes[name] = {
                "name": theme.name,
                "display_name": theme.display_name,
                "bg_color": theme.bg_color,
                "bg_gradient": theme.bg_gradient,
                "window_bg": theme.window_bg,
                "code_color": theme.code_color,
                "keyword_color": theme.keyword_color,
                "string_color": theme.string_color,
                "comment_color": theme.comment_color,
            }
        self._send_json(themes)

    def _serve_presets(self):
        """Return available presets as JSON"""
        presets = {}
        for name, preset in SocialPresets.list_presets().items():
            presets[name] = {
                "name": preset.name,
                "display_name": preset.display_name,
                "width": preset.width,
                "height": preset.height,
                "icon": preset.icon,
                "aspect_ratio": preset.aspect_ratio,
                "description": preset.description,
            }
        self._send_json(presets)

    def _serve_languages(self):
        """Return supported languages"""
        langs = SyntaxHighlighter.supported_languages()
        self._send_json({"languages": langs})

    def _serve_render(self, query_string):
        """Render screenshot from query params"""
        params = urllib.parse.parse_qs(query_string)
        code = params.get("code", [""])[0]
        if not code:
            self._send_json({"error": "No code provided"}, 400)
            return

        theme = params.get("theme", ["catppuccin-mocha"])[0]
        language = params.get("language", ["python"])[0]
        width = int(params.get("width", ["800"])[0])
        height = int(params.get("height", ["0"])[0]) or None
        title = params.get("title", ["untitled"])[0]
        line_numbers = params.get("line_numbers", ["true"])[0].lower() == "true"

        renderer = ScreenshotRenderer(
            theme=theme,
            language=language,
            title=title,
            line_numbers=line_numbers,
        )
        html = renderer.render_html(code, width, height)
        self._send_html(html)

    def _render_screenshot(self, data: dict):
        """Render screenshot from POST data"""
        code = data.get("code", "")
        if not code:
            self._send_json({"error": "No code provided"}, 400)
            return

        theme = data.get("theme", "catppuccin-mocha")
        language = data.get("language", "python")
        width = int(data.get("width", 800))
        height = int(data.get("height", 0)) or None
        title = data.get("title", "untitled")
        line_numbers = data.get("line_numbers", True)
        highlight_lines = data.get("highlight_lines", [])
        window_style = data.get("window_style", "macos")
        first_line = int(data.get("first_line", 1))

        renderer = ScreenshotRenderer(
            theme=theme,
            language=language,
            title=title,
            line_numbers=line_numbers,
            highlight_lines=highlight_lines,
            first_line=first_line,
            window_style=window_style,
        )
        html = renderer.render_html(code, width, height)
        self._send_html(html)

    def _send_html(self, content: str):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(content.encode("utf-8"))

    def _send_json(self, data: dict, status: int = 200):
        content = json.dumps(data, ensure_ascii=False, indent=2)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(content.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(content.encode("utf-8"))

    def _serve_404(self):
        self.send_response(404)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"404 Not Found")

    def _generate_web_ui(self) -> str:
        """Generate the interactive Web UI HTML"""
        return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SnapCode-AI - AI代码截图美化引擎</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f0f1a; color: #e0e0f0; min-height: 100vh; }
.header { padding: 20px 32px; display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid rgba(255,255,255,0.08); }
.header h1 { font-size: 22px; font-weight: 700; background: linear-gradient(135deg, #cba6f7, #89b4fa); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.header .version { font-size: 12px; background: rgba(255,255,255,0.08); padding: 4px 10px; border-radius: 20px; }
.main { display: flex; height: calc(100vh - 73px); }
.sidebar { width: 360px; border-right: 1px solid rgba(255,255,255,0.08); overflow-y: auto; padding: 20px; }
.preview-area { flex: 1; display: flex; align-items: center; justify-content: center; overflow: auto; padding: 40px; background: #0a0a14; }
.section { margin-bottom: 20px; }
.section h3 { font-size: 13px; text-transform: uppercase; letter-spacing: 1px; color: #888; margin-bottom: 10px; }
textarea { width: 100%; height: 200px; background: #1a1a2e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 14px; color: #e0e0f0; font-family: "JetBrains Mono", "Fira Code", monospace; font-size: 13px; resize: vertical; outline: none; }
textarea:focus { border-color: #89b4fa; }
select, input[type="text"], input[type="number"] { width: 100%; background: #1a1a2e; border: 1px solid rgba(255,255,255,0.1); border-radius: 6px; padding: 8px 12px; color: #e0e0f0; font-size: 13px; outline: none; }
select:focus, input:focus { border-color: #89b4fa; }
.row { display: flex; gap: 10px; margin-bottom: 10px; }
.row > * { flex: 1; }
label { font-size: 12px; color: #aaa; display: block; margin-bottom: 4px; }
.theme-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
.theme-btn { padding: 8px; background: #1a1a2e; border: 2px solid transparent; border-radius: 8px; color: #e0e0f0; font-size: 11px; cursor: pointer; text-align: center; transition: all 0.2s; }
.theme-btn:hover { border-color: rgba(255,255,255,0.2); }
.theme-btn.active { border-color: #89b4fa; background: rgba(137,180,250,0.1); }
.preset-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; }
.preset-btn { padding: 8px; background: #1a1a2e; border: 2px solid transparent; border-radius: 8px; color: #e0e0f0; font-size: 11px; cursor: pointer; text-align: center; transition: all 0.2s; }
.preset-btn:hover { border-color: rgba(255,255,255,0.2); }
.preset-btn.active { border-color: #a6e3a1; background: rgba(166,227,161,0.1); }
.actions { display: flex; gap: 8px; margin-top: 16px; }
.btn { flex: 1; padding: 10px; border: none; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer; transition: all 0.2s; }
.btn-primary { background: linear-gradient(135deg, #89b4fa, #cba6f7); color: #0f0f1a; }
.btn-primary:hover { opacity: 0.9; transform: translateY(-1px); }
.btn-secondary { background: rgba(255,255,255,0.08); color: #e0e0f0; }
.btn-secondary:hover { background: rgba(255,255,255,0.12); }
.checkbox-row { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.checkbox-row input[type="checkbox"] { width: 16px; height: 16px; accent-color: #89b4fa; }
.preview-frame { border: none; background: transparent; }
.badge { display: inline-block; font-size: 10px; padding: 2px 6px; border-radius: 4px; background: rgba(255,255,255,0.08); color: #888; margin-left: 4px; }
</style>
</head>
<body>
<div class="header">
    <h1>🎨 SnapCode-AI</h1>
    <span class="version">v1.0.0</span>
</div>
<div class="main">
    <div class="sidebar">
        <div class="section">
            <h3>📝 代码输入</h3>
            <textarea id="codeInput" placeholder="在此粘贴你的代码...">def hello_world():
    """A simple greeting function"""
    message = "Hello, SnapCode-AI! 🎨"
    print(message)
    return message

if __name__ == "__main__":
    hello_world()</textarea>
        </div>

        <div class="section">
            <h3>🌐 语言</h3>
            <select id="languageSelect">
                <option value="python">Python</option>
                <option value="javascript">JavaScript</option>
                <option value="typescript">TypeScript</option>
                <option value="go">Go</option>
                <option value="rust">Rust</option>
                <option value="java">Java</option>
                <option value="cpp">C++</option>
                <option value="c">C</option>
                <option value="ruby">Ruby</option>
                <option value="php">PHP</option>
                <option value="swift">Swift</option>
                <option value="kotlin">Kotlin</option>
                <option value="html">HTML</option>
                <option value="css">CSS</option>
                <option value="json">JSON</option>
                <option value="sql">SQL</option>
                <option value="bash">Bash</option>
                <option value="markdown">Markdown</option>
                <option value="yaml">YAML</option>
                <option value="dockerfile">Dockerfile</option>
            </select>
        </div>

        <div class="section">
            <h3>🎨 主题</h3>
            <div class="theme-grid" id="themeGrid"></div>
        </div>

        <div class="section">
            <h3>📐 社交平台预设</h3>
            <div class="preset-grid" id="presetGrid"></div>
        </div>

        <div class="section">
            <h3>⚙️ 设置</h3>
            <div class="row">
                <div>
                    <label>标题</label>
                    <input type="text" id="titleInput" value="hello.py" />
                </div>
                <div>
                    <label>窗口样式</label>
                    <select id="windowStyle">
                        <option value="macos">macOS</option>
                        <option value="windows">Windows</option>
                        <option value="linux">Linux</option>
                        <option value="none">无窗口</option>
                    </select>
                </div>
            </div>
            <div class="row">
                <div>
                    <label>宽度 (px)</label>
                    <input type="number" id="widthInput" value="800" />
                </div>
                <div>
                    <label>高度 (px, 0=自动)</label>
                    <input type="number" id="heightInput" value="0" />
                </div>
            </div>
            <div class="checkbox-row">
                <input type="checkbox" id="lineNumbers" checked />
                <label for="lineNumbers">显示行号</label>
            </div>
            <div class="checkbox-row">
                <input type="checkbox" id="autoRender" checked />
                <label for="autoRender">实时预览</label>
            </div>
        </div>

        <div class="actions">
            <button class="btn btn-primary" onclick="renderPreview()">🔄 刷新预览</button>
            <button class="btn btn-secondary" onclick="exportHTML()">📋 复制HTML</button>
        </div>
    </div>

    <div class="preview-area">
        <iframe id="previewFrame" class="preview-frame" width="100%" height="100%"></iframe>
    </div>
</div>

<script>
let currentTheme = "catppuccin-mocha";
let currentPreset = null;

// Load themes
fetch("/api/themes").then(r => r.json()).then(themes => {
    const grid = document.getElementById("themeGrid");
    Object.values(themes).forEach(t => {
        const btn = document.createElement("button");
        btn.className = "theme-btn" + (t.name === currentTheme ? " active" : "");
        btn.textContent = t.display_name;
        btn.dataset.theme = t.name;
        btn.onclick = () => {
            document.querySelectorAll(".theme-btn").forEach(b => b.classList.remove("active"));
            btn.classList.add("active");
            currentTheme = t.name;
            if (document.getElementById("autoRender").checked) renderPreview();
        };
        grid.appendChild(btn);
    });
});

// Load presets
fetch("/api/presets").then(r => r.json()).then(presets => {
    const grid = document.getElementById("presetGrid");
    Object.values(presets).forEach(p => {
        const btn = document.createElement("button");
        btn.className = "preset-btn";
        btn.innerHTML = p.icon + " " + p.display_name + "<br><span class=\\"badge\\\">" + p.width + "×" + p.height + "</span>";
        btn.dataset.preset = p.name;
        btn.onclick = () => {
            document.querySelectorAll(".preset-btn").forEach(b => b.classList.remove("active"));
            if (currentPreset === p.name) {
                currentPreset = null;
            } else {
                btn.classList.add("active");
                currentPreset = p.name;
                document.getElementById("widthInput").value = p.width;
                document.getElementById("heightInput").value = p.height;
            }
            if (document.getElementById("autoRender").checked) renderPreview();
        };
        grid.appendChild(btn);
    });
});

function renderPreview() {
    const code = document.getElementById("codeInput").value;
    const language = document.getElementById("languageSelect").value;
    const title = document.getElementById("titleInput").value;
    const width = parseInt(document.getElementById("widthInput").value) || 800;
    const height = parseInt(document.getElementById("heightInput").value) || 0;
    const lineNumbers = document.getElementById("lineNumbers").checked;
    const windowStyle = document.getElementById("windowStyle").value;

    const data = {
        code, language, title, width, height,
        theme: currentTheme,
        line_numbers: lineNumbers,
        window_style: windowStyle,
        first_line: 1,
        highlight_lines: []
    };

    fetch("/api/render", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    }).then(r => r.text()).then(html => {
        const frame = document.getElementById("previewFrame");
        frame.srcdoc = html;
    });
}

function exportHTML() {
    const code = document.getElementById("codeInput").value;
    const language = document.getElementById("languageSelect").value;
    const title = document.getElementById("titleInput").value;
    const width = parseInt(document.getElementById("widthInput").value) || 800;
    const height = parseInt(document.getElementById("heightInput").value) || 0;

    const params = new URLSearchParams({
        code, language, title,
        width: String(width),
        height: String(height),
        theme: currentTheme,
        line_numbers: String(document.getElementById("lineNumbers").checked)
    });

    fetch("/api/render?" + params.toString())
        .then(r => r.text())
        .then(html => {
            navigator.clipboard.writeText(html).then(() => {
                alert("HTML已复制到剪贴板！");
            });
        });
}

// Auto-render on input change
document.getElementById("codeInput").addEventListener("input", () => {
    if (document.getElementById("autoRender").checked) {
        clearTimeout(window._renderTimer);
        window._renderTimer = setTimeout(renderPreview, 300);
    }
});

// Initial render
setTimeout(renderPreview, 500);
</script>
</body>
</html>'''


class WebUIServer:
    """SnapCode-AI Web UI Server"""

    def __init__(self, host: str = "127.0.0.1", port: int = 8964):
        self.host = host
        self.port = port
        self.server: Optional[HTTPServer] = None
        self._thread: Optional[threading.Thread] = None

    def start(self, blocking: bool = True):
        """Start the Web UI server"""
        self.server = HTTPServer((self.host, self.port), WebUIHandler)
        url = f"http://{self.host}:{self.port}"

        if blocking:
            print(f"\n  🎨 SnapCode-AI Web UI")
            print(f"  🌐 URL: {url}")
            print(f"  📋 Press Ctrl+C to stop\n")
            try:
                self.server.serve_forever()
            except KeyboardInterrupt:
                print("\n  ✅ Server stopped.")
                self.server.server_close()
        else:
            self._thread = threading.Thread(target=self.server.serve_forever, daemon=True)
            self._thread.start()
            print(f"\n  🎨 SnapCode-AI Web UI running at {url}")
            return url

    def stop(self):
        """Stop the Web UI server"""
        if self.server:
            self.server.shutdown()
            self.server.server_close()
