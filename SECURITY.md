# Security Policy

[English](#security-policy) | [Português brasileiro](#política-de-segurança)

## Security model

Paisley Spark is designed for use on trusted local networks.

The application communicates directly with a Samsung television
and does not require a cloud service or a listening server.

## Network communication

| Protocol | Port | Purpose |
| --- | --- | --- |
| HTTP | 8001/TCP | Device information |
| WebSocket over TLS | 8002/TCP | Remote control and authorization |
| UPnP/SOAP over HTTP | 9197/TCP | Audio control |

## Security measures

- Private IPv4 address validation.
- Manual device selection.
- Local authorization token storage.
- Restricted configuration directory and file permissions on Linux (0700 and 0600).
- HTTP response size limited to 64 KiB and redirects rejected for device information and UPnP requests.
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

---

# Política de segurança

## Modelo de segurança

O Paisley Spark foi projetado para redes locais confiáveis. Comunica-se diretamente com uma televisão Samsung, sem exigir serviço em nuvem ou servidor de escuta.

## Comunicação de rede

| Protocolo | Porta | Finalidade |
| --- | --- | --- |
| HTTP | 8001/TCP | Informações do dispositivo |
| WebSocket sobre TLS | 8002/TCP | Controle remoto e autorização |
| UPnP/SOAP sobre HTTP | 9197/TCP | Controle de áudio |

## Medidas de segurança

- Validação de endereços IPv4 privados.
- Seleção manual do dispositivo.
- Armazenamento local do token de autorização.
- Permissões restritas no diretório e nos arquivos de configuração no Linux (0700 e 0600).
- Respostas HTTP limitadas a 64 KiB e bloqueio de redirecionamentos nas solicitações de informações do dispositivo e UPnP.
- Não exige privilégios administrativos durante a execução.
- Não exige portas de escuta.
- Confirmação explícita antes do desligamento.
- Permissões restritas de acesso ao sistema de arquivos no Flatpak.

## Limitações conhecidas

- A dependência WebSocket não verifica o certificado TLS da televisão.
- As informações do dispositivo e solicitações de áudio UPnP utilizam HTTP sem criptografia.
- O controle de áudio UPnP pode não exigir autorização no dispositivo.
- A validação de IP privado não estabelece a identidade do dispositivo.
- O acesso à rede do Flatpak não é restrito a uma única televisão.

Utilize o aplicativo somente em redes confiáveis e com dispositivos próprios ou autorizados. Não exponha as portas de controle da televisão à Internet pública.

## Relato de vulnerabilidades

Utilize o relato privado de vulnerabilidades do GitHub, se disponível. Não publique tokens de autenticação, números de série, identificadores de dispositivos ou informações sensíveis da rede.

Repositório: https://github.com/kayo-willian/paisley-spark
