"""
SnapCode-AI Syntax Highlighter - Pure Python syntax highlighting engine
Supports 20+ programming languages with zero external dependencies
"""

import re
from typing import Dict, List, Tuple, Optional


class SyntaxHighlighter:
    """Pure Python syntax highlighter supporting 20+ languages"""

    # Language keyword definitions
    KEYWORDS: Dict[str, Dict[str, List[str]]] = {
        "python": {
            "keywords": [
                "False", "None", "True", "and", "as", "assert", "async", "await",
                "break", "class", "continue", "def", "del", "elif", "else",
                "except", "finally", "for", "from", "global", "if", "import",
                "in", "is", "lambda", "nonlocal", "not", "or", "pass", "raise",
                "return", "try", "while", "with", "yield",
            ],
            "builtins": [
                "print", "len", "range", "str", "int", "float", "list", "dict",
                "set", "tuple", "bool", "type", "isinstance", "hasattr", "getattr",
                "setattr", "open", "input", "super", "self", "cls", "enumerate",
                "zip", "map", "filter", "sorted", "reversed", "abs", "max", "min",
                "sum", "any", "all", "hex", "oct", "bin", "chr", "ord", "round",
                "format", "repr", "hash", "id", "dir", "vars", "help", "eval",
                "exec", "compile", "__init__", "__str__", "__repr__", "__len__",
            ],
            "string_delimiters": ['"""', "'''", '"', "'"],
        },
        "javascript": {
            "keywords": [
                "break", "case", "catch", "continue", "debugger", "default",
                "delete", "do", "else", "finally", "for", "function", "if",
                "in", "instanceof", "new", "return", "switch", "this", "throw",
                "try", "typeof", "var", "void", "while", "with", "let", "const",
                "class", "export", "extends", "import", "super", "yield", "async",
                "await", "of", "from", "as", "static", "get", "set",
            ],
            "builtins": [
                "console", "document", "window", "Math", "JSON", "Array",
                "Object", "String", "Number", "Boolean", "Date", "RegExp",
                "Error", "Promise", "Map", "Set", "Symbol", "Proxy", "Reflect",
                "parseInt", "parseFloat", "isNaN", "isFinite", "encodeURI",
                "decodeURI", "setTimeout", "setInterval", "clearTimeout",
                "fetch", "require", "module", "exports", "process", "Buffer",
                "undefined", "null", "NaN", "Infinity",
            ],
            "string_delimiters": ['`', '"', "'"],
        },
        "typescript": {
            "keywords": [
                "break", "case", "catch", "continue", "debugger", "default",
                "delete", "do", "else", "finally", "for", "function", "if",
                "in", "instanceof", "new", "return", "switch", "this", "throw",
                "try", "typeof", "var", "void", "while", "with", "let", "const",
                "class", "export", "extends", "import", "super", "yield", "async",
                "await", "of", "from", "as", "static", "get", "set", "type",
                "interface", "enum", "namespace", "declare", "abstract", "implements",
                "readonly", "keyof", "infer", "is", "never", "unknown",
            ],
            "builtins": [
                "console", "document", "window", "Math", "JSON", "Array",
                "Object", "String", "Number", "Boolean", "Date", "RegExp",
                "Error", "Promise", "Map", "Set", "Symbol", "Record", "Partial",
                "Required", "Readonly", "Pick", "Omit", "Exclude", "Extract",
                "ReturnType", "InstanceType", "Process",
            ],
            "string_delimiters": ['`', '"', "'"],
        },
        "go": {
            "keywords": [
                "break", "case", "chan", "const", "continue", "default", "defer",
                "else", "fallthrough", "for", "func", "go", "goto", "if",
                "import", "interface", "map", "package", "range", "return",
                "select", "struct", "switch", "type", "var",
            ],
            "builtins": [
                "true", "false", "nil", "append", "cap", "close", "copy",
                "delete", "len", "make", "new", "panic", "print", "println",
                "recover", "fmt", "log", "os", "io", "net", "http", "strings",
                "strconv", "time", "context", "sync", "errors",
            ],
            "string_delimiters": ['"', "'"],
        },
        "rust": {
            "keywords": [
                "as", "async", "await", "break", "const", "continue", "crate",
                "dyn", "else", "enum", "extern", "fn", "for", "if", "impl",
                "in", "let", "loop", "match", "mod", "move", "mut", "pub",
                "ref", "return", "self", "Self", "static", "struct", "super",
                "trait", "type", "unsafe", "use", "where", "while", "yield",
            ],
            "builtins": [
                "true", "false", "Some", "None", "Ok", "Err", "Vec", "String",
                "Box", "Rc", "Arc", "Option", "Result", "println", "eprintln",
                "format", "panic", "assert", "assert_eq", "assert_ne", "todo",
                "unimplemented", "unreachable", "derive", "macro_rules",
            ],
            "string_delimiters": ['"', "'"],
        },
        "java": {
            "keywords": [
                "abstract", "assert", "boolean", "break", "byte", "case", "catch",
                "char", "class", "const", "continue", "default", "do", "double",
                "else", "enum", "extends", "final", "finally", "float", "for",
                "if", "implements", "import", "instanceof", "int", "interface",
                "long", "native", "new", "package", "private", "protected",
                "public", "return", "short", "static", "strictfp", "super",
                "switch", "synchronized", "this", "throw", "throws", "transient",
                "try", "void", "volatile", "while", "record", "sealed", "permits",
                "var", "yield",
            ],
            "builtins": [
                "System", "String", "Integer", "Long", "Double", "Float",
                "Boolean", "Character", "Byte", "Short", "Object", "Class",
                "Thread", "Runnable", "Exception", "List", "ArrayList", "Map",
                "HashMap", "Set", "HashSet", "Queue", "Deque", "Stack", "null",
                "true", "false", "Override", "Deprecated", "SuppressWarnings",
                "FunctionalInterface",
            ],
            "string_delimiters": ['"', "'"],
        },
        "c": {
            "keywords": [
                "auto", "break", "case", "char", "const", "continue", "default",
                "do", "double", "else", "enum", "extern", "float", "for", "goto",
                "if", "int", "long", "register", "return", "short", "signed",
                "sizeof", "static", "struct", "switch", "typedef", "union",
                "unsigned", "void", "volatile", "while",
            ],
            "builtins": [
                "NULL", "true", "false", "EOF", "stdin", "stdout", "stderr",
                "printf", "scanf", "fprintf", "fscanf", "sprintf", "sscanf",
                "malloc", "calloc", "realloc", "free", "sizeof", "exit",
                "main", "include", "define", "ifdef", "ifndef", "endif",
            ],
            "string_delimiters": ['"', "'"],
        },
        "cpp": {
            "keywords": [
                "alignas", "alignof", "and", "and_eq", "asm", "auto",
                "bitand", "bitor", "bool", "break", "case", "catch", "char",
                "char8_t", "char16_t", "char32_t", "class", "compl", "concept",
                "const", "consteval", "constexpr", "constinit", "const_cast",
                "continue", "co_await", "co_return", "co_yield", "decltype",
                "default", "delete", "do", "double", "dynamic_cast", "else",
                "enum", "explicit", "export", "extern", "false", "float",
                "for", "friend", "goto", "if", "inline", "int", "long",
                "mutable", "namespace", "new", "noexcept", "not", "not_eq",
                "nullptr", "operator", "or", "or_eq", "private", "protected",
                "public", "register", "reinterpret_cast", "requires", "return",
                "short", "signed", "sizeof", "static", "static_assert",
                "static_cast", "struct", "switch", "template", "this", "thread_local",
                "throw", "true", "try", "typedef", "typeid", "typename", "union",
                "unsigned", "using", "virtual", "void", "volatile", "while",
                "xor", "xor_eq",
            ],
            "builtins": [
                "std", "cout", "cin", "cerr", "endl", "string", "vector",
                "map", "set", "unordered_map", "unordered_set", "pair",
                "tuple", "unique_ptr", "shared_ptr", "make_shared", "make_unique",
                "size_t", "uint8_t", "uint16_t", "uint32_t", "uint64_t",
                "int8_t", "int16_t", "int32_t", "int64_t",
            ],
            "string_delimiters": ['"', "'"],
        },
        "ruby": {
            "keywords": [
                "alias", "and", "begin", "break", "case", "class", "def",
                "defined", "do", "else", "elsif", "end", "ensure", "for",
                "if", "in", "module", "next", "nil", "not", "or", "redo",
                "rescue", "retry", "return", "self", "super", "then", "true",
                "undef", "unless", "until", "when", "while", "yield",
            ],
            "builtins": [
                "puts", "print", "gets", "chomp", "to_s", "to_i", "to_f",
                "to_a", "to_h", "length", "size", "each", "map", "select",
                "reject", "reduce", "inject", "collect", "detect", "find",
                "require", "include", "extend", "attr_reader", "attr_writer",
                "attr_accessor", "raise", "lambda", "proc",
            ],
            "string_delimiters": ['"', "'", '%{', '%[', '%('],
        },
        "php": {
            "keywords": [
                "abstract", "and", "array", "as", "break", "callable", "case",
                "catch", "class", "clone", "const", "continue", "declare", "default",
                "die", "do", "echo", "else", "elseif", "empty", "enddeclare",
                "endfor", "endforeach", "endif", "endswitch", "endwhile", "eval",
                "exit", "extends", "final", "finally", "fn", "for", "foreach",
                "function", "global", "goto", "if", "implements", "include",
                "include_once", "instanceof", "insteadof", "interface", "isset",
                "list", "match", "namespace", "new", "or", "print", "private",
                "protected", "public", "require", "require_once", "return",
                "static", "switch", "throw", "trait", "try", "unset", "use",
                "var", "while", "xor", "yield",
            ],
            "builtins": [
                "true", "false", "null", "TRUE", "FALSE", "NULL", "array",
                "string", "int", "float", "bool", "void", "mixed", "self",
                "parent", "static", "var_dump", "print_r", "count", "strlen",
                "substr", "strpos", "explode", "implode", "json_encode",
                "json_decode", "htmlspecialchars",
            ],
            "string_delimiters": ['"', "'"],
        },
        "swift": {
            "keywords": [
                "associatedtype", "break", "case", "catch", "class", "continue",
                "default", "defer", "deinit", "do", "else", "enum", "extension",
                "fallthrough", "fileprivate", "final", "for", "func", "guard",
                "if", "import", "in", "init", "inout", "internal", "is", "let",
                "mutating", "nil", "operator", "override", "precedencegroup",
                "private", "protocol", "public", "repeat", "return", "self",
                "static", "struct", "subscript", "super", "switch", "throw",
                "throws", "try", "typealias", "var", "where", "while", "willSet",
                "didSet", "async", "await",
            ],
            "builtins": [
                "true", "false", "print", "dump", "fatalError", "assert",
                "assertionFailure", "precondition", "preconditionFailure",
                "String", "Int", "Double", "Float", "Bool", "Array", "Dictionary",
                "Set", "Optional", "Result", "Range", "ClosedRange", "UUID",
            ],
            "string_delimiters": ['"', "'"],
        },
        "kotlin": {
            "keywords": [
                "as", "as?", "break", "class", "continue", "do", "else", "false",
                "for", "fun", "if", "in", "interface", "is", "null", "object",
                "package", "return", "super", "this", "throw", "true", "try",
                "typealias", "val", "var", "when", "while", "by", "catch",
                "constructor", "delegate", "dynamic", "field", "file", "finally",
                "get", "import", "init", "internal", "it", "override", "private",
                "protected", "public", "receiver", "set", "setparam", "suspend",
                "yield", "companion", "data", "enum", "inline", "inner",
                "annotation", "sealed", "open", "abstract", "lateinit",
            ],
            "builtins": [
                "println", "print", "readLine", "TODO", "arrayOf", "listOf",
                "mapOf", "setOf", "mutableListOf", "mutableMapOf", "lazy",
                "by lazy", "String", "Int", "Long", "Double", "Float", "Boolean",
                "Unit", "Nothing", "Any", "List", "Map", "Set", "Sequence",
                "Pair", "Triple", "runBlocking", "launch", "async",
            ],
            "string_delimiters": ['"', "'"],
        },
        "html": {
            "keywords": [],
            "builtins": [],
            "string_delimiters": ['"', "'"],
            "is_markup": True,
        },
        "css": {
            "keywords": [],
            "builtins": [],
            "string_delimiters": ['"', "'"],
            "is_markup": True,
        },
        "json": {
            "keywords": ["true", "false", "null"],
            "builtins": [],
            "string_delimiters": ['"'],
        },
        "yaml": {
            "keywords": ["true", "false", "null", "yes", "no", "on", "off"],
            "builtins": [],
            "string_delimiters": ['"', "'"],
        },
        "sql": {
            "keywords": [
                "SELECT", "FROM", "WHERE", "INSERT", "INTO", "VALUES", "UPDATE",
                "SET", "DELETE", "CREATE", "TABLE", "DROP", "ALTER", "ADD",
                "COLUMN", "INDEX", "VIEW", "JOIN", "INNER", "LEFT", "RIGHT",
                "OUTER", "ON", "AND", "OR", "NOT", "IN", "LIKE", "BETWEEN",
                "IS", "NULL", "ORDER", "BY", "GROUP", "HAVING", "LIMIT",
                "OFFSET", "UNION", "ALL", "DISTINCT", "AS", "CASE", "WHEN",
                "THEN", "ELSE", "END", "EXISTS", "PRIMARY", "KEY", "FOREIGN",
                "REFERENCES", "CONSTRAINT", "DEFAULT", "AUTO_INCREMENT",
                "BEGIN", "COMMIT", "ROLLBACK", "TRANSACTION", "GRANT", "REVOKE",
                "TRIGGER", "PROCEDURE", "FUNCTION", "IF", "WHILE", "RETURN",
                "DECLARE", "CURSOR", "EXECUTE", "EXPLAIN", "ANALYZE",
            ],
            "builtins": [
                "COUNT", "SUM", "AVG", "MIN", "MAX", "CONCAT", "UPPER",
                "LOWER", "TRIM", "LENGTH", "SUBSTRING", "REPLACE", "CAST",
                "COALESCE", "IFNULL", "NOW", "DATE", "TIME", "YEAR", "MONTH",
                "DAY", "ROUND", "FLOOR", "CEIL", "ABS", "MOD",
            ],
            "string_delimiters": ["'", '"'],
        },
        "bash": {
            "keywords": [
                "if", "then", "else", "elif", "fi", "case", "esac", "for",
                "while", "until", "do", "done", "in", "function", "select",
                "time", "coproc", "|", "&&", "||", ";",
            ],
            "builtins": [
                "echo", "printf", "read", "cd", "pwd", "ls", "mkdir", "rm",
                "cp", "mv", "cat", "grep", "sed", "awk", "find", "sort",
                "uniq", "wc", "head", "tail", "chmod", "chown", "curl",
                "wget", "export", "source", "alias", "history", "exit",
                "return", "shift", "set", "unset", "trap", "eval", "exec",
                "true", "false", "test", "local", "declare", "typeset",
            ],
            "string_delimiters": ['"', "'"],
        },
        "markdown": {
            "keywords": [],
            "builtins": [],
            "string_delimiters": [],
            "is_markup": True,
        },
        "dockerfile": {
            "keywords": [
                "FROM", "RUN", "CMD", "LABEL", "MAINTAINER", "EXPOSE", "ENV",
                "ADD", "COPY", "ENTRYPOINT", "VOLUME", "USER", "WORKDIR",
                "ARG", "ONBUILD", "STOPSIGNAL", "HEALTHCHECK", "SHELL",
                "AS",
            ],
            "builtins": [],
            "string_delimiters": ['"', "'"],
        },
    }

    # Language aliases
    ALIASES: Dict[str, str] = {
        "js": "javascript",
        "ts": "typescript",
        "py": "python",
        "rb": "ruby",
        "rs": "rust",
        "cs": "csharp",
        "sh": "bash",
        "shell": "bash",
        "zsh": "bash",
        "golang": "go",
        "jsx": "javascript",
        "tsx": "typescript",
        "md": "markdown",
        "yml": "yaml",
        "Dockerfile": "dockerfile",
        "Makefile": "bash",
        "toml": "yaml",
    }

    def __init__(self, language: str = "python"):
        self.language = self._resolve_language(language)
        self.lang_config = self.KEYWORDS.get(self.language, {})

    def _resolve_language(self, lang: str) -> str:
        """Resolve language name, handling aliases and extensions"""
        lang = lang.lower().strip().lstrip(".")
        return self.ALIASES.get(lang, lang)

    @staticmethod
    def supported_languages() -> List[str]:
        """Return list of all supported languages"""
        langs = list(SyntaxHighlighter.KEYWORDS.keys())
        aliases = list(SyntaxHighlighter.ALIASES.keys())
        return sorted(set(langs + aliases))

    def highlight(self, code: str) -> str:
        """Highlight code and return HTML with span tags"""
        if not code:
            return ""

        lines = code.split("\n")
        highlighted_lines = []

        for line in lines:
            highlighted = self._highlight_line(line)
            highlighted_lines.append(highlighted)

        return "\n".join(highlighted_lines)

    def _highlight_line(self, line: str) -> str:
        """Highlight a single line of code"""
        if not line.strip():
            return line

        # Check if it's a markup language
        if self.lang_config.get("is_markup"):
            return self._highlight_markup(line)

        # Process line token by token
        result = []
        i = 0
        in_string = False
        string_char = ""
        in_comment = False
        in_template = False
        template_depth = 0

        while i < len(line):
            char = line[i]

            # Handle template strings (backtick)
            if char == "`" and self.language in ("javascript", "typescript"):
                if in_template:
                    template_depth -= 1
                    if template_depth == 0:
                        in_template = False
                        result.append("</span>")
                        i += 1
                        continue
                elif not in_string:
                    in_template = True
                    template_depth = 1
                    result.append('<span class="hl-string">')
                    result.append(char)
                    i += 1
                    continue

            # Handle comments
            if not in_string and not in_template:
                # Single-line comments
                if char == "#" and self.language in ("python", "ruby", "yaml", "bash", "dockerfile", "markdown"):
                    result.append('<span class="hl-comment">')
                    result.append(line[i:])
                    result.append("</span>")
                    break
                if char == "/" and i + 1 < len(line) and line[i + 1] == "/":
                    if self.language in ("javascript", "typescript", "go", "rust", "java", "cpp", "c", "kotlin", "swift", "php"):
                        result.append('<span class="hl-comment">')
                        result.append(line[i:])
                        result.append("</span>")
                        break
                if char == "-" and i + 1 < len(line) and line[i + 1] == "-":
                    if self.language in ("sql",):
                        result.append('<span class="hl-comment">')
                        result.append(line[i:])
                        result.append("</span>")
                        break

            # Handle strings
            if not in_comment and char in ('"', "'"):
                if in_string:
                    if char == string_char:
                        # Check for escaped character
                        if i > 0 and line[i - 1] == "\\":
                            result.append(char)
                            i += 1
                            continue
                        in_string = False
                        result.append(char)
                        result.append("</span>")
                        i += 1
                        continue
                else:
                    # Check for triple quotes
                    if self.language == "python":
                        triple = line[i:i + 3]
                        if triple in ('"""', "'''"):
                            result.append('<span class="hl-string">')
                            result.append(triple)
                            # Find closing triple quote
                            end_idx = line.find(triple, i + 3)
                            if end_idx != -1:
                                result.append(line[i + 3:end_idx])
                                result.append(triple)
                                result.append("</span>")
                                i = end_idx + 3
                                continue
                            else:
                                result.append(line[i + 3:])
                                result.append("</span>")
                                i = len(line)
                                continue

                    in_string = True
                    string_char = char
                    result.append('<span class="hl-string">')
                    result.append(char)
                    i += 1
                    continue

            # Handle numbers (only outside strings and comments)
            if not in_string and not in_comment and not in_template:
                if char.isdigit() or (char == "." and i + 1 < len(line) and line[i + 1].isdigit()):
                    num_match = re.match(r'0x[0-9a-fA-F]+|0b[01]+|0o[0-7]+|\d+\.?\d*(?:e[+-]?\d+)?', line[i:])
                    if num_match:
                        result.append('<span class="hl-number">')
                        result.append(num_match.group())
                        result.append("</span>")
                        i += num_match.end()
                        continue

                # Handle decorators (Python)
                if char == "@" and (i == 0 or line[i - 1] in (" ", "\t")):
                    if self.language == "python":
                        dec_match = re.match(r'@\w+', line[i:])
                        if dec_match:
                            result.append('<span class="hl-decorator">')
                            result.append(dec_match.group())
                            result.append("</span>")
                            i += dec_match.end()
                            continue

                # Handle operators
                if char in "=+-*/%<>!&|^~?:":
                    op_match = re.match(r'[=+\-*/%<>!&|^~?:]+', line[i:])
                    if op_match:
                        result.append('<span class="hl-operator">')
                        result.append(op_match.group())
                        result.append("</span>")
                        i += op_match.end()
                        continue

                # Handle identifiers/keywords
                if char.isalpha() or char == "_":
                    ident_match = re.match(r'[a-zA-Z_]\w*', line[i:])
                    if ident_match:
                        word = ident_match.group()

                        # Check if it's a keyword
                        if word in self.lang_config.get("keywords", []):
                            result.append('<span class="hl-keyword">')
                            result.append(word)
                            result.append("</span>")
                        # Check if it's a builtin
                        elif word in self.lang_config.get("builtins", []):
                            result.append('<span class="hl-builtin">')
                            result.append(word)
                            result.append("</span>")
                        # Check for function calls
                        elif i + len(word) < len(line) and line[i + len(word)] == "(":
                            result.append('<span class="hl-function">')
                            result.append(word)
                            result.append("</span>")
                        # Check for type names (capitalized)
                        elif word[0].isupper() and len(word) > 1:
                            result.append('<span class="hl-type">')
                            result.append(word)
                            result.append("</span>")
                        else:
                            result.append(word)

                        i += len(word)
                        continue

            # Default: append character
            result.append(char)
            i += 1

        return "".join(result)

    def _highlight_markup(self, line: str) -> str:
        """Highlight HTML/XML/Markdown markup"""
        result = line

        if self.language in ("html", "markdown"):
            # Highlight HTML tags
            result = re.sub(
                r'(&lt;|<)/?[\w-]+',
                r'<span class="hl-keyword">\g<0></span>',
                result
            )
            # Highlight attributes
            result = re.sub(
                r'([\w-]+)=',
                r'<span class="hl-builtin">\1</span>=',
                result
            )
            # Highlight strings in tags
            result = re.sub(
                r'="([^"]*)"',
                r'="<span class="hl-string">\1</span>"',
                result
            )

        elif self.language == "css":
            # Highlight CSS properties
            result = re.sub(
                r'([\w-]+)\s*:',
                r'<span class="hl-builtin">\1</span>:',
                result
            )
            # Highlight CSS values/numbers
            result = re.sub(
                r':\s*([0-9.]+)',
                r': <span class="hl-number">\1</span>',
                result
            )
            # Highlight selectors
            result = re.sub(
                r'^([.#][\w-]+)',
                r'<span class="hl-function">\1</span>',
                result
            )

        return result

    def highlight_to_tokens(self, code: str) -> List[List[Tuple[str, str]]]:
        """Highlight code and return list of (token_type, token_text) tuples per line"""
        html = self.highlight(code)
        lines = html.split("\n")
        result = []

        token_pattern = re.compile(r'<span class="hl-(\w+)">(.*?)</span>|([^<]+)')

        for line in lines:
            tokens = []
            for match in token_pattern.finditer(line):
                if match.group(1) and match.group(2):
                    tokens.append((match.group(1), match.group(2)))
                elif match.group(3):
                    tokens.append(("plain", match.group(3)))
            result.append(tokens)

        return result
