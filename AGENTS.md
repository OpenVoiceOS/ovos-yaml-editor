# ovos-yaml-editor

A FastAPI web application that shows the OpenVoiceOS configuration as YAML or JSON and saves changes to the user configuration file. It is a standalone tool, not a plugin or a skill.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_yaml_editor/__init__.py` | The whole application: routes, login, the HTML page with its script, and the `main` command |
| `ovos_yaml_editor/version.py` | The version block |
| `setup.py`, `requirements.txt` | Packaging and the `ovos-yaml-editor` console script |
| `Dockerfile` | Container image, server on port 9200 |
| `docs/` | User documentation. Start at `docs/index.md` |
| `.github/workflows/` | Release and label workflows |

## Setup

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e .
```

## Test and lint

The repository has no test suite. No workflow runs a test or a lint command.

Check that the documentation tables agree with the code:

```bash
python3 docs/check_examples.py
```

## Rules

- `setup.py` reads the version from the block in `ovos_yaml_editor/version.py`. Keep the block markers and names.
- `release_workflow.yml` runs when a pull request into `dev` is merged, or on a manual dispatch. It increments the version, updates `CHANGELOG.md`, tags a GitHub prerelease, proposes a release pull request into `master` and builds the package for PyPI. Do not edit the version or the changelog by hand.
- A tag does not prove that PyPI has the version, because the PyPI step can fail when the tag step succeeds. `uv build` makes the wheel from the source distribution, and `setup.py` reads `requirements.txt` during that build. The repository has no `MANIFEST.in` that adds this file to the source distribution. Compare the tags with the releases on PyPI before you document a version as available.
- A merge makes no alpha when it changes only documentation. Documentation is the `.md` files at the root and the pages or images in `docs/`. The file `CHANGELOG.md` and the images at the root do not count. A pull request from `allcontributors[bot]` or `pre-commit-ci[bot]` makes no alpha either. The shared workflow `publish-alpha.yml` of `OpenVoiceOS/gh-automations` applies these rules.
- `publish_stable.yml` runs on a push to `master`, or on a manual dispatch. It publishes the stable release and copies `master` to `dev`.
- `conventional-label.yaml` labels a pull request from its title. Use a conventional commit title.

## Facts that the code does not make obvious

- The module creates its `Configuration` object at import. No file watcher and no bus connect to it.
- `authenticate` returns a boolean. Each protected route must test it.
- The page is one string in `get_editor`. It loads CodeMirror and js-yaml from a CDN.
- `click` is not in `requirements.txt`. It comes with `uvicorn`.
