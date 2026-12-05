# Paisley Spark

[English](README.md)

Aplicativo nativo para Linux destinado ao controle de televisores
Samsung utilizados como monitores, por meio de uma conexão
autenticada na rede local.

## Motivação

O Paisley Spark foi criado para integrar os controles da televisão
ao ambiente Linux, reduzindo a necessidade de alternar entre
o computador e o controle remoto físico durante o uso cotidiano.

O aplicativo explora conceitos práticos de automação Linux,
comunicação em rede, IoT, autenticação e interfaces gráficas.

## Funcionalidades

- Interface nativa com GTK 4 e Libadwaita.
- Configuração manual do endereço IP da televisão.
- Comunicação autenticada via WebSocket.
- Conexão persistente e fila sequencial de comandos.
- Ajuste contínuo de volume ao manter um botão pressionado.
- Controle de volume, mudo e navegação direcional.
- Configurações da televisão e seleção de entrada.
- Confirmação antes dos comandos de energia e seleção de entrada.
- Armazenamento privado das configurações e do token.
- Integração com a grade de aplicativos do GNOME.
- Instalação e remoção sem privilégios de root.

## Tecnologias

- Python 3
- GTK 4
- Libadwaita
- PyGObject
- samsungtvws
- WebSocket
- JSON
- Bash
- unittest

## Instalação

Instale as dependências necessárias no Fedora:

    sudo dnf install -y python3 python3-gobject gtk4 libadwaita git

Clone o repositório:

    git clone https://github.com/kayo-willian/paisley-spark.git
    cd paisley-spark

Execute o instalador:

    ./scripts/install.sh

Abra o Paisley Spark pela grade de aplicativos do GNOME
ou execute:

    ~/.local/bin/paisley-spark

## Utilização

1. Conecte o computador e a televisão a uma rede local confiável.
2. Informe o endereço IPv4 privado da televisão.
3. Clique em Connect.
4. Autorize o Paisley Spark na televisão, caso solicitado.
5. Utilize os controles disponíveis.

Mantenha um dos botões de volume pressionado para ajuste contínuo.

## Arquitetura

A interface gráfica e a comunicação em rede são separadas
em módulos Python independentes.

Uma conexão WebSocket persistente reduz o custo de estabelecer
uma nova conexão para cada comando.

As operações de rede são executadas fora da thread da interface
gráfica, enquanto uma fila limitada evita o acúmulo excessivo
de comandos.

## Segurança e privacidade

- Conexões restritas a endereços IPv4 privados.
- Nenhuma varredura automática da rede.
- Autorização explícita na televisão.
- Permissão 700 no diretório de configuração.
- Permissão 600 nos arquivos de configuração e token.
- Nenhuma porta de escuta ou alteração no firewall necessária.
- Nenhum serviço em nuvem necessário para os comandos implementados.

As informações do dispositivo são consultadas via HTTP na porta 8001.
Os comandos utilizam WebSocket sobre TLS na porta 8002.

A biblioteca de comunicação não verifica o certificado TLS
da televisão. Utilize somente em redes confiáveis.

As configurações e os tokens são armazenados fora do repositório
e não devem ser compartilhados publicamente.

## Ambiente testado

| Componente | Especificação |
|---|---|
| Distribuição | Fedora Workstation 45 |
| Desktop | GNOME 51 |
| Televisão | Samsung BET Series de 32 polegadas |
| Modelo | LS32BETBLGGXZD |
| Sistema operacional | Tizen |
| Conexão de vídeo | HDMI |
| Conexão de rede | Wi-Fi local |

A compatibilidade com outros modelos não foi verificada.

A capacidade de ligar a televisão a partir do modo de espera
não é garantida.

## Testes

Crie o ambiente de desenvolvimento:

    /usr/bin/python3 -m venv --system-site-packages .venv
    .venv/bin/python -m pip install -r requirements.txt

Execute os testes:

    .venv/bin/python -m unittest discover -s tests -v

Os nove testes unitários abrangem validação de endereços,
configurações, permissões, reutilização da conexão e falhas
simuladas de comunicação.

O aplicativo também foi testado manualmente na televisão
informada acima.

## Desinstalação

    ./scripts/uninstall.sh

As configurações locais e as credenciais são preservadas.

## Créditos

A comunicação em rede utiliza o projeto de código aberto
[samsung-tv-ws-api](https://github.com/xchwarze/samsung-tv-ws-api).

## Sobre o nome

Paisley Spark é uma pequena referência ao Paisley Park,
Stand de Yasuho Hirose em JoJolion.

A palavra Spark representa uma pequena faísca de controle digital.

## Licença

O código-fonte é distribuído sob a licença MIT.

Este é um projeto independente, sem vínculo com a Samsung
ou com os detentores dos direitos de JoJo's Bizarre Adventure.
O ícone inspirado na personagem é uma arte de fã gerada por IA.
