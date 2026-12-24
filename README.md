# OpenVoiceOS YAML Config Editor
<!-- agent-hint
covers: what the editor does, how to install it and how to start it
source: setup.py, requirements.txt, ovos_yaml_editor/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This web application shows your [OpenVoiceOS](https://github.com/OpenVoiceOS) configuration in a browser, as YAML or JSON. It saves your changes to your user configuration file.

![The editor with the YAML view open](yaml.png)

The page also has a **Reset Config** button, which the picture does not show.

## Install

```bash
uv pip install --prerelease=allow ovos-yaml-editor
```

Use `--prerelease=allow` because the stable release on PyPI is older than the prereleases. The stable release has no `/status` route. It also keeps a value in your file when you set it back to the default.

Install the editor on the device that runs OpenVoiceOS.

## Start

```bash
export EDITOR_USERNAME="your_username"
export EDITOR_PASSWORD="your_password"
ovos-yaml-editor
```

Open `http://127.0.0.1:9210` in a browser on the same device, and log in. To connect from another computer, start the editor with `--host 0.0.0.0`.

The default login is `admin` with the password `password`. Change it before you let other computers connect. The server uses plain HTTP. A person who logs in can read and change the whole configuration, API keys included.

## Before you save

- Make a copy of your `mycroft.conf`. A save writes the file again, and comments in it are lost.
- Restart the editor after **Reset Config**, before you save again.

[Edit and save the configuration](docs/editing.md) gives the full rules.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Start and configure the editor](docs/configuration.md) | Command options, login, configuration files and the container |
| [Edit and save the configuration](docs/editing.md) | The buttons, what a save writes, and when to restart |
| [HTTP API](docs/http-api.md) | The routes of the server, with requests and answers |
| [OpenVoiceOS manual: Make It Yours](https://openvoiceos.github.io/beta-technical-manual/personalize/) | The settings that most people change in `mycroft.conf` |

## Related projects

- [OpenVoiceOS/ovos-config](https://github.com/OpenVoiceOS/ovos-config): the configuration library that the editor uses.
- [OpenVoiceOS/ovos-core](https://github.com/OpenVoiceOS/ovos-core): the core of the OpenVoiceOS voice assistant.

## Credits

Developed by [TigreGótico](https://tigregotico.pt) for
[OpenVoiceOS](https://openvoiceos.org).

[![NGI0 Commons Fund](./ngi.png)](https://nlnet.nl/project/OpenVoiceOS)

This project was funded through the [NGI0 Commons Fund](https://nlnet.nl/commonsfund),
a fund established by [NLnet](https://nlnet.nl) with financial support from the
European Commission's [Next Generation Internet](https://ngi.eu) programme, under
the aegis of [DG Communications Networks, Content and Technology](https://commission.europa.eu/about-european-commission/departments-and-executive-agencies/communications-networks-content-and-technology_en)
under grant agreement No [101135429](https://cordis.europa.eu/project/id/101135429).

## License

[Apache License 2.0](LICENSE).
