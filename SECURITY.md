# Security Policy

## Security model

Paisley Spark is designed for use on trusted local networks.

The application communicates directly with a Samsung television
and does not require a cloud service or a listening server.

## Network communication

| Protocol | Port | Purpose |
| --- | --- | --- |
| HTTP | 8001/TCP | Device information |
| Secure WebSocket | 8002/TCP | Remote control and authorization |
| UPnP/SOAP over HTTP | 9197/TCP | Audio control |

## Security measures

- Private IPv4 address validation.
- Manual device selection.
- Local authorization token storage.
- Restricted configuration file permissions on Linux.
- No root privileges required at runtime.
- No listening network ports required.
- Explicit confirmation before television shutdown.
- Restricted filesystem permissions in the Flatpak package.

## Known limitations

- The WebSocket dependency does not verify the television's
  TLS certificate.
- Device information and UPnP audio requests use unencrypted HTTP.
- UPnP audio control may not require device authorization.
- Private IP validation does not establish device identity.
- Flatpak network access is not restricted to a single television.

Use the application only on trusted networks and with devices
you own or are authorized to control.

Do not expose television control ports to the public Internet.

## Reporting vulnerabilities

Please use GitHub private vulnerability reporting if available.

Do not publish authentication tokens, serial numbers,
device identifiers or sensitive network information in reports.

Repository:
https://github.com/kayo-willian/paisley-spark
