"""Conservative source equivalence for the software record comparator."""

import ast
from io import BytesIO
from pathlib import PurePosixPath
import re
import tokenize


SCOPE = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)
REFLECTION = {
    "locals", "globals", "vars", "eval", "exec", "dir", "f_locals", "co_varnames",
    "currentframe", "_getframe",
}


def import_bindings(node):
    if isinstance(node, ast.Import):
        return [alias.asname or alias.name.split(".")[0] for alias in node.names]
    if isinstance(node, ast.ImportFrom):
        if node.module != "__future__" and all(alias.name != "*" for alias in node.names):
            return [alias.asname or alias.name for alias in node.names]
    return []


def sort_imports(body):
    start = 0
    while start < len(body):
        end = start
        names = []
        while end < len(body) and (bindings := import_bindings(body[end])):
            names.extend(bindings)
            end += 1
        if len(names) == len(set(names)):
            body[start:end] = sorted(body[start:end], key=ast.dump)
        start = max(start + 1, end)


def inert_when_unreachable(statement):
    # Declarations, local bindings, and yields can affect the enclosing scope
    # even when the containing statement never executes.
    for node in ast.walk(statement):
        if isinstance(node, (ast.Global, ast.Nonlocal, ast.Import, ast.ImportFrom,
                             ast.ExceptHandler, ast.Match, ast.Yield, ast.YieldFrom,
                             ast.AnnAssign, ast.NamedExpr, ast.comprehension, *SCOPE)):
            return False
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            return False
    return True


def strip_dead(body):
    result = []
    terminal = False
    for statement in body:
        if terminal and inert_when_unreachable(statement):
            continue
        result.append(statement)
        if isinstance(statement, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
            terminal = True
    return result


def local_names(node):
    items = [item for statement in node.body for item in ast.walk(statement)]
    if any(
        isinstance(item, (*SCOPE, ast.Global, ast.Nonlocal, ast.Match, ast.NamedExpr))
        or (isinstance(item, ast.Name) and (item.id in REFLECTION or item.id.startswith("__")))
        or (isinstance(item, ast.Attribute) and item.attr in REFLECTION)
        for item in items
    ):
        return {}
    reserved = {arg.arg for arg in ast.walk(node.args) if isinstance(arg, ast.arg)}
    for item in items:
        reserved.update(import_bindings(item))
        if isinstance(item, ast.ExceptHandler) and item.name:
            reserved.add(item.name)
        if isinstance(item, ast.comprehension):
            reserved.update(part.id for part in ast.walk(item.target) if isinstance(part, ast.Name))
    bindings = {}
    for item in items:
        if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store) and item.id not in reserved:
            bindings.setdefault(item.id, f"@local{len(bindings)}")
    return bindings


def rename_locals(node):
    bindings = local_names(node)
    if bindings:
        for statement in node.body:
            for item in ast.walk(statement):
                if isinstance(item, ast.Name) and item.id in bindings:
                    item.id = bindings[item.id]


class PythonIdentity(ast.NodeTransformer):
    def generic_visit(self, node):
        node = super().generic_visit(node)
        for field in ("body", "orelse", "finalbody"):
            body = getattr(node, field, None)
            if isinstance(body, list) and all(isinstance(statement, ast.stmt) for statement in body):
                setattr(node, field, strip_dead(body))
        return node

    def visit_Pass(self, node):
        return None

    def visit_If(self, node):
        return self.visit_guard(node)

    def visit_While(self, node):
        return self.visit_guard(node)

    def visit_guard(self, node):
        if (isinstance(node.test, ast.Constant) and node.test.value is False
                and all(inert_when_unreachable(statement) for statement in node.body)):
            return self.generic_visit(node).orelse
        return self.generic_visit(node)

    @staticmethod
    def strip_docstring(node):
        if ast.get_docstring(node, clean=False) is not None:
            del node.body[0]

    def visit_Module(self, node):
        self.strip_docstring(node)
        self.generic_visit(node)
        sort_imports(node.body)
        return node

    def visit_ClassDef(self, node):
        self.strip_docstring(node)
        return self.generic_visit(node)

    def visit_FunctionDef(self, node):
        self.strip_docstring(node)
        self.generic_visit(node)
        rename_locals(node)
        return node

    visit_AsyncFunctionDef = visit_FunctionDef


# Match comment delimiters only outside literals. Token boundaries preserve
# distinctions such as "++" vs "+ +" and "unsigned long" vs "unsignedlong".
C_TOKEN = re.compile(
    rb'(?P<raw>(?:u8|[LuU])?R"(?P<delim>[^()\x00-\x20\\]{0,16})\(.*?\)(?P=delim)")'
    rb'|(?P<literal>(?:u8|[LuU])?(?:"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'))'
    rb'|(?P<comment>//[^\r\n]*|/\*.*?\*/)|(?P<newline>\r\n|\n|\r)|(?P<space>[^\S\r\n]+)'
    rb"|(?P<word>[a-zA-Z_\x80-\xff][a-zA-Z_0-9\x80-\xff]*)"
    rb"|(?P<number>(?:[0-9]|\.[0-9])(?:[eEpP][+-]|[\w.])*)"
    rb"|(?P<punct>%:%:|->\*|<<=|>>=|\.\.\.|<=>|::|->|\.\*|\+\+|--|<<|>>|<=|>=|==|!=|"
    rb"&&|\|\||\*=|/=|%=|\+=|-=|&=|\^=|\|=|##|<:|:>|<%|%>|%:|.)",
    re.DOTALL,
)
C_SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".c++", ".h", ".hh", ".hpp", ".hxx", ".inl", ".ipp"}


def c_tokens(source):
    # Splicing precedes even line-comment recognition in C preprocessing.
    source = re.sub(rb"\\\r?\n", b"", source) if b'R"' not in source else source
    tokens = []
    line = []
    directive = False
    gap = False
    for match in C_TOKEN.finditer(source):
        value = match[0]
        kind = match.lastgroup
        if kind in {"space", "comment"}:
            gap = True
            continue
        if kind == "newline":
            if directive:
                tokens.append(tuple(line))
            else:
                tokens.extend(line)
            line = []
            directive = False
            gap = False
            continue
        if not line:
            directive = value in {b"#", b"%:"}
        if directive and len(line) == 3 and line[1] == b"define" and value == b"(" and not gap:
            line.append(b"<function-like>")
        line.append(value)
        gap = False
    if directive:
        tokens.append(tuple(line))
    else:
        tokens.extend(line)
    return tokens


def cython_tokens(source):
    tokens = []
    for token in tokenize.tokenize(BytesIO(source).readline):
        if token.type in {tokenize.COMMENT, tokenize.ENCODING, tokenize.NL}:
            continue
        if token.type == tokenize.ERRORTOKEN and token.string.isspace():
            continue
        value = "" if token.type in {tokenize.INDENT, tokenize.DEDENT, tokenize.NEWLINE} else token.string
        tokens.append((token.type, value))
    return tokens


def normalized(path, source):
    suffix = PurePosixPath(path).suffix.lower()
    if suffix == ".py":
        return ast.dump(PythonIdentity().visit(ast.parse(source, filename=path)))
    if suffix in C_SUFFIXES:
        return c_tokens(source)
    if suffix in {".pyx", ".pxd", ".pxi"}:
        return cython_tokens(source)
    return source


def same_implementation(candidate, incumbent):
    return candidate.keys() == incumbent.keys() and all(
        source == incumbent[path] or normalized(path, source) == normalized(path, incumbent[path])
        for path, source in candidate.items()
    )
