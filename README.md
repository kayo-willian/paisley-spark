# Paisley Spark

[Português brasileiro](README.pt-BR.md)

A native Linux application for controlling Samsung TVs used as
desktop monitors through an authenticated local network connection.

## Motivation

Paisley Spark was created to integrate television controls into
the Linux desktop environment, reducing the need to switch between
the computer and a physical remote control during everyday use.

The application explores practical concepts of Linux automation,
network communication, IoT, authentication and graphical interfaces.

## Features

- Native GTK 4 and Libadwaita interface.
- Manual television IP configuration.
- Authenticated WebSocket communication.
- Persistent connection and sequential command queue.
- Continuous volume adjustment by holding a button.
- Volume, mute and directional navigation controls.
- Television settings and input selection.
- Confirmation before power and input selection commands.
- Private local configuration and token storage.
- GNOME application menu integration.
- Installation and removal without root privileges.

## Technologies

- Python 3
- GTK 4
- Libadwaita
- PyGObject
- samsungtvws
- WebSocket
- JSON
- Bash
- unittest

## Installation

Install the required system dependencies on Fedora:

    sudo dnf install -y python3 python3-gobject gtk4 libadwaita git

Clone the repository:

    git clone https://github.com/kayo-willian/paisley-spark.git
    cd paisley-spark

Run the installer:

    ./scripts/install.sh

Open Paisley Spark from the GNOME application menu or run:

    ~/.local/bin/paisley-spark

## Usage

1. Ensure the computer and television are connected to a trusted
   local network.
2. Enter the television's private IPv4 address.
3. Click Connect.
4. Authorize Paisley Spark on the television if requested.
5. Use the available remote controls.

Hold either volume button for continuous adjustment.

## Architecture

The graphical interface and network communication are separated
into independent Python modules.

A persistent WebSocket connection reduces the overhead of
establishing a new connection for every command.

Network operations run outside the graphical interface thread,
while a bounded command queue prevents excessive command buildup.

## Security and privacy

- Connections are restricted to private IPv4 addresses.
- No automatic network scanning.
- Explicit authorization on the television.
- Configuration directory permissions: 700.
- Configuration and token file permissions: 600.
- No application listening ports or firewall changes required.
- No cloud service required for the implemented remote commands.

Device information is retrieved using HTTP on port 8001.
Remote commands use WebSocket over TLS on port 8002.

The underlying communication library does not verify the
television's TLS certificate. Use only on trusted networks.

Local configuration and authentication tokens are stored outside
the repository and must not be publicly shared.

## Tested environment

| Component | Specification |
|---|---|
| Distribution | Fedora Workstation 45 |
| Desktop | GNOME 51 |
| Television | Samsung BET Series 32-inch |
| Model | LS32BETBLGGXZD |
| Operating system | Tizen |
| Display connection | HDMI |
| Network connection | Local Wi-Fi |

Compatibility with other television models has not been verified.

Power-on from standby is not guaranteed.

## Tests

Create a development environment:

    /usr/bin/python3 -m venv --system-site-packages .venv
    .venv/bin/python -m pip install -r requirements.txt

Run the unit tests:

    .venv/bin/python -m unittest discover -s tests -v

The nine unit tests cover address validation, configuration,
permissions, connection reuse and simulated connection failures.

The application has also been manually tested on the television
listed above.

## Uninstallation

    ./scripts/uninstall.sh

Local configuration and authentication credentials are preserved.

## Credits

Network communication is provided by the open-source
[samsung-tv-ws-api](https://github.com/xchwarze/samsung-tv-ws-api)
project.

## About the name

Paisley Spark is a small reference to Paisley Park,
Yasuho Hirose's Stand from JoJolion.

The word Spark evokes a small spark of digital control.

## License

The source code is distributed under the MIT License.

This is an independent project, not affiliated with Samsung
or the rights holders of JoJo's Bizarre Adventure.
The character-inspired icon is AI-generated fan artwork.
