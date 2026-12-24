"""Compare the tables and commands in the docs with the source files.

Standard library only; the package is read as text, never imported.
"""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def table(page, first_header):
    """Rows of the table whose first header cell is `first_header`."""
    rows, inside = [], False
    for line in read(page).splitlines():
        cells = [c.strip().strip("`*") for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and cells[0] == first_header:
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not cells[0].startswith(":"):
            rows.append(cells)
    return rows


def compare(label, documented, code):
    if documented != code:
        errors.append(f"{label}: docs {documented} != code {code}")
    print(f"{label}: {len(documented)} documented, {len(code)} in code")


source = read("ovos_yaml_editor/__init__.py")
tree = ast.parse(source)

options, envs, routes = {}, {}, []
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "click.option":
        kw = {k.arg: k.value for k in node.keywords}
        options[node.args[0].value] = str(kw["default"].value)
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "os.getenv":
        envs[node.args[0].value] = node.args[1].value
    if isinstance(node, ast.AsyncFunctionDef):
        for dec in node.decorator_list:
            login = any("Depends(authenticate)" in ast.unparse(d) for d in node.args.defaults)
            routes.append((dec.func.attr.upper(), dec.args[0].value, "yes" if login else "no"))

compare("command options",
        {r[0]: r[1] for r in table("docs/configuration.md", "Option")}, options)
compare("login variables",
        {r[0]: r[1] for r in table("docs/configuration.md", "Variable")}, envs)
compare("routes",
        sorted(tuple(r[:3]) for r in table("docs/http-api.md", "Method")), sorted(routes))

header = source.split('<div class="button-container">')[1].split("</div>")[0]
compare("buttons",
        [r[0] for r in table("docs/editing.md", "Button")],
        re.findall(r"</i>\s*([^<]+?)\s*</button>", header))

setup = read("setup.py")
package = re.search(r'name="([^"]+)"', setup).group(1)
command = re.search(r'"([\w-]+) = ovos_yaml_editor:main"', setup).group(1)
compare("install line",
        re.findall(r"^uv pip install --prerelease=allow (\S+)$", read("README.md"), re.M), [package])
compare("command in README",
        re.findall(r"^(ovos-[\w-]+)$", read("README.md"), re.M), [command])

docker_port = re.search(r'"--port=(\d+)"', read("Dockerfile")).group(1)
pages = ["README.md", "docs/configuration.md", "docs/http-api.md"]
ports = sorted({p for page in pages for p in re.findall(r"127\.0\.0\.1:(\d+)", read(page))})
compare("ports in URLs", ports, sorted({options["--port"], docker_port}))

login = f"`{envs['EDITOR_USERNAME']}` with the password `{envs['EDITOR_PASSWORD']}`"
compare("default login in README", [login] if login in read("README.md") else [], [login])

for error in errors:
    print("FAIL", error)
sys.exit(1 if errors else 0)
