"""Generate patches that differ from a live incumbent only cosmetically."""

import ast
from difflib import diff_bytes, unified_diff
import json
import sys

from implementation_identity import local_names
from patch_check import CheckError, patched_files, upstream


def reordered_imports(contents, module):
    for left, right in zip(module.body, module.body[1:]):
        if not (isinstance(left, ast.Import) and isinstance(right, ast.Import)):
            continue
        if left.end_lineno + 1 != right.lineno or len(left.names) != 1 or len(right.names) != 1:
            continue
        if all(alias.asname is None and alias.name in sys.stdlib_module_names
               for alias in left.names + right.names) and left.names[0].name != right.names[0].name:
            lines = contents.splitlines(keepends=True)
            return b"".join([*lines[:left.lineno - 1], *lines[right.lineno - 1:right.end_lineno],
                             *lines[left.lineno - 1:left.end_lineno], *lines[right.end_lineno:]])
    raise CheckError("could not find adjacent independent imports for the cosmetic control")


def renamed_local(contents, functions):
    replacement = b"cosmetic_control_local"
    if replacement in contents:
        raise CheckError("the control name already appears in the active source")
    for function in functions:
        name = next(iter(local_names(function)), None)
        if name is None or not name.isascii():
            continue
        lines = contents.splitlines(keepends=True)
        positions = sorted(
            ((node.lineno - 1, node.col_offset, node.end_col_offset)
             for statement in function.body for node in ast.walk(statement)
             if isinstance(node, ast.Name) and node.id == name),
            reverse=True,
        )
        for line, start, end in positions:
            lines[line] = lines[line][:start] + replacement + lines[line][end:]
        return b"".join(lines)
    raise CheckError("could not find an ordinary local binding for the cosmetic control")


def unreachable_code(contents, functions):
    for function in functions:
        for statement in function.body:
            if isinstance(statement, ast.Return):
                lines = contents.splitlines(keepends=True)
                line = statement.lineno - 1
                indent = lines[line][:statement.col_offset]
                if indent and not indent.strip():
                    lines.insert(line, indent + b"if False: print('unreachable control')\n")
                    return b"".join(lines)
    raise CheckError("could not find a return for the cosmetic control")


def put_bam_cosmetics(contents):
    module = ast.parse(contents)
    functions = [node for node in ast.walk(module) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    yield "whitespace-only copy", b"\n" + contents
    yield "renamed local copy", renamed_local(contents, functions)
    yield "reordered imports copy", reordered_imports(contents, module)
    yield "dead code copy", unreachable_code(contents, functions)


def cosmetic_cases(problem, active, work):
    spec = json.loads((problem / "source.json").read_text())
    source = upstream(problem, spec)
    edits = patched_files(source, active, spec["paths"], work)
    original = {path: (source / path).read_bytes() for path in edits}
    changed = next(path for path in edits if original[path] != edits[path])
    contents = edits[changed]
    comment = b"/* cosmetic control */" if changed.endswith(".c") else b"# cosmetic control"
    mutations = [("comment-only copy", contents + b"\n" + comment + b"\n")]
    if problem.name == "pybedtools-bam-count":
        mutations.extend(put_bam_cosmetics(contents))

    for index, (name, variant) in enumerate(mutations):
        patch = work / f"cosmetic-{index}.patch"
        with patch.open("wb") as stream:
            for path, after in {**edits, changed: variant}.items():
                stream.writelines(diff_bytes(
                    unified_diff, original[path].splitlines(keepends=True), after.splitlines(keepends=True),
                    fromfile=f"a/{path}".encode(), tofile=f"b/{path}".encode(),
                ))
        yield name, patch, 1, False, "No improvement: same implementation as the current best"
