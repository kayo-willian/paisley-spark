![Paisley Spark](docs/images/banner1.png)

# Paisley Spark

Native Samsung TV control for Linux.

[![Release](https://img.shields.io/github/v/release/kayo-willian/paisley-spark?style=for-the-badge&color=9141ac)](https://github.com/kayo-willian/paisley-spark/releases)
[![License](https://img.shields.io/badge/License-GPL--3.0--only-blue?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/github/actions/workflow/status/kayo-willian/paisley-spark/tests.yml?style=for-the-badge)](https://github.com/kayo-willian/paisley-spark/actions)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![GTK](https://img.shields.io/badge/GTK-4-7FE719?style=for-the-badge&logo=gtk&logoColor=white)
![GNOME](https://img.shields.io/badge/GNOME-Libadwaita-4A86CF?style=for-the-badge&logo=gnome&logoColor=white)
![Flatpak](https://img.shields.io/badge/Flatpak-x86__64-4A90D9?style=for-the-badge&logo=flatpak&logoColor=white)

**English** | [Português brasileiro](README.pt-BR.md)

---

[Download](#download) |
[Features](#features) |
[Architecture](#architecture) |
[Installation](#installation) |
[Security](#security)

## About

Paisley Spark is an open-source Linux desktop application designed
to control compatible Samsung televisions over a local network.

The project was developed primarily for televisions used as computer
monitors, providing audio controls and a power-off command without requiring a
physical remote for routine adjustments.

No cloud account or external server is required.

## Screenshots

| Dark theme | Light theme |
| :---: | :---: |
| ![Dark theme](docs/images/dark.png) | ![Light theme](docs/images/light.png) |

| Preferences | Device information |
| :---: | :---: |
| ![Preferences](docs/images/preferences.png) | ![Device information](docs/images/device-info.png) |

## Features

- Absolute volume control through UPnP.
- Continuous volume adjustment with the slider and hold-to-repeat buttons.
- Mute and unmute.
- Periodic synchronization of volume and mute changes, including changes made with the physical remote.
- Device information.
- Power-off command with confirmation (uses the TV's power-toggle key; no dedicated power-on feature).
- Optional automatic connection to the saved TV on startup (off by default).
- Configurable audio refresh interval (1, 2, 5 or 10 seconds; default 2 seconds).
- System, light and dark themes.
- English and Brazilian Portuguese interface; restart to change language. Some technical text remains in English.
- Persistent local configuration and an option to forget the saved TV and its local token while disconnected.
- Flatpak distribution.

## Download

[![Download](https://img.shields.io/badge/Download-GitHub_Releases-9141AC?style=for-the-badge&logo=github)](https://github.com/kayo-willian/paisley-spark/releases)

Release files for v1.1.0:

| File | Description |
| --- | --- |
| paisley-spark-1.1.0-x86_64.flatpak | Linux installation bundle |
| paisley-spark-1.1.0-dependency-sources.tar.gz | Dependency source archives |
| SHA256SUMS | Download integrity verification |
| Source code | Application source code |

See the [v1.1.0 release](https://github.com/kayo-willian/paisley-spark/releases/tag/v1.1.0) for these files.

The x86-64 Flatpak requires the GNOME 51 runtime and is distributed through GitHub Releases, not Flathub. Flathub supplies the runtime; it is not the app's distribution channel. The runtime version does not imply that the host must run GNOME Shell 51.

## Architecture

~~~mermaid
flowchart LR
    A["Paisley Spark"]
    B["Local configuration"]
    C["Samsung TV / Tizen"]

    A --> B
    A -->|"HTTP 8001"| C
    A -->|"WebSocket TLS 8002"| C
    A <-->|"UPnP SOAP 9197"| C
~~~

### Network protocols

| Protocol | Port | Purpose |
| --- | --- | --- |
| HTTP | 8001/TCP | Device identification |
| WebSocket over TLS | 8002/TCP | Authorization and remote commands |
| UPnP / SOAP | 9197/TCP | Volume and mute control |

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| GTK 4 | Graphical interface |
| Libadwaita | Native desktop components |
| PyGObject | Python bindings |
| samsungtvws | Samsung remote communication |
| UPnP / SOAP | Audio control |
| Flatpak | Application distribution |
| GitHub Actions | Continuous integration |
| unittest | Automated testing |

## Compatibility

### Tested television

| Property | Value |
| --- | --- |
| Manufacturer | Samsung |
| Series | BET Business TV |
| Model | BE32T-B |
| Model code | LS32BETBLGGXZD |
| Operating system | Tizen |
| Firmware | 2743.0 |

### Tested environment

| Property | Value |
| --- | --- |
| Distribution | Fedora Workstation 45 |
| Desktop | GNOME 51 |
| Display protocol | Wayland |
| Architecture | x86-64 |
| Flatpak runtime | GNOME 51 |

Successful connection requires a Tizen device responding on HTTP port 8001, the authorized WebSocket service on port 8002 and working UPnP audio control on port 9197. Devices lacking any of these services may not connect.

Other TV models, distributions, desktop environments and X11 sessions have not been validated by this project. Compatibility reports are welcome in [Issues](https://github.com/kayo-willian/paisley-spark/issues).

Windows and macOS are not currently supported.

## Installation

### Flatpak

Install Flatpak if it is not already available (`sudo dnf install -y flatpak` on Fedora). Download the bundle and `SHA256SUMS` from the [v1.1.0 release](https://github.com/kayo-willian/paisley-spark/releases/tag/v1.1.0) and verify the download as described below before installation.

~~~bash
flatpak remote-add --user --if-not-exists flathub \
  https://dl.flathub.org/repo/flathub.flatpakrepo

flatpak install --user \
  ./paisley-spark-1.1.0-x86_64.flatpak

flatpak run io.github.kayowillian.PaisleySpark
~~~

Alternatively, launch Paisley Spark from the desktop application menu.

### Verify download integrity

From the directory containing the downloaded bundle and `SHA256SUMS`, run:

~~~bash
sha256sum --ignore-missing -c SHA256SUMS
~~~

Confirm that the Flatpak filename is present in the successful verification output. This checks integrity against the published checksum, not an independent signature.

### Native installation on Fedora

This installs the source from the cloned branch rather than the release bundle. Choose either the native or Flatpak installation: both use the same desktop application ID and installing both may cause launcher conflicts. Their configuration and tokens are stored separately.

~~~bash
sudo dnf install -y git python3 python3-pip \
  python3-gobject gtk4 libadwaita

git clone https://github.com/kayo-willian/paisley-spark.git

cd paisley-spark

bash scripts/install.sh
~~~

## Usage

1. Connect the computer and television to a trusted local network.
2. Open Paisley Spark.
3. Enter the television's private IPv4 address.
4. Select Connect.
5. Approve the authorization request on the television if required.
6. Use the available controls.

The app polls audio state while connected; changes on the TV may take a refresh cycle to appear. In Preferences, the saved TV can be forgotten while disconnected. This deletes its local address and token, not the authorization stored on the television.

## Troubleshooting

- Check that the television is awake and reachable from the computer on the trusted LAN. Guest Wi-Fi isolation, VLAN rules or a host firewall can prevent communication even when both devices have internet access.
- Use the television's current private IPv4 address. A DHCP lease change can invalidate a saved address.
- If connection fails, check device identification on TCP 8001, authorization on TCP 8002 and audio control on TCP 9197. For example, if curl is available, replace the example address below with the TV's address and run:

~~~bash
curl --noproxy '*' --connect-timeout 3 --max-time 5 -o /dev/null -sS -w '%{http_code}\\n' http://192.168.1.20:8001/api/v2/
~~~

A successful HTTP response does not prove that authorization or audio control works. Do not forward these ports to the internet. If authorization fails, review the TV's device permissions and reconnect; forgetting a saved TV removes only the local token. See [SECURITY.md](SECURITY.md) before sharing diagnostic output.

## Development

### Reproduce the environment

~~~bash
sudo dnf install -y git python3 python3-pip \
  python3-gobject gtk4 libadwaita

git clone https://github.com/kayo-willian/paisley-spark.git

cd paisley-spark

python3 -m venv --system-site-packages .venv

.venv/bin/python -m pip install -r requirements.txt

.venv/bin/python -m paisley_spark.app
~~~

### Automated tests

~~~bash
.venv/bin/python -m unittest discover -s tests -v
~~~

The 30 unit tests cover mocked network communication, UPnP audio helpers, configuration permissions, preferences, translation examples and device-response validation. They do not require a physical television and do not validate the full graphical interface, every translation or compatibility with other TV models. GitHub Actions also checks Python syntax, shell scripts and Git whitespace on Fedora 45.

### Build the Flatpak

To reproduce the v1.1.0 source, use the `v1.1.0` tag in a separate checkout. The manifest lists dependency wheels and SHA-256 hashes; native pip installation pins only the direct dependency. A build from `main` is not necessarily identical to the published release bundle.

~~~bash
sudo dnf install -y flatpak flatpak-builder

flatpak remote-add --user --if-not-exists flathub \
  https://dl.flathub.org/repo/flathub.flatpakrepo

flatpak install --user flathub \
  org.gnome.Platform//51 org.gnome.Sdk//51

flatpak-builder --user --force-clean \
  --repo=flatpak-repo \
  build-dir \
  packaging/flatpak/io.github.kayowillian.PaisleySpark.yml

mkdir -p dist

flatpak build-bundle \
  --runtime-repo=https://dl.flathub.org/repo/flathub.flatpakrepo \
  flatpak-repo \
  dist/paisley-spark-1.1.0-x86_64.flatpak \
  io.github.kayowillian.PaisleySpark
~~~

## Project structure

~~~text
paisley-spark/
├── .github/workflows/
├── assets/
├── docs/images/
├── LICENSES/
├── packaging/flatpak/
├── paisley_spark/
│   ├── __init__.py
│   ├── app.py
│   ├── appearance.py
│   ├── audio.py
│   ├── preferences.py
│   └── remote.py
├── scripts/
├── tests/
├── CHANGELOG.md
├── LICENSE
├── README.md
├── README.pt-BR.md
├── SECURITY.md
├── THIRD_PARTY_NOTICES.md
└── requirements.txt
~~~

## Security

- Private IPv4 address validation.
- Local authorization token storage.
- Restricted configuration file permissions.
- HTTP response size limited to 64 KiB for device information and UPnP requests.
- HTTP redirect rejection.
- No root privileges required at runtime.
- No listening network ports.
- Explicit shutdown confirmation.
- Restricted Flatpak filesystem permissions.

Device identification and UPnP audio control use unencrypted HTTP.
The WebSocket dependency does not verify the television's TLS
certificate.

UPnP audio requests may not require authorization on the TV. Private IPv4 validation does not authenticate a device, and the Flatpak's network permission is not restricted to a single TV.

Use Paisley Spark only on trusted networks and authorized devices.

See [SECURITY.md](SECURITY.md) for additional information.

## Uninstallation

### Flatpak

~~~bash
flatpak uninstall --user io.github.kayowillian.PaisleySpark
~~~

### Native installation

~~~bash
bash scripts/uninstall.sh
~~~

Both uninstall methods preserve local settings and tokens by default. Native configuration is stored in `${XDG_CONFIG_HOME:-~/.config}/paisley-spark`; Flatpak uses its own application-specific configuration directory.

## Project name

Paisley references Paisley Park, the Stand associated with
Yasuho Hirose in JoJolion.

Spark represents a small connection between the computer
and the television.

## Credits

- [samsung-tv-ws-api](https://github.com/xchwarze/samsung-tv-ws-api)
- GTK, GNOME and Flatpak communities.
- AI-assisted software development.
- JoJo's Bizarre Adventure by Hirohiko Araki.

Paisley Spark is an independent project and is not affiliated
with Samsung or the rights holders of JoJo's Bizarre Adventure.

## License

The application source code is licensed under GPL-3.0-only.

Version 1.0.0 was originally released under the MIT license.

Third-party dependencies retain their original licenses.
Character artwork is not covered by the application license.

- [GPL-3.0-only](LICENSE)
- [Original MIT notice](LICENSES/MIT-v1.0.0.txt)
- [Third-party notices](THIRD_PARTY_NOTICES.md)

---

Developed by [kayo-willian](https://github.com/kayo-willian).
