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
como monitores de computador, oferecendo controles de áudio e um comando de desligamento
sem depender do controle físico para ajustes rotineiros.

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
- Ajuste contínuo de volume com o controle deslizante e botões com repetição ao manter pressionados.
- Silenciar e reativar o áudio.
- Sincronização periódica do volume e do mudo, inclusive de alterações feitas pelo controle físico.
- Informações do dispositivo.
- Comando de desligamento com confirmação (utiliza a tecla de alternância de energia da TV; não há função dedicada para ligar).
- Conexão automática opcional com a TV salva ao iniciar (desativada por padrão).
- Intervalo de atualização do áudio configurável (1, 2, 5 ou 10 segundos; padrão de 2 segundos).
- Temas claro, escuro e do sistema.
- Interface em português brasileiro e inglês; reinicie para alterar o idioma. Alguns textos técnicos permanecem em inglês.
- Configurações locais persistentes e opção de esquecer a TV salva e seu token local enquanto desconectado.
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

Consulte a [release v1.1.0](https://github.com/kayo-willian/paisley-spark/releases/tag/v1.1.0) para obter esses arquivos.

O Flatpak x86-64 utiliza o runtime GNOME 51 e é distribuído pelo GitHub Releases, não pela Flathub. A Flathub fornece o runtime, não o aplicativo. A versão do runtime não exige que o sistema hospedeiro utilize GNOME Shell 51.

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

A conexão requer um dispositivo Tizen que responda via HTTP na porta 8001, o serviço WebSocket autorizado na porta 8002 e controle de áudio UPnP funcional na porta 9197. Dispositivos sem algum desses serviços podem não conectar.

Outros modelos de TV, distribuições, ambientes gráficos e sessões X11 ainda não foram validados pelo projeto. Relatos de compatibilidade são bem-vindos nas [issues](https://github.com/kayo-willian/paisley-spark/issues).

Windows e macOS não possuem suporte atualmente.

## Instalação

### Flatpak

Instale o Flatpak se ainda não estiver disponível (`sudo dnf install -y flatpak` no Fedora). Baixe o pacote e o arquivo `SHA256SUMS` da [release v1.1.0](https://github.com/kayo-willian/paisley-spark/releases/tag/v1.1.0) e verifique a integridade conforme descrito abaixo antes de instalar.

~~~bash
flatpak remote-add --user --if-not-exists flathub \
  https://dl.flathub.org/repo/flathub.flatpakrepo

flatpak install --user \
  ./paisley-spark-1.1.0-x86_64.flatpak

flatpak run io.github.kayowillian.PaisleySpark
~~~

Também é possível abrir o Paisley Spark pelo menu de aplicativos.

### Verificar a integridade

No diretório que contém o pacote baixado e o arquivo `SHA256SUMS`, execute:

~~~bash
sha256sum --ignore-missing -c SHA256SUMS
~~~

Confirme que o nome do pacote Flatpak aparece na saída de verificação bem-sucedida. Isso verifica a integridade em relação à soma publicada, não uma assinatura independente.

### Instalação nativa no Fedora

Esta opção instala o código da branch clonada, não o pacote da release. Escolha a instalação nativa ou o Flatpak: ambos usam o mesmo ID de aplicativo e a instalação simultânea pode causar conflitos de atalhos. As configurações e os tokens são armazenados separadamente.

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

O aplicativo consulta periodicamente o estado do áudio enquanto conectado; alterações na TV podem demorar um ciclo de atualização para aparecer. Nas Preferências, é possível esquecer a TV salva enquanto desconectado. Isso remove o endereço e o token locais, não a autorização armazenada na televisão.

## Solução de problemas

- Verifique se a televisão está ligada e acessível pelo computador na rede local confiável. O isolamento de Wi-Fi para convidados, regras de VLAN ou um firewall podem bloquear a comunicação mesmo quando ambos os dispositivos têm internet.
- Utilize o IPv4 privado atual da televisão. Uma mudança na concessão DHCP pode invalidar o endereço salvo.
- Se a conexão falhar, verifique a identificação na porta TCP 8001, a autorização na TCP 8002 e o controle de áudio na TCP 9197. Se tiver curl, substitua o endereço de exemplo pelo endereço da televisão:

~~~bash
curl --noproxy '*' --connect-timeout 3 --max-time 5 -o /dev/null -sS -w '%{http_code}\\n' http://192.168.1.20:8001/api/v2/
~~~

Uma resposta HTTP bem-sucedida não comprova o funcionamento da autorização ou do áudio. Não exponha essas portas à internet. Se a autorização falhar, revise as permissões de dispositivos na televisão e reconecte; esquecer a TV salva remove apenas o token local. Consulte [SECURITY.md](SECURITY.md) antes de compartilhar diagnósticos.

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

Os 30 testes unitários abrangem comunicação de rede simulada, funções de áudio UPnP, permissões de configuração, preferências, exemplos de tradução e validação de respostas do dispositivo. Não exigem uma televisão física e não validam toda a interface gráfica, todas as traduções ou a compatibilidade com outros modelos de TV. O GitHub Actions também verifica a sintaxe Python, os scripts shell e os espaços em branco do Git no Fedora 45.

### Construção do Flatpak

Para reproduzir o código da v1.1.0, utilize a tag `v1.1.0` em uma cópia de trabalho separada. O manifesto lista os wheels das dependências e suas somas SHA-256; a instalação nativa via pip fixa apenas a dependência direta. Uma construção a partir da `main` não é necessariamente idêntica ao pacote publicado.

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

## Segurança

- Validação de endereços IPv4 privados.
- Armazenamento local do token de autorização.
- Permissões restritas nos arquivos de configuração.
- Limitação das respostas HTTP a 64 KiB para informações do dispositivo e solicitações UPnP.
- Bloqueio de redirecionamentos HTTP.
- Não exige privilégios administrativos durante a execução.
- Não abre portas de escuta.
- Confirmação antes do desligamento.
- Permissões restritas de arquivos no Flatpak.

A identificação do dispositivo e o controle de áudio UPnP utilizam
HTTP sem criptografia. A dependência WebSocket não verifica
o certificado TLS da televisão.

As solicitações de áudio UPnP podem não exigir autorização na TV. A validação de IPv4 privado não autentica o dispositivo, e a permissão de rede do Flatpak não é limitada a uma única TV.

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

Ambos os métodos de desinstalação preservam as configurações e os tokens locais por padrão. A configuração nativa fica em `${XDG_CONFIG_HOME:-~/.config}/paisley-spark`; o Flatpak utiliza seu próprio diretório de configuração específico do aplicativo.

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
