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
monitors, providing audio and power controls without requiring a
physical remote.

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
- Continuous volume adjustment.
- Mute and unmute.
- Synchronization with the physical remote.
- Device information.
- Television shutdown with confirmation.
- Automatic connection on startup.
- Configurable refresh interval.
- System, light and dark themes.
- English and Brazilian Portuguese.
- Persistent local configuration.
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

Check the Releases page for available files.

The Flatpak bundle requires the GNOME 51 runtime.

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

Other compatible Samsung televisions and Linux distributions
may work but have not been independently validated.

Windows and macOS are not currently supported.

## Installation

### Flatpak

Download the v1.1.0 Flatpak bundle from GitHub Releases.

~~~bash
flatpak remote-add --user --if-not-exists flathub \
  https://dl.flathub.org/repo/flathub.flatpakrepo

flatpak install --user \
  ./paisley-spark-1.1.0-x86_64.flatpak

flatpak run io.github.kayowillian.PaisleySpark
~~~

### Verify download integrity

Download SHA256SUMS alongside the release files.

~~~bash
sha256sum --ignore-missing -c SHA256SUMS
~~~

### Native installation on Fedora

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

The test suite covers network communication, UPnP audio control,
configuration permissions, preferences, localization and response
validation.

Unit tests use simulated network responses and do not require
a physical television.

### Build the Flatpak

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
│   ├── app.py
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
- HTTP response size validation.
- HTTP redirect rejection.
- No root privileges required at runtime.
- No listening network ports.
- Explicit shutdown confirmation.
- Restricted Flatpak filesystem permissions.

Device identification and UPnP audio control use unencrypted HTTP.
The WebSocket dependency does not verify the television's TLS
certificate.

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
