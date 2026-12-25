# Edit and save the configuration
<!-- agent-hint
covers: the web page, what a save writes to the user file, and when to restart
source: ovos_yaml_editor/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, http-api.md
-->

This page tells you how to change a value in the browser, and what the editor writes to your file.

## Change a value

To change the language, do these steps.

1. Make a copy of your `mycroft.conf`.
2. Open the editor and log in.
3. Change the value of `lang`.
4. Press **Save**. The page shows "Config saved successfully!".
5. Restart OpenVoiceOS if a service does not apply the change.

The editor writes the file only. It sends no message on the OpenVoiceOS bus.

## The page

The page opens in the YAML view. The **YAML** and **JSON** tabs change the format. A tab change gets the configuration from the server again, so unsaved edits are lost.

The browser loads the editor component, the icons and the logo from public web servers. The computer with the browser needs internet access.

![The editor with the JSON view open](../json.png)

The page also has a **Reset Config** button, which the picture does not show.

| Button | Effect |
| :--- | :--- |
| **Reload** | Gets the configuration from the server and replaces the text in the editor. The server does not read the files again. |
| **Save** | Sends the text to the server, which writes your user file. |
| **Reset Config** | Empties your user file, after you confirm. |
| **Report Issue** | Opens the issue list of this repository in a new tab. |

## What Save writes

The server reads the text in the editor. It compares each top-level key with the default configuration file of `ovos-config`.

| Value in the editor | Result in your user file |
| :--- | :--- |
| Differs from the default | The key is written. |
| The default file has no value for the key, or has `null` | The key is written. |
| Equals the default, and your file has the key | The key is removed. |
| Equals the default, and your file does not have the key | No change. |
| The key is not in the editor text | No change. |

These rules have these results:

- A section is written whole. If you change one value in `tts`, your file gets the full `tts` section.
- The editor shows the merged configuration. A save copies into your file each top-level key with a merged value that differs from the default.
- A system file can set a top-level key. If you set that key to its default, the save does not override the system file.
- A top-level key that you delete from the editor text stays in your file.
- The server writes the whole file again, so comments are lost.
- If your user file has a syntax error, `ovos-config` does not load it. A save then replaces the file.

If the text in the editor does not parse, the page shows "Error saving config:" and the reason. The server writes nothing.

## When to restart the editor

The running server keeps the values that it read from your file. It adds your changes to them, but it does not drop a value that you removed. Restart the editor in these cases:

- You set a value back to its default.
- You removed a line inside a section.
- You pressed **Reset Config**.
- Another program changed a configuration file.

Until the restart, the page can show the earlier values. Do not press **Save** before the restart, because a save writes those values back.

## Reset Config

**Reset Config** writes an empty configuration to your user file. All your settings in that file are removed, and the other configuration files do not change. The page shows "Config has been reset to default.". Restart the editor, then reload the page.

---
[← Prev](configuration.md) · [Home](index.md) · [Next →](http-api.md)
