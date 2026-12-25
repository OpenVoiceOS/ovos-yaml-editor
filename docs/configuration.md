# Start and configure the editor
<!-- agent-hint
covers: command options, login variables, configuration files and the container
source: ovos_yaml_editor/__init__.py, Dockerfile
generated: no
verify: python3 docs/check_examples.py
see: editing.md, http-api.md
-->

This page tells you how to start the server, set the login and find the file that the editor writes.

## Command options

The command is `ovos-yaml-editor`.

| Option | Default | Effect |
| :--- | :--- | :--- |
| `--host` | `127.0.0.1` | The address that the server listens on. `0.0.0.0` lets other computers connect. |
| `--port` | `9210` | The port of the server. |

`ovos-yaml-editor --help` shows these options.

```bash
ovos-yaml-editor --host 0.0.0.0 --port 9210
```

## Login

The editor uses HTTP Basic authentication. It reads the login from two environment variables when it starts.

| Variable | Default | Effect |
| :--- | :--- | :--- |
| `EDITOR_USERNAME` | `admin` | The user name. |
| `EDITOR_PASSWORD` | `password` | The password. |

Restart the editor after you change a variable.

A wrong user name or password does not show the login dialog again. The server redirects to `/login`, which it does not serve, so the browser shows "Not Found". If the browser does not ask for the login again, close it or use a private window.

## Network access

The server has no option for TLS. It sends the login and the configuration as plain HTTP.

The page shows the whole configuration, API keys included. A person who logs in can change it. Set your own login before you use `--host 0.0.0.0`, and use it only on a network that you trust.

## Configuration files

The editor uses [ovos-config](https://github.com/OpenVoiceOS/ovos-config). It shows the merged configuration that `ovos-config` builds from the default file, your user file and the other configuration files.

It writes one file, your user configuration file. The usual path is `~/.config/mycroft/mycroft.conf`. The variables `XDG_CONFIG_HOME`, `OVOS_CONFIG_BASE_FOLDER` and `OVOS_CONFIG_FILENAME` change this path. Run the editor as the same user as OpenVoiceOS.

A system configuration file can protect keys or turn off the user file. The editor writes your file as usual, and `ovos-config` ignores the blocked values.

The server reads the configuration files when it starts. It does not watch them. Restart the editor after another program changes a file.

## Container

The `Dockerfile` in the repository builds on `smartgic/ovos-base:latest`. It installs the editor from the source tree. It starts the server on `0.0.0.0`, port `9200`, as the user `ovos`.

```bash
docker build -t ovos-yaml-editor .
docker run --rm -p 9200:9200 \
  -e EDITOR_USERNAME="your_username" \
  -e EDITOR_PASSWORD="your_password" \
  ovos-yaml-editor
```

Open `http://127.0.0.1:9200` on the computer that runs the container.

The editor in a container reads and writes the files of the container. To edit the configuration of your device, mount its configuration folder into the container. Use the configuration folder of the user `ovos` as the target.

---
[Home](index.md) · [Next →](editing.md)
