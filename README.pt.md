# 🎮 3DO ODE — Menu, Firmware e Mídias

[English](README.md) · **Português** · [Español](README.es.md)

Menu (`boot.iso`), firmware e ferramentas para a **ODE SataTo3DO** do 3DO, por **Rodrigo Tadeu "CyberRep"**. O menu está em **6 idiomas** (Português, Español, English, Français, Italiano, Deutsch), roda em **NTSC e PAL** e funciona em **qualquer placa**: com o firmware de fábrica, com o nosso **TADEU** no Raspberry Pi Pico e, agora, com o **TADEU 2.0 no Raspberry Pi Pico 2 W**.

> 🚀🔥 **NOVO NA 2.0 — O 3DO GANHOU BLUETOOTH E WI-FI!** Troque o Pico da sua placa por um **Raspberry Pi Pico 2 W** e o console passa a ter **controle sem fio** (DualSense, Xbox, Switch Pro, 8BitDo...), **Wi-Fi**, **download de Homebrew direto no console**, **página de configuração pelo celular** e **atualização do menu e do firmware pela internet**. Nenhum outro ODE de 3DO faz isso. [Veja tudo](#-novo-na-20-o-pico-2-w).

> 🕹️ **Homebrew: baixe e jogue.** Uma caixa nova na tela principal abre a lista dos jogos feitos pela comunidade, com capa, ficha e QR code do projeto. Aperte **A** e o jogo vai para o seu USB. [Como funciona](#️-homebrew-baixe-e-jogue).

> 💿 **EXCLUSIVO — JOGUE SEUS CDs ORIGINAIS COM O XPORT LIGADO, DIRETO PELO MENU!** Quem usa a placa de expansão (Xport) sempre teve que **desligar o console e tirar a placa** para jogar um disco de verdade: o menu de fábrica do Xport não faz isso. Agora o menu mostra uma caixa **CD** na tela principal: aperte **A**, abra e feche a tampa, e o 3DO **reinicia sozinho no seu disco**. Sem desmontar nada. [Como funciona](#-cd-de-verdade-no-xport-sem-tirar-a-placa).

> ⏰ **O primeiro ODE de 3DO do mundo com relógio de tempo real (RTC).** Com um módulo DS3231 de poucos reais soldado em 4 pontos, o seu 3DO passa a mostrar data, hora e temperatura, e a guardar quando cada jogo foi jogado. [Veja como instalar](docs/RTC.pt.md).

> 🌐 **Comece por aqui — prepare o seu USB / SD pelo navegador, sem instalar nada:** **[https://cyberrep.github.io/3doode/](https://cyberrep.github.io/3doode/)** (Chrome ou Edge no computador). 📖 [Manual da página](docs/SITE.pt.md)

> **Prefere fazer no PC, ou precisa converter jogos?** Rode o **`generate_usb.py`** — um **único arquivo** que faz todo o resto: baixa a arte, converte capas, telas e vídeos, monta os textos dos jogos e **copia o `boot.iso` (o menu)** para o USB.

**Versões atuais:** menu **2.0** · firmware **TADEU 2.0** (Pico 2 W) e **TADEU 1.0.9** (Pico) · [histórico do menu](CHANGELOG.pt.md) · [histórico do firmware](docs/FIRMWARE.pt.md)

> ⭐ **Dois firmwares, um para cada Pico.** **TADEU 1.0.9** para todas as placas com o **Pico comum** (RP2040, sem Wi-Fi) e **TADEU 2.0** para todas as placas com o **Pico 2 W** (com Wi-Fi). Cada um descobre a sua placa sozinho, na primeira ligada: não existe mais a escolha DIR-HIGH ou DIR-LOW. [Saiba mais](#-um-firmware-para-cada-pico-sem-escolher-a-placa)

> 🟣 **TADEU** — este selo marca, no texto todo, o que **só existe com o firmware TADEU**. Tudo o que não tem o selo funciona também no firmware de fábrica. O menu descobre sozinho o que o seu ODE tem e **só mostra o que funciona**: nada aparece pela metade nem dá erro por falta de recurso.

> 🔵 **PICO 2 W** — este selo marca o que precisa do **Raspberry Pi Pico 2 W** com o firmware **TADEU 2.0**: Bluetooth, Wi-Fi, Homebrew, página do ODE e downloads. Quem tem o Pico 2 W tem também tudo o que leva o selo 🟣.

---

## ✨ Destaques

| | |
|---|---|
| 🎮 **Controle Bluetooth** 🔵 **PICO 2 W** | Até 4 controles sem fio, junto com os de fio. Mapa de botões, turbo, mouse, manche e volta ao menu pelo controle. [Veja](#-controles-bluetooth). |
| 📶 **Wi-Fi** 🔵 **PICO 2 W** | Rede guardada, conexão ao ligar, hora pela internet e sinal na tela principal. [Veja](#-wi-fi). |
| 🕹️ **Homebrew** 🔵 **PICO 2 W** | A lista dos jogos da comunidade no console: escolha, baixe e jogue. [Veja](#️-homebrew-baixe-e-jogue). |
| 🌐 **Página do ODE** 🔵 **PICO 2 W** | As opções do menu, as capas e os jogos pelo navegador do celular, com senha mostrada na TV. [Veja](#-página-do-ode-no-navegador). |
| ⬇️ **Atualização pela internet** 🔵 **PICO 2 W** | Menu, firmware, capas, telas e vídeos baixados pelo próprio console. [Veja](#️-atualizações-e-mídias-pela-internet). |
| 💿🔥 **CD de verdade no Xport** | **Exclusivo deste menu.** Com a placa de expansão ligada, uma caixa **CD** aparece na tela principal e leva o console para o disco que está no leitor, sem tirar a placa. [Veja](#-cd-de-verdade-no-xport-sem-tirar-a-placa). |
| ⏰ **Relógio de tempo real** 🟣 **TADEU** | Data, hora e temperatura na tela e "jogado em" de cada jogo. O relógio é **detectado sozinho**: sem o módulo, nada aparece e nada muda. [Instalação do DS3231](docs/RTC.pt.md). |
| 🎨 **Totalmente customizável** | Você monta o seu menu: 6 modos de exibição, 9 fundos, o que aparece em cada tela, a ordem da lista, a tela em que o console liga. [Veja tudo](#-do-seu-jeito). |
| 🕹️ **Reconhece o seu console** | Lê a BIOS e mostra a foto do seu aparelho: Panasonic FZ-1, FZ-10, GoldStar ou Sanyo TRY, com região e NTSC/PAL. |
| 🔌 **Funciona em qualquer placa** | Não precisa trocar o firmware nem a placa para usar o menu. Com o TADEU ele fica mais rápido e ganha os recursos com o selo 🟣; com o Pico 2 W, os do selo 🔵. |
| 🧩 **Um menu para os dois Picos** | O **mesmo `boot.iso` 2.0** roda no **Pico comum (RP2040)** e no **Pico 2 W (RP2350)**. O menu descobre sozinho qual é e mostra só o que a sua placa tem. Só o firmware é diferente: **TADEU 1.0.9** no Pico comum, **TADEU 2.0** no Pico 2 W. |
| 🌍 **6 idiomas** | Português, Español, English, Français, Italiano e Deutsch. |
| 💿 **Um `boot.iso` para tudo** | O mesmo arquivo serve ao ODE interno e à placa de expansão (Xport), em NTSC e PAL. |

### 🟣 O que só o firmware TADEU faz

| | |
|---|---|
| ⚡ **Lista de jogos rápida** | Os jogos são reconhecidos sem abrir cada arquivo. Um jogo do fim do USB abre em 2 a 4 s, em vez de cerca de 30 s. |
| 📊 **Espaço do USB ou SD** | Tamanho e espaço livre da mídia, em barra, no menu principal. |
| 📁 **Criação de pastas** | O console cria sozinho as pastas de que precisa (`.config`, `saves`, `roms`, `firmware`). |
| ⏰ **Relógio de tempo real** | Data, hora e temperatura, com o módulo DS3231. Detectado sozinho. |
| 🗓️ **Arquivos com data e hora** | Tudo o que o console grava no USB sai com a data certa. |
| 💾 **Backup do firmware** | Copia o firmware do ODE para o USB, pelo menu. |
| 🔄 **Atualização pelo menu** | Grava o firmware novo sem abrir o console e sem PC, com conferência antes de aplicar. |
| 🚀 **Otimizar USB** | Põe as pastas de capas, telas e vídeos no começo do cartão, onde o ODE as acha na hora. As capas abrem bem mais rápido em cartões com muitos jogos. Leva até 30 s, uma vez só, e não copia nem apaga nada. (firmware 1.0.7) |
| 🎯 **Leitura direta (*seek*)** | O ODE pula para qualquer ponto de um arquivo aberto. O menu vai direto ao texto do jogo, sem ler o arquivo de descrições desde o começo. (firmware 1.0.7) |
| 📦 **Capas e telas em pacote** | Todas as capas num arquivo só, e as telas em outro: o menu vai direto à imagem. Gerado pela página web. (firmware 1.0.7) |
| ⭐ **Um firmware para todas as placas do seu Pico** | Um arquivo para o Pico comum e um para o Pico 2 W: o firmware descobre a placa sozinho na primeira ligada e guarda o ajuste. Acabou a escolha DIR-HIGH ou DIR-LOW. (desde o firmware 1.0.8) |
| 🛠️ **Leitura do USB corrigida** | Biblioteca de arquivos nova (FatFs R0.16) e o fim da tela preta em laço com pendrive ou HD que antes funcionava. (firmware 1.0.9) |
| 🔁 **Reinício sozinho** | Depois de atualizar o firmware pelo menu, o console reinicia sem você desligar. (firmware 1.0.9 e 2.0) |
| 🔧 **Checkup do Pico** | O Pico desenhado na tela, com cada pino em verde, azul ou vermelho: acha fio solto e solda fria no relógio, na plaquinha dos controles e no botão de ejetar, sem multímetro. Grava o resultado em `checkup.txt`. (firmware 1.0.9 e 2.0) |
| 🛟 **Sempre recuperável** | Se algo der errado, o BOOTSEL e um `.uf2` resolvem. |

### 🔵 O que só o Pico 2 W faz

| | |
|---|---|
| 🎮 **Controles Bluetooth** | Até 4, pela porta de controle do console: funcionam em **todos os jogos**. |
| 🖱️ **Mouse e manche** | Um controle Bluetooth pode jogar como mouse ou manche do 3DO. |
| 🗺️ **Mapa de botões e turbo** | Por botão, com a velocidade do turbo à sua escolha. |
| ↩️ **Voltar ao menu pelo controle** | Uma combinação de botões tira você do jogo. **Você escolhe os botões** e por quantos segundos segurar. |
| 🔋 **Bateria dos controles** | Na tela principal, com aviso de bateria fraca. |
| 📶 **Wi-Fi** | Procurar, conectar, guardar a rede e conectar ao ligar. |
| 🕐 **Hora pela internet** | O relógio DS3231 é acertado sozinho, com fuso horário. |
| 🕹️ **Homebrew** | Lista, ficha, QR code e download dos jogos da comunidade. |
| ⬇️ **Downloads** | Atualização do menu e do firmware, capas, telas e vídeos dos seus jogos. |
| 🌐 **Página do ODE** | Opções, capas e jogos pelo navegador, com senha na TV. |
| 🛡️ **Firmware em duas vagas (A/B), opcional** | Atualização que volta sozinha ao firmware anterior se algo der errado. |
| 📁 **Pasta `.3do`** | Tudo do menu numa pasta só; a raiz do USB fica para os jogos. |

O menu mostra o que o seu ODE tem em *Opções → Dispositivo ODE → Recursos*:

<table>
<tr>
<td align="center"><b>Com o firmware TADEU</b><br><img src="github/17-recursos-tadeu.png" width="380"></td>
<td align="center"><b>Com o firmware de fábrica</b><br><img src="github/19-recursos-fabrica.png" width="380"></td>
</tr>
</table>

## 📋 Tudo o que ele faz

| | |
|---|---|
| 🖼️ **6 modos de exibição** | Lista, Capas, Carrossel, Carrossel FX, Vitrine e Faixa. |
| 🎬 **Prévia em vídeo** | Vídeo em **Cinepak**, na lista, na descrição e em tela cheia. |
| ⭐ **Favoritos, Recentes e Estatísticas** | Ranking dos mais jogados e contador de partidas. Com o relógio, também a data e a hora de cada partida. |
| 🔎 **Filtro e ordenação** | Filtra por gênero e país; ordena por nome, ano, gênero, produtora ou mais jogados. |
| 💿 **Multi-disco automático** | Inicie o disco 1 e os outros entram na fila sozinhos. |
| 📊 **Espaço do USB ou SD** 🟣 **TADEU** | Barra com o tamanho e o espaço livre da mídia no menu principal, ao lado da barra da NVRAM. |
| 🔀 **USB ou SD, sozinho** | Na placa de expansão (Xport), o menu descobre se a mídia é um pendrive ou um cartão microSD e troca todos os textos: "USB" vira "SD". |
| 💾 **Saves** | Gerenciador de saves console ↔ USB, backup e restauração da NVRAM inteira. |
| 🧰 **Ferramentas do console** | Teste de até 8 controles, ajuste de imagem, extração de ROMs e RAM, informações completas. |
| 🔄 **Firmware pelo console** 🟣 **TADEU** | Backup e atualização do firmware do ODE sem abrir o aparelho e sem PC. |
| 🎵 **Som** | Efeitos sonoros, 10 músicas de fundo e volume em barra. |
| 🌍 **6 idiomas** | Português, Español, English, Français, Italiano e Deutsch, trocados na hora. |
| 🧭 **Assistente de configuração** | Na primeira ligada, pergunta o principal: idioma, como ver os jogos, lista ou pastas, tela ao ligar, música, efeitos e fundo. 🔵 No Pico 2 W, também o **Wi-Fi**, o fuso horário e, por último, o controle Bluetooth. |
| 🩺 **Teste do ODE e do USB** | Diz em linguagem simples o que está bom, o que merece atenção e o que fazer. |
| 🎮 **Controles na tela principal** | Um ícone por controle ligado: com fio em qualquer placa, Bluetooth com a bateria no Pico 2 W. |
| 🛠️ **Um arquivo só para preparar o USB** | O `generate_usb.py` baixa a arte, converte tudo e copia o menu. |

---

## 📸 Telas

<table>
<tr>
<td align="center"><b>Menu principal</b><br><img src="github/01-menu-principal.png" width="380"></td>
<td align="center"><b>Descrição do jogo</b><br><img src="github/08-descricao.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Lista</b><br><img src="github/02-lista.png" width="380"></td>
<td align="center"><b>Capas</b><br><img src="github/03-capas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Carrossel</b><br><img src="github/04-carrossel.png" width="380"></td>
<td align="center"><b>Carrossel FX</b><br><img src="github/05-carrossel-fx.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Vitrine</b><br><img src="github/06-vitrine.png" width="380"></td>
<td align="center"><b>Faixa</b><br><img src="github/07-faixa.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Opções</b><br><img src="github/09-opcoes.png" width="380"></td>
<td align="center"><b>Filtro</b><br><img src="github/10-filtro.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Estatísticas</b><br><img src="github/11-estatisticas.png" width="380"></td>
<td align="center"><b>Informações do console</b><br><img src="github/13-info-console.png" width="380"></td>
</tr>
</table>

### Novas na 2.0

<table>
<tr>
<td align="center"><b>Tela principal: Homebrew, Wi-Fi e controles</b><br><img src="github/30-home-2.0.png" width="380"></td>
<td align="center"><b>Homebrew</b><br><img src="github/31-homebrew-lista.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Ficha do Homebrew</b><br><img src="github/32-homebrew-ficha.png" width="380"></td>
<td align="center"><b>Baixando o jogo</b><br><img src="github/34-homebrew-baixando.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Wi-Fi: procurar redes</b><br><img src="github/36-wifi-redes.png" width="380"></td>
<td align="center"><b>Controles Bluetooth</b><br><img src="github/39-bt-controles.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Assistente de configuração</b><br><img src="github/49-assistente.png" width="380"></td>
<td align="center"><b>Testar o ODE e o USB</b><br><img src="github/50-diagnostico.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Checkup do Pico</b><br><img src="github/54-checkup-pico2w.png" width="380"></td>
<td align="center"><b>Recursos: relógio e plaquinha BSS138</b><br><img src="github/56-recursos-bss138.png" width="380"></td>
</tr>
</table>

---

## 🎨 Do seu jeito

O menu é **totalmente customizável**. Cada pessoa deixa o 3DO com a cara que quiser, e tudo é gravado sozinho no USB.

| O que você escolhe | Opções |
|---|---|
| **Como ver os jogos** | 6 modos: Lista, Capas, Carrossel, Carrossel FX, Vitrine, Faixa. |
| **O fundo das telas** | 9 fundos: Padrão, Fibra de carbono, Aço escovado, Colmeia, Listras, Grade, Chapa, Vinheta, Pontos. |
| **O que aparece no menu principal** | Favoritos, Recentes, Estatísticas e Último jogo: no menu, dentro de Jogos, nos dois ou em nenhum. |
| **As informações na tela** | Hora, data, temperatura, espaço do USB, espaço da NVRAM, controles, Wi-Fi e a caixa Homebrew: cada uma pode ser mostrada ou escondida. |
| **Onde o console liga** | Menu principal, Jogos, Favoritos ou Recentes. |
| **A ordem da lista** | Nome, ano, gênero, produtora ou mais jogados; com ou sem o artigo na frente; lembrando ou não a última posição. |
| **O que aparece ao lado da lista** | Nada, a capa, a tela ou o vídeo do jogo. |
| **O que a descrição mostra** | 10 combinações de capa, tela e vídeo. |
| **Os textos** | MAIÚSCULAS, minúsculas ou Primeira maiúscula; 5 velocidades para os nomes longos; 6 idiomas. |
| **O som** | Efeitos ligados ou não, 10 músicas ou uma sorteada, volume em barra. |
| **O descanso** | Protetor de tela em 1, 3, 5 ou 10 minutos, ou desligado. |
| **O relógio** | 12 ou 24 horas. |

E para não perder nada: **backup e restauração** das configurações, dos favoritos, dos recentes e das estatísticas, e um botão para **voltar tudo ao padrão**.

---

## 🚀 Novo na 2.0: o Pico 2 W

O ODE SataTo3DO usa um **Raspberry Pi Pico** para conversar com o 3DO. O **Pico 2 W** tem o mesmo tamanho e os mesmos pinos, com um chip mais novo (RP2350) e um **rádio Bluetooth e Wi-Fi**. Com ele no lugar do Pico e o firmware **TADEU 2.0**, o menu liga tudo o que está nesta seção.

**O que você precisa:**

| Item | Para quê |
|---|---|
| **Raspberry Pi Pico 2 W** | No lugar do Pico da placa do ODE. É a troca que liga o Wi-Fi, o Homebrew, a página e os downloads. |
| **Plaquinha conversora de nível** (BSS138, 4 canais) e 7 fios | Só para os **controles Bluetooth**: ela liga o Pico à porta de controle do console. [Manual, com o desenho dos pinos](docs/BLUETOOTH.pt.md). |
| **Relógio DS3231** (opcional) | Para a data, a hora e a hora pela internet. [Manual](docs/RTC.pt.md). |

Sem a plaquinha, todo o resto funciona: só os controles Bluetooth ficam de fora. E quem continua no Pico comum **não perde nada**: o menu 2.0 roda igual, só sem os recursos do selo 🔵.

### 🎮 Controles Bluetooth

🔵 **PICO 2 W**, com a [plaquinha conversora](docs/BLUETOOTH.pt.md).

<table>
<tr>
<td align="center"><b>Controles conectados</b><br><img src="github/39-bt-controles.png" width="380"></td>
<td align="center"><b>Parear um controle novo</b><br><img src="github/40-bt-parear.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Mapear botões</b><br><img src="github/42-bt-mapear.png" width="380"></td>
<td align="center"><b>Turbo</b><br><img src="github/43-bt-turbo.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Controle, mouse ou manche</b><br><img src="github/44-bt-modo.png" width="380"></td>
<td align="center"><b>Voltar ao menu pelo controle</b><br><img src="github/45-bt-voltar.png" width="380"></td>
</tr>
</table>

- **Até 4 controles** ao mesmo tempo: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo e outros.
- **Funcionam em todos os jogos.** O Pico entra na porta de controle do console, do mesmo jeito que um controle com fio: o jogo não sabe a diferença.
- **Com fio e Bluetooth juntos**: o controle com fio é o jogador 1 e os Bluetooth vêm depois. Sem controle com fio, o Bluetooth é o jogador 1. A troca é automática.
- **Parear**: *Opções → Dispositivo ODE → Controles Bluetooth → Parear novo controle*, e ponha o controle em modo de pareamento (DualSense e DualShock 4: **Share + PS**; Xbox: botão de parear; Switch Pro: botão sync). Depois de pareado, é só ligar o controle.
- **Mapear botões**: para todos os controles ou para um só. A tela mostra os nomes dos botões do seu controle.
- **Turbo**: Normal ou Turbo para cada botão, velocidade em toques por segundo e um botão do controle para ligar e desligar o turbo.
- **Modo**: Controle, **Mouse** ou **Manche**, por controle, com a velocidade do mouse. Vale nos jogos que aceitam mouse e manche; no menu o controle continua normal.
- **Voltar ao menu**: a combinação é **customizável**. Você escolhe os botões (o padrão é A + B + C + P + X) e por quantos segundos segurar.
- **Bateria**: o ícone de cada controle na tela principal mostra a carga, e o **aviso de bateria fraca** aparece no valor que você escolher (10%, 20% ou 30%).

<p align="center"><img src="github/48-bateria.png" width="420" alt="Aviso de bateria fraca"></p>

### 📶 Wi-Fi

🔵 **PICO 2 W**

<table>
<tr>
<td align="center"><b>Procurar redes</b><br><img src="github/36-wifi-redes.png" width="380"></td>
<td align="center"><b>Senha pelo teclado na tela</b><br><img src="github/37-wifi-teclado.png" width="380"></td>
</tr>
</table>
<p align="center"><img src="github/38-wifi-detalhes.png" width="420" alt="Detalhes da conexão"></p>

- *Opções → Dispositivo ODE → Wi-Fi*: procura as redes, mostra o sinal de cada uma e abre o teclado para a senha.
- **A rede fica guardada** e o console **conecta sozinho ao ligar** (*Conectar ao ligar: Sim / Não*).
- **Detalhes da conexão**: rede, sinal, canal, IP, máscara, gateway, DNS e MAC, e os testes de ping, de nomes e de hora.
- **Hora pela internet**: com o [relógio DS3231](docs/RTC.pt.md) instalado, escolha o **fuso horário** e deixe a *Sincronização automática* ligada.
- O sinal do Wi-Fi aparece na faixa de baixo da tela principal.

### 🕹️ Homebrew: baixe e jogue

🔵 **PICO 2 W**

<table>
<tr>
<td align="center"><b>A lista</b><br><img src="github/52-homebrew-lista2.png" width="380"></td>
<td align="center"><b>A ficha do jogo</b><br><img src="github/53-homebrew-ficha2.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>LINK: o QR code do projeto</b><br><img src="github/33-homebrew-qr.png" width="380"></td>
<td align="center"><b>Download que caiu continua</b><br><img src="github/35-homebrew-continuar.png" width="380"></td>
</tr>
</table>

O 3DO tem uma comunidade que continua fazendo jogos e ports. A caixa **Homebrew** da tela principal traz esses jogos para dentro do console.

1. Abra **Homebrew**. O menu baixa a lista do GitHub do projeto (o **X** atualiza a lista).
2. Ande pela lista: a capa aparece ao lado. **C** abre a **ficha**, com produtora, gênero, ano, categoria, tamanho e a descrição no idioma do menu. ◄ ► passa de um jogo para o outro.
3. **A** baixa. O menu confere se o jogo cabe no USB e mostra o percentual e a velocidade. Se a conexão cair, da próxima vez ele pergunta se continua de onde parou.
4. O jogo vai para a pasta `homebrew/` do USB e **já aparece na sua lista de jogos**, com capa e descrição.
5. Na ficha, **C (LINK)** mostra um QR code com a página do projeto.

**Quer o seu jogo na lista?** A lista é um arquivo de texto no repositório ([`homebrew/homebrew.txt`](homebrew/homebrew.txt)). Mande um *pull request* ou abra um [pedido](../../issues) com o nome, o link do `.iso`, a capa e a descrição.

Só entram jogos que os próprios autores distribuem de graça. **Jogos comerciais e BIOS não são fornecidos.**

### 🌐 Página do ODE no navegador

🔵 **PICO 2 W**

Com o Wi-Fi conectado, abra no navegador do celular ou do computador o **endereço IP** que o menu mostra em *Opções → Dispositivo ODE → Wi-Fi*. A página é servida pelo próprio ODE, na sua rede.

- **Opções do menu**, nos 6 idiomas, com uma prévia da tela principal que muda enquanto você mexe.
- **Capas e telas**: veja a que cada jogo tem e envie outra.
- **Jogos**: veja a lista e apague o que não quer mais.
- **Estado do console**: firmware, espaço do USB e da NVRAM, Wi-Fi e controles.

<p align="center"><img src="github/46-senha-pagina.png" width="420" alt="Senha da página mostrada na TV"></p>

**Segurança.** Com *Gerar senha de acesso: Sim*, a página pede uma senha de 4 números que aparece **na TV**, em qualquer tela do menu: só entra quem está na frente do console. *Permitir gravar pela página* liga e desliga o envio e a exclusão de arquivos.

### ⬇️ Atualizações e mídias pela internet

🔵 **PICO 2 W**

- **Atualizações** (*Opções → Dispositivo ODE → Atualizações*): o menu procura a versão nova do **menu** e do **firmware**, baixa, confere e instala. Com *Procurar ao conectar: Sim*, ele avisa quando sai uma versão.
- **Mídias dos seus jogos** (*Baixar mídias agora*): o menu olha os jogos do seu USB e baixa as capas, as telas e os vídeos deles. Para cada tipo: *Faltantes*, *Atualizar*, *Todas* ou *Não*.
- **Juntar no pacote**: junta as capas e as telas baixadas no `.pak`, que abre mais rápido em USB com muitos jogos.

### 🛡️ Atualização do firmware que não deixa você na mão

<p align="center"><img src="github/47-fw-gravado.png" width="420" alt="Firmware gravado"></p>

- **O console reinicia sozinho** no fim (firmware 1.0.9 e 2.0).
- 🔵 **PICO 2 W** — **Duas vagas (A/B), opcional**: o firmware novo vai para a vaga que não está em uso. Faltou energia no meio? O ODE liga no firmware de antes. O firmware novo não funcionou? **Ele volta sozinho.** *Informações do ODE* mostra em qual vaga o firmware está.
- 🔵 **PICO 2 W** — se o arquivo é recusado, o menu **diz o motivo**.
- O menu confere se o arquivo é da sua placa antes de gravar.

### 🔌 Primeira instalação no Pico 2 W

Num **Pico 2 W novo**, a primeira instalação é pelo cabo USB:

1. Segure o **BOOTSEL** e ligue o cabo no computador. Aparece um disco.
2. Arraste o **`TADEU_PICO2W_2.0.uf2`** para ele. Pronto.

Com isso funciona tudo: jogos, Wi-Fi, Bluetooth, página e atualização pelo menu.

**Opcional: proteção extra (firmware em duas vagas, A/B).** Só siga esta etapa se quiser a proteção extra. Com ela, se uma atualização falhar ou a energia cair no meio, o ODE volta sozinho para a versão anterior. Sem ela, nesse caso pode ser preciso regravar pelo cabo. É feita uma vez só, **antes** do firmware:

1. Segure o **BOOTSEL**, ligue o cabo e arraste o **`TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2`**.
2. O Pico reinicia e **volta sozinho como pendrive**. Se não voltar, segure o BOOTSEL e ligue de novo.
3. Arraste o **`TADEU_PICO2W_2.0.uf2`**.

Depois da primeira instalação, **atualize só pelo menu**.

---

## ⏰ Relógio de tempo real (RTC)

🟣 **TADEU** 1.0.5 ou mais novo (ou 🔵 2.0), com o módulo DS3231.

O 3DO nunca teve relógio. Com o firmware **TADEU 1.0.5** e um módulo **DS3231** ligado ao Pico do ODE, ele passa a ter:

- **Data, hora e temperatura** no menu principal (cada uma pode ser escondida nas Opções).
- **"Jogado: dd/mm/aaaa - hh:mm"** no painel do último jogo, nos Recentes e nas Estatísticas.
- **Arquivos com a data certa** no USB: os backups da NVRAM já saem com a data e a hora no nome.
- **Acerto pelo próprio console** em *Opções → Dispositivo ODE → Data e hora*, em 12 ou 24 horas.
- 🔵 **PICO 2 W** — **Acerto pela internet**, sozinho ao conectar o Wi-Fi, com o fuso horário que você escolher.
- **Aviso de pilha fraca**: se o relógio perdeu a hora, o menu avisa ao ligar e oferece acertar.
- **Formato por idioma**: dia/mês/ano e °C em português e espanhol; mês/dia/ano e °F em inglês.

São **4 fios** no Pico. O passo a passo, com o desenho dos pinos, está em **[docs/RTC.pt.md](docs/RTC.pt.md)**.

<p align="center"><img src="github/rtc-ds3231-pinos.png" width="560" alt="Ligação do DS3231 no Pico"></p>

### Detecção automática do relógio

Ao ligar, o menu pergunta ao ODE se existe um relógio e se ele está com a hora certa.

- **Com o módulo instalado**: a data, a hora e a temperatura aparecem, e as opções do relógio entram no menu.
- **Sem o módulo** (ou no firmware de fábrica): **nada aparece e nada muda**. Não há relógio zerado, mensagem de erro nem opção morta: o menu fica exatamente como sempre foi.
- **Com o módulo e a pilha fraca**: o menu avisa uma vez, ao ligar, e oferece acertar a hora.

Para conferir: *Opções → Dispositivo ODE → Recursos* mostra **Relógio (DS3231): Sim** ou **Não**.

---

## 🎮 Controles Bluetooth: a plaquinha (BSS138)

🔵 **PICO 2 W**, com uma plaquinha conversora de nível de 4 canais (BSS138).

O Pico 2 W fala Bluetooth, mas a porta de controle do 3DO trabalha em 5 V e o Pico em 3,3 V. Uma **plaquinha conversora de nível**, de poucos reais, faz a ponte entre os dois. Com ela o console passa a ter:

- **Até 4 controles Bluetooth**, em todos os jogos, junto com os controles com fio.
- **Mapa de botões, turbo, mouse e manche.**
- **Volta ao menu pelo controle**, com a combinação de botões que você escolher.
- **Bateria de cada controle** na tela principal, com aviso de bateria fraca.

São **7 fios**: 5 da plaquinha para o Pico (que também dá os 3,3 V, os 5 V e o terra) e 2 para a porta de controle. O passo a passo, com o desenho dos pinos, está em **[docs/BLUETOOTH.pt.md](docs/BLUETOOTH.pt.md)**.

<p align="center"><img src="github/bt-plaquinha-pinos.png" width="640" alt="Ligação da plaquinha BSS138 no Pico 2 W e na porta de controle"></p>

### Sem a plaquinha, nada quebra

- **Com a plaquinha**: os controles Bluetooth pareados entram na porta de controle e jogam.
- **Sem a plaquinha**: o menu, o Wi-Fi, o Homebrew, a página e os downloads funcionam normalmente. Só os controles Bluetooth não chegam ao console.
- **Sem nenhum controle Bluetooth conectado**: o Pico não mexe na porta, e o controle com fio funciona como sempre.

---

## 🕹️ Detecção automática do console

Ao ligar, o menu lê um trecho de 256 bytes da BIOS, calcula a assinatura e descobre em qual aparelho está rodando. É instantâneo (ler a BIOS inteira levaria uns 8 segundos).

| Console | Regiões reconhecidas |
|---|---|
| **Panasonic FZ-1** | EUA, Japão, Europa (PAL), unidades de desenvolvimento |
| **Panasonic FZ-10** | EUA, Japão, Europa (PAL) |
| **GoldStar** | EUA |
| **Sanyo TRY** | Japão |

Com isso o menu:

- mostra a **foto do seu console** no topo do menu principal e na tela de sucesso da atualização do firmware;
- informa console, região, assinatura da BIOS, sistema de vídeo, chips (MADAM, CLIO e o encoder de vídeo), memória livre, controles ligados e módulo FMV em *Opções → Console 3DO → Informações do console*;
- só mostra a extração da **ROM do FMV** se o módulo existe.

**NTSC ou PAL** é perguntado ao sistema, e a tela se ajusta sozinha. Uma revisão de BIOS que ainda não está na tabela aparece como "Desconhecido" e o menu funciona normalmente, só sem a foto.

---

## 🔌 Os firmwares

> [!CAUTION]
> # ⚠️ FAÇA BACKUP DO FIRMWARE ORIGINAL ANTES DE INSTALAR O TADEU
>
> O firmware TADEU foi testado no **Panasonic FZ-1** e no **FZ-10** com ODE. **Nas placas dual (ODE + CD-ROM) do FZ-10, em GoldStar e em Sanyo ele ainda foi pouco testado.** Se algo não funcionar no seu console, é o backup que traz a sua placa de volta ao que era.
>
> **Guarde uma cópia do firmware que está na sua placa hoje. Leva 5 minutos e só precisa ser feito uma vez.**
>
> 1. **Baixe o `picotool`**, o programa oficial da Raspberry Pi para o Pico (há versões prontas para Windows, macOS e Linux no repositório [pico-sdk-tools](https://github.com/raspberrypi/pico-sdk-tools/releases)).
> 2. **Ponha o Pico em modo BOOTSEL**: segure o botão BOOTSEL e ligue o cabo USB no computador. Aparece o disco **RPI-RP2**.
> 3. **Só no Windows — instale o driver com o [Zadig](https://zadig.akeo.ie/)**: abra o Zadig, escolha **RP2 Boot (Interface 1)** na lista (se não aparecer, marque *Options → List All Devices*), selecione **WinUSB** e clique em **Install Driver**. Sem isso o `picotool` não enxerga a placa.
> 4. **Salve a memória inteira da placa** (no Prompt de Comando, na pasta do `picotool`):
>    ```
>    picotool save -a firmware_original.uf2
>    ```
> 5. **Guarde o arquivo `firmware_original.uf2` em lugar seguro**, fora do cartão do ODE.
>
> **Para voltar ao firmware original:** ponha o Pico em BOOTSEL e arraste o `firmware_original.uf2` para o disco **RPI-RP2** (ou rode `picotool load firmware_original.uf2`).
>
> O *Backup do firmware* que existe no menu só funciona **depois** que o TADEU já está instalado. Ele não salva o firmware de fábrica.

A ODE SataTo3DO tem um firmware no Pico da placa. O menu roda com três:

- **De fábrica** — o que já vem na placa.
- 🟣 **TADEU 1.0.9** — o nosso, para o **Raspberry Pi Pico** comum. Opcional. Deixa tudo **muito mais rápido** e liga os recursos com o selo 🟣.
- 🔵 **TADEU 2.0** — o nosso, para o **Raspberry Pi Pico 2 W**. Faz tudo o que o 1.0.9 faz e liga o Bluetooth, o Wi-Fi e o que depende deles.

O **menu roda nos três**: ao ligar, ele pergunta ao ODE qual firmware e qual versão está ali, e só mostra o que aquele firmware sabe fazer. Nada trava por falta de recurso.

| Recurso | De fábrica | 🟣 TADEU 1.0.9 (Pico) | 🔵 TADEU 2.0 (Pico 2 W) |
|---|:---:|:---:|:---:|
| Menu completo, 6 exibições, vídeo, favoritos, estatísticas, saves, 6 idiomas | ✅ | ✅ | ✅ |
| Ícone dos controles com fio na tela principal | ✅ | ✅ | ✅ |
| Lista de jogos rápida (jogo do fim do USB abre em 2–4 s em vez de ~30 s) | — | ✅ | ✅ |
| Criar pastas no USB pelo console | — | ✅ | ✅ |
| Espaço livre do USB no menu | — | ✅ | ✅ |
| Backup e atualização do firmware pelo menu | — | ✅ | ✅ |
| Console reinicia sozinho depois de atualizar | — | ✅ | ✅ |
| Relógio, data, hora e temperatura (com o DS3231) | — | ✅ | ✅ |
| Otimizar USB, leitura direta (*seek*), capas e telas em pacote (.pak) | — | ✅ | ✅ |
| Um arquivo só para todas as placas do mesmo Pico (descobre a placa sozinho) | — | ✅ Pico comum | ✅ Pico 2 W |
| Controles Bluetooth, mapa de botões, turbo, mouse e manche | — | — | ✅ |
| Wi-Fi e hora pela internet | — | — | ✅ |
| Homebrew: lista, ficha e download | — | — | ✅ |
| Atualização do menu e do firmware pela internet | — | — | ✅ |
| Download das capas, telas e vídeos dos seus jogos | — | — | ✅ |
| Página do ODE no navegador | — | — | ✅ |
| Firmware em duas vagas (A/B, opcional), com volta automática | — | — | ✅ |
| Pasta `.3do` | — | — | ✅ |

Confira o que o seu ODE tem em *Opções → Dispositivo ODE → Recursos*. Tudo o que depende do TADEU está marcado com o selo 🟣 neste documento, e o que depende do Pico 2 W, com o selo 🔵.

<table>
<tr>
<td align="center"><b>Informações do ODE — TADEU</b><br><img src="github/16-ode-tadeu.png" width="380"></td>
<td align="center"><b>Informações do ODE — de fábrica</b><br><img src="github/18-ode-fabrica.png" width="380"></td>
</tr>
</table>

### 🟣 O que o TADEU muda por dentro

- **Lista por extensão**: os jogos são reconhecidos por `.cue` e `.iso` sem abrir cada arquivo. A conferência de verdade fica para a hora de jogar.
- **Paginação incremental**: avançar na lista continua de onde parou, em vez de recomeçar a pasta a cada página.
- **Criação de pastas** (`.config/`, `saves/`, `roms/`, `firmware/`).
- **Backup do firmware**: copia a flash do Pico para o USB, conferido byte a byte.
- **Atualização à prova de erro**: o firmware novo vai para uma área de espera, é conferido por CRC e só então aplicado. Se algo der errado, o firmware atual continua lá.
- **Sempre recuperável**: segure o BOOTSEL, ligue o Pico no PC e arraste um `.uf2`.
- **Número de série do chip**: o firmware sabe informar o identificador único do Pico.
- **Espaço do USB** (tamanho e livre).
- **Relógio DS3231**: data, hora, temperatura e estado da pilha.
- **Um código-fonte para as duas placas**: a original (RP2040-Plus, 4 MB) e a clone com Pico comum (2 MB).
- **Um arquivo só para todas as placas do mesmo Pico** (desde a 1.0.8): o firmware descobre sozinho a direção dos dados da placa, na primeira ligada, e guarda o ajuste na flash do Pico. Atualizar depois não apaga.
- **Otimizar USB ou SD** (1.0.7): o ODE confere em um instante se as pastas `covers`, `screenshots`, `videos` e `.config` estão no começo da raiz e, a pedido do menu, coloca todas lá só trocando nomes. Nenhum arquivo é copiado.
- **Leitura direta (*seek*)** (1.0.7): o comando de pular dentro de um arquivo aberto agora funciona de verdade. O menu usa para buscar a descrição do jogo; é a base para guardar todas as capas num arquivo só.

### 🛠️ O que o 1.0.9 e o 2.0 consertaram

Durante o desenvolvimento do 2.0 foram achados defeitos antigos, alguns vindos do firmware original. Todos foram corrigidos **nas duas linhas**:

- **Pendrive ou HD que parava de ler** (tela preta depois do logo, em laço, até desligar e ligar várias vezes ou formatar): era uma disputa entre os dois núcleos do Pico ao carregar o menu.
- **Biblioteca de arquivos nova, a FatFs R0.16**, com as correções de segurança de 2026.
- **Vários jogos seguidos sem desligar**: os arquivos dos jogos anteriores não eram fechados e, depois de alguns, nada mais abria.
- **Menu parado em "Lista guardada..."** depois de sair de um jogo pelo reset.
- **Botão EJECT da placa no meio do jogo** agora volta ao menu e troca de disco em jogo de vários discos.

Cada correção, com o que acontecia e a causa, está no **[histórico do firmware](docs/FIRMWARE.pt.md)**.

### ⏱️ Tempos: de fábrica, TADEU até 1.0.6 e TADEU 1.0.7

| | De fábrica | TADEU até 1.0.6 | TADEU 1.0.7 |
|---|:---:|:---:|:---:|
| Abrir um jogo do fim do USB | ~30 s | 2 a 4 s | 2 a 4 s |
| Achar a pasta de capas, a cada capa (≈650 itens na raiz, pasta no fim) | ~175 ms ¹ | ~175 ms | ~8 ms ² |
| Leituras do cartão para achar a pasta de capas | ~290 ¹ | ~290 | 3 |
| Buscar a descrição de um jogo | lê o arquivo desde o começo | lê o arquivo desde o começo | vai direto ao texto |
| Conferir se o cartão está otimizado | — | — | ~2 ms |
| Otimizar (uma vez por cartão) | — | — | 10 a 30 s |

¹ Não medido em separado: o firmware de fábrica abre arquivos do mesmo jeito que o TADEU até 1.0.6. ² Depois de otimizar; valor medido com a pasta no começo da raiz. Os tempos mudam com o cartão e com a quantidade de jogos.

### ⭐ Um firmware para cada Pico, sem escolher a placa

| Firmware | Serve em |
|---|---|
| 🟣 **TADEU 1.0.9** | **Todas as placas com o Raspberry Pi Pico comum** (RP2040, **sem Wi-Fi**). |
| 🔵 **TADEU 2.0** | **Todas as placas com o Raspberry Pi Pico 2 W** (**com Wi-Fi**). |

O firmware de um Pico não funciona no outro, e o menu não deixa gravar o arquivo errado.

> 🆕 **A versão atual para o Pico comum é a TADEU 1.0.9.** Ela mantém o firmware único, que chegou na 1.0.8, e traz as correções de leitura do USB: a biblioteca de arquivos nova (FatFs R0.16), o fim da tela preta em laço com pendrive ou HD e os outros defeitos listados em [O que o 1.0.9 e o 2.0 consertaram](#️-o-que-o-109-e-o-20-consertaram). Quem está na 1.0.8 pode atualizar pelo menu.

> 🏆 **Nenhum outro firmware de ODE do 3DO faz isso.** Não existe mais "DIR-HIGH" e "DIR-LOW": dentro de cada linha o arquivo é um só, e o firmware descobre a sua placa sozinho.

As placas do ODE usam um de dois chips de direção dos dados (74HC245 na original Waveshare, 74LVC4245 nas clones como tzmwx e TaiHu), e eles funcionam com o sinal invertido um do outro. Até a 1.0.7 havia um arquivo para cada, e gravar o errado dava tela preta. A 1.0.8 testa na primeira ligada, descobre a placa e guarda o ajuste no Pico. Acontece **uma vez só**, e atualizar o firmware depois não apaga o ajuste.

> ⚠️ **Tela preta na primeira vez? É normal!**
> 1. **Não desligue ainda.**
> 2. Espere o **LED do Pico piscar rápido** (10 a 30 segundos).
> 3. Desligue o console, espere 5 segundos e ligue de novo.
> 4. O menu abre. O ajuste ficou gravado e **isso não se repete**.
>
> LED piscando **devagar** = não conseguiu gravar. Desligue, ligue e repita.

Compatível com FZ-1, FZ-10, GoldStar e Sanyo; placas só com o ODE e placas ODE + CD-ROM com chave física; Pico de 2 MB ou de 4 MB.

### Somente ODE ou ODE + CD-ROM

O menu detecta sozinho quantas unidades existem e mostra em *Informações do ODE* como **"Somente ODE"** ou **"ODE + CD-ROM"**. O firmware é o mesmo para as duas.

### Placa de expansão (Xport)

O **mesmo `boot.iso`** funciona no ODE da porta de expansão. O menu reconhece a placa e aplica o ajuste de memória de que ela precisa.

**USB ou SD, sozinho:** a placa aceita pendrive e cartão microSD. O menu descobre qual dos dois está em uso e troca os textos do sistema inteiro: "Lendo o USB" vira "Lendo o SD", "Informações do USB" vira "Informações do SD", e assim por diante.

### 💿 CD de verdade no Xport, sem tirar a placa

> **O grande destaque desta versão.** O Xport fica na porta de expansão e o leitor de CD do console continua lá, mas o console sempre liga pelo Xport. Até agora, para jogar um disco original era preciso desligar tudo e tirar a placa: o menu de fábrica do Xport não tem essa função. **Este menu tem.**

<p align="center"><img src="github/20-xport-cd.png" width="820"></p>

Como funciona:

1. Com o Xport ligado, a tela principal ganha a caixa **CD**, em cima de **Jogos**. Ela fica **cinza escura** quando não há disco no leitor e **azul clara** quando há. (No ODE interno a caixa não aparece: ali o leitor de CD não existe.)
2. Escolha a caixa e aperte **A**. O menu guarda as suas listas, para a música e tira o Xport da porta.
3. **Panasonic FZ-10 (tampa):** a tela pede **"Abra a tampa do CD"** e depois **"Feche a tampa do CD"**. Dá para aproveitar e trocar o disco.
   **Consoles com bandeja (FZ-1, GoldStar, Sanyo):** o menu manda o leitor abrir e fechar a bandeja sozinho; se o leitor não obedecer, a tela pede para apertar o botão da bandeja.
4. A tela mostra **"Carregando o CD..."** e o console **reinicia sozinho no jogo do disco**.

**B** cancela em qualquer passo. Se o disco não iniciar, o Xport volta para a porta e o menu continua normalmente. Para voltar ao menu depois de jogar o CD, desligue e ligue o console.

> **Situação dos testes:** a troca foi confirmada em console real no **Panasonic FZ-10** (abrir e fechar a tampa leva o console para o disco). A abertura automática da **bandeja** nos outros modelos e esta primeira versão dentro do menu ainda estão em teste: se algo não funcionar no seu aparelho, [avise](../../issues).

### Descrição do jogo: você escolhe o que aparece

O **nome do jogo fica na faixa de cima** (se for maior que a faixa, rola devagar). Embaixo vem a **ficha do jogo**: "Jogado: 2x - Última 10/11/2026", **desenvolvedora**, **produtora**, gênero, ano, país e discos (um ícone por disco). Em *Opções > Aparência > Descrição* cada um desses dados pode ser **mostrado ou escondido**. Texto maior que o espaço **rola sozinho**, e rolar a descrição não para o vídeo.

A arrumação da tela acompanha as imagens escolhidas em *Mídias > Descrição*: com **uma imagem**, ela fica à esquerda e a ficha à direita; com **duas**, as duas ficam à esquerda e a ficha e o texto à direita; com **três** (capa, tela e vídeo), as imagens ficam em cima.

<p align="center"><img src="github/21-descricao-arrumacoes.png" width="820"></p>

---

## 📺 O menu

### Menu principal

Cinco caixas: **Favoritos**, **Jogos**, **Estatísticas**, **Recentes** e **Opções**, e embaixo o painel do **Último jogo**, com a capa, o nome e quando foi jogado. 🔵 **PICO 2 W** Com o Wi-Fi, entra a sexta caixa: **Homebrew**.

- No topo: a foto do console e a barra de espaço da **NVRAM** (os saves do console).
- 🟣 **TADEU** Ao lado, a barra de **espaço do USB ou SD**, com o tamanho e o espaço livre.
- 🟣 **TADEU** Embaixo: **data, hora e temperatura** (com o relógio instalado).
- Na faixa de baixo: um **ícone por controle** ligado (preto = com fio; 🔵 azul = Bluetooth, com a bateria) e 🔵 o **sinal do Wi-Fi**.
- No painel do último jogo: **A** abre a descrição, **P** joga direto.
- Favoritos, Recentes, Estatísticas e Último jogo podem aparecer no menu, dentro de Jogos, nos dois ou em nenhum.
- Dá para escolher em qual tela o console liga: Menu principal, Jogos, Favoritos ou Recentes.

### 🖼️ Os 6 modos de exibição

Escolha em *Opções → Aparência → Jogos → Exibição*.

| Modo | Como é |
|---|---|
| **Lista** | Nomes à esquerda; à direita a capa, a tela ou o **vídeo** do jogo, com ano, país, discos e favorito. |
| **Capas** | Grade de capas, a selecionada com borda vermelha. |
| **Carrossel** | Capa grande no centro e as vizinhas menores dos lados. |
| **Carrossel FX** | O carrossel em perspectiva, com reflexo no chão e animação. |
| **Vitrine** | Capa grande à esquerda e, ao lado, publicadora, produtora, gênero, ano, país e a **descrição** inteira. |
| **Faixa** | A **tela do jogo** e a descrição em cima; embaixo, uma fileira de capas que desliza. |

Em todos: faixa translúcida na capa com um ícone por disco e a estrela do favorito, e um CD no lugar da capa que faltar.

### Botões

| Onde | Botões |
|---|---|
| **Menu principal** | Direcional escolhe · **A** abre · **P** joga o último jogo |
| **Jogos** | **A** descrição · **B** volta · **C** favorita · **P** joga · **X** filtro · **L / R** pula para a letra anterior / próxima |
| **Vitrine e Faixa** | ◄ ► troca de jogo · ▲ ▼ rola a descrição |
| **Descrição** | **P** joga · **B** volta · **C** favorita · **X** vídeo ou tela em tela cheia · ◄ ► jogo anterior / próximo · ▲ ▼ rola o texto |
| **Favoritos** | **A** descrição · **B** volta · **C** tira dos favoritos · **P** joga |
| **Recentes e Estatísticas** | Iguais a Jogos, com **X** para limpar a lista |
| **Filtro** | **A** marca · **C** limpa · **B** aplica e volta |
| **Opções** | ▲ ▼ anda · ◄ ► ou **A** muda · **B** volta |

Segurar o direcional acelera a rolagem.

### A lista de jogos

- **Lista única ou por pastas**: por padrão, os jogos em subpastas (até 3 níveis) entram numa só lista em ordem alfabética. A opção nova **Mostrar jogos: Pastas** deixa navegar pelas pastas do cartão (entra com **A**, volta com **B**); pasta com um jogo só vira o próprio jogo.
- **Ordenação**: por nome, ano, gênero, produtora ou mais jogados. O **L / R** pula de grupo em grupo (letra, ano, gênero…).
- **Artigo na frente**: mostra "The Need for Speed" em vez de "Need for Speed, The".
- **Multi-disco**: os discos de um jogo viram uma entrada só (até 6 ícones, por número ou por letra). Ao jogar, todos entram na fila do ODE.
- **Até 800 jogos** no mesmo USB.
- **Lembrar a posição**: ao abrir Jogos, a seleção volta para o último jogo jogado.
- **Lista guardada**: o menu pode guardar a lista de jogos e ligar bem mais rápido (*Ler ao ligar*: Sim, Só se houver novos, Não).
- **Nome longo** rola sozinho, em 5 velocidades.
- **Formatos de jogo**: `.iso` e `.cue` + `.bin`. O gerador converte `.chd` no PC.

### Descrição do jogo

Capa, tela e vídeo do jogo (você escolhe a combinação entre 10), gênero, ano, país, produtora e a descrição completa. O **X** abre o vídeo ou a tela em tela cheia.

### Jogo iniciando

Ao apertar **P** aparece o cartão do jogo: capa, nome, gênero, ano e país, quantas vezes foi jogado e, em jogos de vários discos, "N discos adicionados na fila".

### ⭐ Favoritos, 🕑 Recentes e 📊 Estatísticas

- **Favoritos**: **C** marca e desmarca, com animação e som da estrela.
- **Recentes**: os últimos jogos. 🟣 **TADEU** Com o relógio, também a data e a hora de cada um.
- **Estatísticas**: ranking dos mais jogados, com o total de jogos e de partidas.
- Tudo fica guardado no USB, em `.config/`, e entra no backup das configurações.

### 🔎 Filtro

**X** na lista de jogos abre duas colunas, **Gênero** e **País**. Marque quantos quiser em cada uma; embaixo aparece quantos jogos passam no filtro.

---

## ⚙ Opções — o menu inteiro

Clique em cada seção para abrir. Tudo é gravado sozinho no USB (`.config/3doconfig.ode`).

<details>
<summary><b>🎨 Aparência</b></summary>

No console, esta seção é uma sanfona: abra um grupo por vez.

<details>
<summary>Menu principal</summary>

| Opção | Valores | O que faz |
|---|---|---|
| Favoritos | Menu e Jogos · Menu Principal · Jogos · Desligado | Onde a entrada dos Favoritos aparece. |
| Recentes | idem | Onde os Recentes aparecem. |
| Estatísticas | idem | Onde as Estatísticas aparecem. |
| Último jogado | idem | Painel do último jogo no menu e entrada "Último" no topo de Jogos. |
| Hora | Mostrar · Esconder | 🟣 **TADEU** Só aparece com o relógio. |
| Data | Mostrar · Esconder | 🟣 **TADEU** Só aparece com o relógio. |
| Temperatura | Mostrar · Esconder | 🟣 **TADEU** Só aparece com o relógio. |
| Espaço do USB | Mostrar · Esconder | 🟣 **TADEU** 1.0.4 ou mais novo. |
| Espaço da NVRAM | Mostrar · Esconder | Memória de saves do console. |
| Controles | Mostrar · Esconder | Os ícones dos controles ligados, na faixa de baixo. Em todas as placas. |
| Wi-Fi | Mostrar · Esconder | 🔵 **PICO 2 W** O sinal do Wi-Fi na faixa de baixo. |
| Homebrew | Mostrar · Esconder | 🔵 **PICO 2 W** A caixa Homebrew. |
| Tela ao ligar | Menu principal · Jogos · Favoritos · Recentes | Onde o console começa. |

</details>

<details>
<summary>Jogos</summary>

| Opção | Valores | O que faz |
|---|---|---|
| Exibição | Lista · Capas · Carrossel · Carrossel FX · Vitrine · Faixa | O modo de ver os jogos. |
| Ordenar por | Nome · Ano · Gênero · Produtora · Mais jogados | A ordem da lista. |
| Lembrar a posição | Ligado · Desligado | Abre Jogos no último jogo jogado. |
| Artigo na frente | Ligado · Desligado | "The Need for Speed" em vez de "Need for Speed, The". |
| Velocidade do nome | Muito lenta · Lenta · Normal · Rápida · Muito rápida | Rolagem dos nomes longos. |
| Letras | MAIÚSCULAS · minúsculas · Primeira maiúscula | Como os textos são escritos. |

</details>

<details>
<summary>Mídias</summary>

| Opção | Valores | O que faz |
|---|---|---|
| Lista | Desligado · Capa · Tela · Vídeo | O que aparece ao lado da lista (só no modo Lista). |
| Descrição | Desligado · Capa · Capa + Tela · Capa + Tela + Vídeo · Capa + Tela / Vídeo · Capa + Vídeo · Tela · Tela + Vídeo · Tela / Vídeo · Vídeo | O que a tela de descrição mostra. |
| Formato das capas | Original · Ambilight · Fundo preto · Esticada | Como aparece a capa que não tem a proporção da caixa (long box, caixa de CD). Veja [Formato das capas](#formato-das-capas). |

</details>

<details>
<summary>Tela</summary>

| Opção | Valores | O que faz |
|---|---|---|
| Tema | 3DO | O tema de cores. |
| Fundo | Padrão · Fibra de carbono · Aço escovado · Colmeia · Listras · Grade · Chapa · Vinheta · Pontos | O fundo de todas as telas. |
| Protetor de tela | Desligado · 1 · 3 · 5 · 10 minutos | O logo do 3DO e os consoles passeando pela tela. |

</details>

</details>

<details>
<summary><b>🎵 Áudio</b></summary>

| Opção | Valores | O que faz |
|---|---|---|
| Efeitos sonoros | Ligado · Desligado | Sons de andar, voltar, favoritar. |
| Música de fundo | Desligada · Órbita · Pixel Rush · Neon Drive · Nebulosa · Arcade · Deserto · Templo · Horizonte · Caravana · Aurora · Aleatória | 10 faixas, ou uma sorteada a cada vez que liga. |
| Volume da música | Barra de 0 a 10 | Muda na hora, com a música tocando. |

</details>

<details>
<summary><b>💾 Armazenamento e Saves</b></summary>

| Item | O que faz |
|---|---|
| **Gerenciador de armazenamento** | Duas abas, **Console (NVRAM)** e **USB (saves/)**. Copia um save ou todos de um lado para o outro e apaga saves do console. **L / R** troca de aba. |
| **Fazer backup da NVRAM** | Copia a memória de saves inteira (32 KB) para `saves/`. 🟣 **TADEU** Com o relógio, o arquivo leva a data e a hora no nome. |
| **Restaurar backup da NVRAM** | Devolve o último backup para o console. |
| **Diagnóstico da NVRAM** | Espaço usado, saves e se a memória está formatada. |

</details>

<details>
<summary><b>🔌 Dispositivo ODE</b></summary>

| Item | O que faz |
|---|---|
| **Informações do ODE** | Firmware, versão, placa, tipo (Somente ODE ou ODE + CD-ROM), relógio, temperatura e capas na memória. |
| **Recursos** | Diz "Sim" ou "Não" para cada recurso do seu ODE: relógio, temperatura, espaço do USB, lista rápida, backup e atualização. |
| **Informações do USB** | Jogos, discos e velocidade de leitura. 🟣 **TADEU** Também o tamanho e o espaço livre. |
| **Ler o USB de novo** | Relê a lista de jogos. |
| **Ler ao ligar** | Sim · Só se houver novos · Não. Com a lista guardada o console liga mais rápido. |
| **Otimizar USB** 🟣 **TADEU 1.0.7** | Verificar ao ligar · Desligado. Com microSD o menu mostra "Otimizar SD". Ao ligar, o menu confere se as pastas de mídia estão no começo do cartão; se não estão, pergunta se pode otimizar. |
| **Otimizar agora** 🟣 **TADEU 1.0.7** | Faz a otimização na hora: move as pastas de mídia para o começo do cartão e relê a lista de jogos. Leva até 30 s. |
| **Backup do firmware** 🟣 **TADEU** | Copia o firmware do ODE para `firmware/` no USB. |
| **Atualizar firmware** 🟣 **TADEU** | Grava `firmware/update.ode` (ou `.uf2`, ou `.3do`), mostra a **versão atual** e a **versão nova** antes de gravar, depois o percentual e a velocidade; **B** cancela antes de aplicar. No fim, o console **reinicia sozinho** (firmware 1.0.9 e 2.0). 🔵 No Pico 2 W o firmware vai para a outra vaga (A/B) e volta sozinho se não funcionar. |
| **Data e hora** 🟣 **TADEU** | Só aparece com o relógio. Acerta a data e a hora e escolhe 12 ou 24 horas. |
| **Testar o ODE e o USB** | Uma linha por item (firmware, jogos, velocidade, formato, espaço, capas, NVRAM, Wi-Fi), em verde, amarelo ou vermelho, com o que fazer. **C** mostra os detalhes técnicos; grava um relatório no USB. |
| **Controles Bluetooth** 🔵 | Lista dos conectados, parear, teste de botões e esquecer os controles. |
| **Aviso de bateria fraca** 🔵 | Desligado · 10% · 20% · 30%. |
| **Mapear botões** · **Turbo** · **Modo e mouse** · **Voltar ao menu pelo controle** 🔵 | Os ajustes dos controles Bluetooth. [Veja](#-controles-bluetooth). |
| **Wi-Fi** 🔵 | Procurar redes, conectar, detalhes e testes. |
| **Conectar ao ligar** 🔵 | Sim · Não. |
| **Gerar senha de acesso** 🔵 | Não · Sim. A página do ODE pede a senha que aparece na TV. |
| **Permitir gravar pela página** 🔵 | Sim · Não. |
| **Atualizações** 🔵 | Procura, baixa e instala o menu e o firmware novos. |
| **Procurar ao conectar** 🔵 | Sim · Não. |
| **Capas** · **Telas** · **Vídeos** 🔵 | Faltantes · Atualizar · Todas · Não: o que o *Baixar mídias agora* traz. |
| **Juntar no .pak** 🔵 | Automático · Sim · Não. |
| **Baixar mídias agora** · **Juntar no pacote agora** 🔵 | Fazem na hora. |
| **Fuso horário** · **Sincronização automática** 🔵 | A hora pela internet (com o DS3231). |

</details>

<details>
<summary><b>🕹️ Console 3DO</b></summary>

| Item | O que faz |
|---|---|
| **Informações do console** | Console, região, assinatura da BIOS, vídeo, processador, chips (MADAM, CLIO e o encoder de vídeo: Brooktree BT9101/BT9103, ANVIL ou VP536), DRAM, VRAM, NVRAM, controles ligados e módulo FMV. |
| **Ajuste de imagem** | Padrão de teste com grade, barras de cor e a borda da área visível. |
| **Teste de controle** | Foto do controle; cada botão acende na cor de quem apertou. **Até 8 controles**, cada um com a sua cor, com fio ou Bluetooth. Segure A + B + C por 5 s para sair. |
| **ROM do sistema** | Grava a BIOS do console em `roms/`. |
| **ROM da fonte** | Grava a ROM de fontes em `roms/`. |
| **ROM do FMV** | Só aparece se o módulo FMV está ligado. |
| **Memória RAM** | Grava a RAM em `roms/`. |

As gravações mostram o percentual na barra e, no fim, o tamanho e o tempo gasto.

</details>

<details>
<summary><b>🌐 Geral</b></summary>

| Item | O que faz |
|---|---|
| **Idioma** | Português · Español · English · Français · Italiano · Deutsch. Troca na hora. |
| **Sobre** | Versão do menu, firmware e versão do ODE e os agradecimentos. |
| **Fazer backup das configurações** | Guarda no USB uma cópia das configurações, dos recentes, dos favoritos e das estatísticas. |
| **Restaurar o backup** | Traz de volta a cópia guardada. |
| **Restaurar os padrões** | Volta as opções ao padrão. Favoritos, recentes e estatísticas não mudam. |
| **Assistente de configuração** | Abre de novo o assistente da primeira ligada. |

</details>

---

## 🎬 Mídias: capas, telas e vídeo

Tudo é preparado no PC pelo `generate_usb.py` e fica **na raiz do USB**, com o mesmo nome do arquivo do jogo.

| Pasta | Formato | Tamanho | Onde aparece |
|---|---|---|---|
| `covers/small/` | CEL 16 bits | até 56 × 78 | Grade de Capas e painel do último jogo |
| `covers/large/` | CEL 16 bits | até 100 × 140 | Lista, carrosséis, Vitrine, Faixa e descrição |
| `screenshots/medium/` | CEL 16 bits | até 120 × 90 | Lista, Faixa e descrição |
| `screenshots/large/` | CEL 16 bits | até 304 × 228 | Tela cheia (X na descrição) |
| `videos/` | **Cinepak** (`.cvd`) | 80 × 60 até 320 × 240 | Lista, descrição e tela cheia |

### Formato das capas

As capas são gravadas **na proporção da própria capa**: uma long box fica perto de 76 × 140, uma caixa de CD perto de 100 × 87, e a capa comum ocupa os 100 × 140 inteiros. Em *Opções → Aparência → Mídias → Formato das capas* você escolhe como o menu mostra as que não ocupam a caixa toda:

| Formato | Como fica |
|---|---|
| **Original** (padrão) | A capa na proporção dela, com a moldura em volta. |
| **Ambilight** | A capa no meio e um brilho nas cores da própria capa preenchendo a sobra. |
| **Fundo preto** | A capa no meio e a sobra preta. |
| **Esticada** | A capa esticada para a caixa inteira, como era até a 1.3. |

<p align="center"><img src="github/22-formato-das-capas.png" width="820" alt="Os quatro formatos das capas"></p>

Vale em todas as telas (Lista, Capas, carrosséis, Vitrine, Faixa, descrição e a capinha do menu principal). Na Lista, a capa sempre começa na altura da primeira linha de jogos. As imagens são reduzidas pela média de toda a área da imagem original, com nitidez leve e sem pontilhado.

### Vídeo em Cinepak

A prévia em vídeo usa **Cinepak**, o mesmo codec dos jogos de 3DO, com um decodificador próprio dentro do menu.

- **Tamanhos**: `mini` 80 × 60 · `box` 128 × 96 · `small` 160 × 120 (padrão) · `medium` 240 × 180 · `large` 320 × 240.
- **Padrão**: 15 quadros por segundo, 20 segundos, qualidade 4 (de 1 a 31; menor é melhor e maior).
- **Já prontos**: os vídeos deste repositório já estão convertidos nesse padrão; o gerador só copia. Quem converter os próprios vídeos escolhe o tamanho, os quadros por segundo e a duração.
- **Sem som**, lido do começo ao fim direto do USB.
- A conversão é feita pelo gerador com o **ffmpeg**, um vídeo por núcleo do PC ao mesmo tempo.
- O vídeo toca na caixa da lista, na descrição e em tela cheia. Qualquer botão para.

### Textos dos jogos

`.config/3dogamesdetails.ode` traz ano, gênero, produtora, publicadora e descrição de cada jogo. Ano, gênero e produtora são lidos uma vez ao ligar; a descrição é lida na hora em que aparece.

---

## 🛠️ Preparar o USB / SD

### Pelo navegador (recomendado)

Abra **[https://cyberrep.github.io/3doode/](https://cyberrep.github.io/3doode/)**, escolha o seu USB / SD e a página copia o menu, as capas, as telas, os vídeos e os textos dos seus jogos, já prontos. Funciona no Chrome e no Edge do computador, e a própria página tem o botão **Como usar**. 📖 **[Manual da página, passo a passo](docs/SITE.pt.md)**

Para converter os jogos (`.chd`, `.iso`), converter os seus próprios vídeos ou usar outro navegador, use o gerador abaixo.

### Pelo gerador (avançado)


Você baixa **um único arquivo**. Ele faz todo o resto com um assistente passo a passo (a primeira pergunta é o idioma):

- **baixa a arte que faltar** e gera as **capas** e as **telas** nos dois tamanhos;
- converte os **vídeos** para Cinepak;
- gera os **textos dos jogos** (ano, gênero, produtora, descrição);
- converte **`.chd` → `.bin/.cue`** e, se quiser, **`.iso` → `.bin/.cue`**;
- renomeia discos com nome genérico e **organiza** os jogos (na raiz ou em pastas por letra);
- **copia o `boot.iso`** para a raiz do USB;
- cria o arquivo de opções já no seu idioma;
- pergunta **qual é o seu Pico** (comum ou Pico 2 W) e **baixa e prepara o firmware** certo.

Ele **nunca apaga** os seus arquivos.

### Requisitos

- **Python** e, para converter vídeos, o **FFmpeg**. O [manual do gerador](docs/MANUAL.pt.md) traz os comandos prontos para copiar e colar no PowerShell.

### Passo a passo

1. Rode `py generate_usb.py` e siga o assistente.
2. Ponha o USB no ODE e ligue o console.
3. (Opcional) Para instalar o **firmware TADEU** pela primeira vez: segure o BOOTSEL, ligue o Pico no PC e arraste o `.uf2` do seu Pico para o disco que aparece. No **Pico 2 W** há uma etapa opcional de proteção extra ([Primeira instalação no Pico 2 W](#-primeira-instalação-no-pico-2-w)). Depois disso, as atualizações são pelo menu (e, no Pico 2 W, pela internet). ⚠️ **Antes, faça o backup do firmware original** (veja o alerta em *Os firmwares*).
4. (Opcional) Instale o **[relógio DS3231](docs/RTC.pt.md)**.
5. (Opcional, Pico 2 W) Instale a **[plaquinha dos controles Bluetooth](docs/BLUETOOTH.pt.md)**.

O manual completo do gerador está em **[docs/MANUAL.pt.md](docs/MANUAL.pt.md)**.

---

## 📂 Como fica o USB / SD

### 🔵 Estrutura nova: a pasta `.3do`

No **Pico 2 W** (firmware TADEU 2.0), tudo o que é do menu fica dentro de **uma pasta só, a `.3do`**. A raiz do pendrive fica limpa: só a `boot.iso` e os seus jogos.

```
boot.iso                 o menu
Jogo (USA).iso           os seus jogos (.iso ou .cue + .bin), na raiz ou em pastas
homebrew/                os jogos baixados pela tela Homebrew
.3do/                    a pasta principal do menu
├── config/
├── covers/
├── screenshots/
├── videos/
├── saves/
├── roms/
├── firmware/
└── temp/
```

| Pasta | O que guarda |
|---|---|
| **`.3do/`** | **A pasta principal.** Tudo o que o menu lê e grava fica aqui dentro. |
| `.3do/config/` | As suas opções (`3doconfig.ode`), os ajustes dos controles (`3docontroller.ode`), favoritos, recentes, estatísticas, os textos dos jogos, a lista de jogos guardada, a lista do Homebrew e as cópias de segurança. |
| `.3do/covers/` | As capas: `small/` (até 56 × 78), `large/` (até 100 × 140) e os pacotes `.pak`, incluindo o das capas do Homebrew. |
| `.3do/screenshots/` | As telas dos jogos: `medium/` e `large/` (tela cheia). |
| `.3do/videos/` | As prévias em vídeo (Cinepak, `.cvd`). |
| `.3do/saves/` | Os saves copiados do console e os backups da NVRAM. |
| `.3do/roms/` | A BIOS, a ROM de fontes, a ROM do FMV e a RAM extraídas do console. |
| `.3do/firmware/` | O backup do firmware do ODE e o arquivo de atualização. |
| `.3do/temp/` | Os downloads em andamento. Um download que caiu continua daqui. |

**A mudança é automática.** Na primeira ligada com o Pico 2 W, o menu cria a `.3do` e move para dentro as pastas antigas da raiz (`.config`, `covers`, `screenshots`, `videos`, `saves`, `roms` e `firmware`). É instantâneo: nada é copiado nem apagado, e as suas opções, favoritos e saves continuam valendo.

A página web e o gerador já gravam nesse formato quando o pendrive é de um Pico 2 W.

### Estrutura das outras placas

Nas **outras placas** (firmware de fábrica e TADEU 1.0.x):

```
boot.iso                 o menu
Jogo (USA).iso           os seus jogos (.iso ou .cue + .bin), na raiz ou em pastas
covers/small/            capas até 56x78
covers/large/            capas até 100x140
screenshots/medium/      telas pequenas
screenshots/large/       telas grandes (tela cheia)
videos/                  prévias em Cinepak (.cvd)
.config/                 opções, favoritos, recentes, estatísticas, textos dos jogos,
                         lista guardada e as cópias de segurança (.bak)
saves/                   saves copiados do console e backups da NVRAM
roms/                    ROMs e RAM extraídas do console
firmware/                backup do firmware e o arquivo de atualização
```

## 📦 O que tem neste repositório

```
boot/        o menu (boot.iso) — sempre a última versão
firmware/    o firmware TADEU (.uf2): 1.0.9 para o Pico comum (sem Wi-Fi) e 2.0 para o Pico 2 W (com Wi-Fi)
media/       capas, telas e vídeos já convertidos para o cartão, e a base de textos dos jogos
homebrew/    a lista dos jogos da tela Homebrew (homebrew.txt)
tools/       o gerador (generate_usb.py) e as ferramentas do PC
docs/        os manuais (página web, gerador, relógio DS3231, controles Bluetooth) e o histórico do firmware
```

---

## 🙏 Créditos

Feito sobre o trabalho de duas pessoas, a quem agradeço:

- **[Fixel](https://github.com/fixelsan/3do-ode-firmware)** — a placa ODE e o driver do ODE.
- **[FCare / SataTo3DO](https://github.com/FCare/SataTo3DO)** — o firmware base, de onde o TADEU nasceu.

🏆 **Um agradecimento especial ao MNEMO**, que criou o **primeiro ODE do 3DO** e abriu o caminho para todos os outros.

Também usamos:

- **[Bluepad32](https://github.com/ricardoquesada/bluepad32)**, do Ricardo Quesada — os controles Bluetooth do firmware TADEU 2.0.
- **Os autores dos homebrews** da lista, que continuam fazendo jogos para o 3DO, e o **[archive.org](https://archive.org/)**, que hospeda os arquivos.
- **[libretro-thumbnails](https://github.com/libretro-thumbnails/The_3DO_Company_-_3DO)** — parte das capas e telas que o gerador baixa.
- **[3do-devkit](https://github.com/trapexit/3do-devkit)**, do trapexit — o kit de desenvolvimento com que o menu é compilado.
- **[FFmpeg](https://ffmpeg.org/)** — a conversão dos vídeos para Cinepak.
- **[Pillow](https://python-pillow.org/)** e **[NumPy](https://numpy.org/)** — as imagens e a conversão de discos no gerador.
- **chdman** (do projeto MAME) — a conversão dos jogos em `.chd`.
- **Wikipedia** — a publicadora de cada jogo.

### 🧪 Testadores

Obrigado a quem testou cada versão no console de verdade:

- **[NandoGames](https://www.youtube.com/@NandoGamesBrasil)**
- **Luiz Ganso**
- **Otávio Augusto**

O menu vem sendo desenvolvido desde **10 de outubro de 2026**. A versão 1.0 foi reescrita do zero em novembro de 2026.

Jogos e BIOS **não** são fornecidos.

## 📝 Histórico

O histórico do menu e das ferramentas está em **[CHANGELOG.pt.md](CHANGELOG.pt.md)**, e o do firmware, em **[docs/FIRMWARE.pt.md](docs/FIRMWARE.pt.md)**.

---

## 💛 Sobre o projeto

**Feito com amor** por um dos maiores colecionadores de 3DO do Brasil — anos mergulhado no console, estudando e testando cada detalhe (com uma mãozinha do Claude pelo caminho).

🔧 Também estou trabalhando para rodar no **ODE do MNEMO**.

☕ **Curtiu o projeto? Você pode apoiar com uma doação:**

- PayPal: `compras@rodrigotadeu.com.br`
- Pix (chave aleatória): `7337eb1c-74f0-4d14-97bb-b49ff0265869`

## ⚖️ Licença

**Uso pessoal e gratuito.** Não é permitido modificar, descompilar, fazer engenharia reversa, vender (nem entregar junto com um produto vendido) ou usar este projeto para treinar inteligência artificial. O texto completo está em **[LICENSE.md](LICENSE.md)**; as partes feitas por outras pessoas e as licenças delas estão em **[THIRD-PARTY.md](THIRD-PARTY.md)**.

As mídias (capas, telas, vídeos) vêm de acervos públicos e são para uso pessoal.

> ⚠️ **Firmware do Pico 2 W e Bluetooth:** a parte de Bluetooth usa o **BTstack** (BlueKitchen), livre para uso pessoal e não comercial. **Vender placas com o firmware do Pico 2 W** depende da licença do BTstack: confira antes de vender. Detalhes em [THIRD-PARTY.md](THIRD-PARTY.md).
