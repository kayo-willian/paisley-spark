![Paisley Spark](docs/images/banner1.png)

# Paisley Spark

Controle nativo de televisores Samsung para Linux.

[![Release](https://img.shields.io/github/v/release/kayo-willian/paisley-spark?style=for-the-badge&color=9141ac)](https://github.com/kayo-willian/paisley-spark/releases)
[![License](https://img.shields.io/badge/License-GPL--3.0--only-blue?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/github/actions/workflow/status/kayo-willian/paisley-spark/tests.yml?style=for-the-badge)](https://github.com/kayo-willian/paisley-spark/actions)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![GTK](https://img.shields.io/badge/GTK-4-7FE719?style=for-the-badge&logo=gtk&logoColor=white)
![GNOME](https://img.shields.io/badge/GNOME-Libadwaita-4A86CF?style=for-the-badge&logo=gnome&logoColor=white)
![Flatpak](https://img.shields.io/badge/Flatpak-x86__64-4A90D9?style=for-the-badge&logo=flatpak&logoColor=white)

[English](README.md) | **Português brasileiro**

---

[Download](#download) |
[Funcionalidades](#funcionalidades) |
[Arquitetura](#arquitetura) |
[Instalação](#instalação) |
[Segurança](#segurança)

## Sobre

Paisley Spark é um aplicativo desktop de código aberto para Linux,
desenvolvido para controlar televisores Samsung compatíveis pela
rede local.

O projeto foi desenvolvido principalmente para televisores utilizados
como monitores de computador, oferecendo controles de áudio e energia
sem depender do controle físico.

Não exige conta em nuvem ou servidor externo.

## Capturas de tela

| Tema escuro | Tema claro |
| :---: | :---: |
| ![Tema escuro](docs/images/dark.png) | ![Tema claro](docs/images/light.png) |

| Preferências | Informações do dispositivo |
| :---: | :---: |
| ![Preferências](docs/images/preferences.png) | ![Informações](docs/images/device-info.png) |

## Funcionalidades

- Controle absoluto de volume via UPnP.
- Ajuste contínuo de volume.
- Silenciar e reativar o áudio.
- Sincronização com o controle físico.
- Informações do dispositivo.
- Desligamento com confirmação.
- Conexão automática ao iniciar.
- Intervalo de atualização configurável.
- Temas claro, escuro e do sistema.
- Português brasileiro e inglês.
- Configurações locais persistentes.
- Distribuição via Flatpak.

## Download

[![Download](https://img.shields.io/badge/Download-GitHub_Releases-9141AC?style=for-the-badge&logo=github)](https://github.com/kayo-willian/paisley-spark/releases)

Arquivos da versão v1.1.0:

| Arquivo | Descrição |
| --- | --- |
| paisley-spark-1.1.0-x86_64.flatpak | Pacote de instalação para Linux |
| paisley-spark-1.1.0-dependency-sources.tar.gz | Fontes das dependências |
| SHA256SUMS | Verificação de integridade |
| Source code | Código-fonte do aplicativo |

Consulte a página Releases para verificar os arquivos disponíveis.

O pacote Flatpak utiliza o runtime GNOME 51.

## Arquitetura

~~~mermaid
flowchart LR
    A["Paisley Spark"]
    B["Configuração local"]
    C["TV Samsung / Tizen"]

    A --> B
    A -->|"HTTP 8001"| C
    A -->|"WebSocket TLS 8002"| C
    A <-->|"UPnP SOAP 9197"| C
~~~

### Protocolos de rede

| Protocolo | Porta | Finalidade |
| --- | --- | --- |
| HTTP | 8001/TCP | Identificação do dispositivo |
| WebSocket sobre TLS | 8002/TCP | Autorização e comandos remotos |
| UPnP / SOAP | 9197/TCP | Controle de volume e mudo |

## Tecnologias

| Tecnologia | Finalidade |
| --- | --- |
| Python | Lógica do aplicativo |
| GTK 4 | Interface gráfica |
| Libadwaita | Componentes nativos |
| PyGObject | Integração com Python |
| samsungtvws | Comunicação com a televisão |
| UPnP / SOAP | Controle de áudio |
| Flatpak | Distribuição do aplicativo |
| GitHub Actions | Integração contínua |
| unittest | Testes automatizados |

## Compatibilidade

### Televisão testada

| Propriedade | Valor |
| --- | --- |
| Fabricante | Samsung |
| Série | BET Business TV |
| Modelo | BE32T-B |
| Código do modelo | LS32BETBLGGXZD |
| Sistema operacional | Tizen |
| Firmware | 2743.0 |

### Ambiente testado

| Propriedade | Valor |
| --- | --- |
| Distribuição | Fedora Workstation 45 |
| Interface | GNOME 51 |
| Protocolo gráfico | Wayland |
| Arquitetura | x86-64 |
| Runtime Flatpak | GNOME 51 |

Outros televisores Samsung compatíveis e distribuições Linux
podem funcionar, mas ainda não foram validados.

Windows e macOS não possuem suporte atualmente.

## Instalação

### Flatpak

Baixe o pacote v1.1.0 na página Releases do GitHub.

~~~bash
flatpak remote-add --user --if-not-exists flathub \
  https://dl.flathub.org/repo/flathub.flatpakrepo

flatpak install --user \
  ./paisley-spark-1.1.0-x86_64.flatpak

flatpak run io.github.kayowillian.PaisleySpark
~~~

### Verificar a integridade

Baixe o arquivo SHA256SUMS junto aos arquivos da release.

~~~bash
sha256sum --ignore-missing -c SHA256SUMS
~~~

### Instalação nativa no Fedora

~~~bash
sudo dnf install -y git python3 python3-pip \
  python3-gobject gtk4 libadwaita

git clone https://github.com/kayo-willian/paisley-spark.git

cd paisley-spark

bash scripts/install.sh
~~~

## Utilização

1. Conecte o computador e a televisão a uma rede local confiável.
2. Abra o Paisley Spark.
3. Informe o endereço IPv4 privado da televisão.
4. Selecione Conectar.
5. Autorize a conexão na televisão, caso solicitado.
6. Utilize os controles disponíveis.

## Desenvolvimento

### Reprodução do ambiente

~~~bash
sudo dnf install -y git python3 python3-pip \
  python3-gobject gtk4 libadwaita

git clone https://github.com/kayo-willian/paisley-spark.git

cd paisley-spark

python3 -m venv --system-site-packages .venv

.venv/bin/python -m pip install -r requirements.txt

.venv/bin/python -m paisley_spark.app
~~~

### Testes automatizados

~~~bash
.venv/bin/python -m unittest discover -s tests -v
~~~

Os testes abrangem comunicação de rede, controle de áudio UPnP,
permissões de configuração, preferências, tradução e validação
de respostas.

Os testes unitários utilizam respostas simuladas e não exigem
uma televisão física.

### Construção do Flatpak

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

## Estrutura do projeto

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

## Segurança

- Validação de endereços IPv4 privados.
- Armazenamento local do token de autorização.
- Permissões restritas nos arquivos de configuração.
- Limitação do tamanho das respostas HTTP.
- Bloqueio de redirecionamentos HTTP.
- Não exige privilégios administrativos durante a execução.
- Não abre portas de escuta.
- Confirmação antes do desligamento.
- Permissões restritas de arquivos no Flatpak.

A identificação do dispositivo e o controle de áudio UPnP utilizam
HTTP sem criptografia. A dependência WebSocket não verifica
o certificado TLS da televisão.

Utilize o Paisley Spark somente em redes confiáveis e com
dispositivos autorizados.

Consulte [SECURITY.md](SECURITY.md).

## Desinstalação

### Flatpak

~~~bash
flatpak uninstall --user io.github.kayowillian.PaisleySpark
~~~

### Instalação nativa

~~~bash
bash scripts/uninstall.sh
~~~

## Origem do nome

Paisley faz referência a Paisley Park, Stand associado
a Yasuho Hirose em JoJolion.

Spark representa uma pequena conexão entre o computador
e a televisão.

## Créditos

- [samsung-tv-ws-api](https://github.com/xchwarze/samsung-tv-ws-api)
- Comunidades GTK, GNOME e Flatpak.
- Desenvolvimento de software auxiliado por IA.
- JoJo's Bizarre Adventure, de Hirohiko Araki.

Paisley Spark é um projeto independente, sem vínculo com
a Samsung ou os titulares dos direitos de JoJo's Bizarre Adventure.

## Licença

O código-fonte do aplicativo é licenciado sob GPL-3.0-only.

A versão 1.0.0 foi originalmente publicada sob licença MIT.

As dependências mantêm suas licenças originais.
As ilustrações dos personagens não estão abrangidas pela
licença do aplicativo.

- [GPL-3.0-only](LICENSE)
- [Aviso MIT original](LICENSES/MIT-v1.0.0.txt)
- [Licenças de terceiros](THIRD_PARTY_NOTICES.md)

---

Desenvolvido por [kayo-willian](https://github.com/kayo-willian).
