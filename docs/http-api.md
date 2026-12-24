# HTTP API
<!-- agent-hint
covers: the routes of the server, their login, requests and answers
source: ovos_yaml_editor/__init__.py, ovos_yaml_editor/version.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, editing.md
-->

This page lists the routes of the editor, so that a script can use them. The web page uses all of them except `/status`.

## Examples

Read the configuration as JSON:

```bash
curl -u your_username:your_password http://127.0.0.1:9210/config/json
```

Change one key:

```bash
curl -u your_username:your_password \
  -H 'Content-Type: application/json' \
  -d '{"format": "yaml", "data": "lang: pt-pt"}' \
  http://127.0.0.1:9210/config
```

The answer has `success` set to `true`. The server changes only the keys that `data` holds. [What Save writes](editing.md#what-save-writes) gives the rules.

## Routes

| Method | Path | Login | Answer |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | yes | The editor page. |
| `GET` | `/config/{format}` | yes | The merged configuration as text. `format` is `yaml` or `json`. |
| `POST` | `/config` | yes | Saves the configuration. |
| `POST` | `/config/reset` | yes | Empties the user configuration file. |
| `GET` | `/status` | no | A JSON object with the key `version`. |

FastAPI also serves its generated API description at `/docs`, `/redoc` and `/openapi.json`, with no login.

## Login

The routes with a login use HTTP Basic authentication. A request with no credentials gets a `401` answer. A request with wrong credentials gets a redirect to `/login`. No route serves `/login`.

## Request body of `POST /config`

The body is a JSON object with two keys.

| Key | Value |
| :--- | :--- |
| `data` | The configuration as one string. It holds a mapping of top-level keys. |
| `format` | `yaml`, which is the default. The server reads each other value as JSON. |

## Errors

`POST /config` and `POST /config/reset` answer with `success`. When it is `false`, the key `error` gives the reason. The status code of such an answer is `200`, so read `success`.

`GET /config/{format}` answers an unknown format with `success` set to `false`. A body of `POST /config` that is not JSON gets a `500` answer.

## Version

`GET /status` returns the version string from `ovos_yaml_editor/version.py`. For a prerelease, the number after `a` is the major version number, not the alpha number.

---
[← Prev](editing.md) · [Home](index.md)
