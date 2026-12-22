# 🔧 Firmware TADEU — histórico de versões

[← Voltar ao início](../README.pt.md) · [English](FIRMWARE.md) · **Português** · [Español](FIRMWARE.es.md)

O firmware TADEU é o programa que roda no Pico da placa do ODE. Ele nasceu do [SataTo3DO, do FCare](https://github.com/FCare/SataTo3DO), e hoje tem **duas linhas**:

| Linha | Placa | Versão atual | Para quem |
|---|---|:---:|---|
| 🟣 **TADEU 1.0.9** | **Todas as placas com o Raspberry Pi Pico** (RP2040, **sem Wi-Fi**) | **1.0.9** | Quem fica com a placa como ela é. Sem rádio, com todas as correções. |
| 🔵 **TADEU 2.0** | **Todas as placas com o Raspberry Pi Pico 2 W** (RP2350, **com Wi-Fi**) | **2.0** | Quem quer Bluetooth, Wi-Fi, Homebrew, página do ODE e downloads. |

**São dois arquivos, um para cada Pico.** Cada um serve em todas as placas daquele Pico (original ou clone, só ODE ou ODE + CD-ROM, FZ-1, FZ-10, GoldStar e Sanyo) e descobre a placa sozinho. O firmware de um Pico não funciona no outro, e o menu não deixa gravar o arquivo errado.

As duas saem do mesmo código de leitura de disco: **toda correção feita numa linha vai para a outra**. O histórico do menu está no [CHANGELOG](../CHANGELOG.pt.md).

- [2.0 — a linha nova, para o Pico 2 W](#20---a-linha-nova-para-o-pico-2-w)
- [1.0.9 — o que mudou da 1.0.8 para a 1.0.9](#109---o-que-mudou-da-108-para-a-109)
- [1.0.8 e anteriores](#108---um-firmware-só-para-todas-as-placas-com-o-pico-comum)

---

## 2.0 — 🔵 a linha nova, para o Pico 2 W

> 🚀 **O ODE do 3DO com Bluetooth e Wi-Fi.** O TADEU 2.0 é **um arquivo só para todas as placas com o Raspberry Pi Pico 2 W**, colocado no lugar do Pico da placa. Ele parte do 1.0.8 (o firmware único, que descobre a placa sozinho), leva todas as correções do 1.0.9 e acrescenta tudo o que está abaixo. A numeração acompanha a do menu: firmware 2.0.x para o menu 2.0.

### 🎮 Controles Bluetooth

- **Até 4 controles Bluetooth**, com a biblioteca **Bluepad32**: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo e outros. Os pareamentos ficam guardados no Pico e não se perdem ao atualizar o firmware.
- **Entram pela porta de controle do 3DO**, por dois fios (relógio e dado), do mesmo jeito que um controle de verdade. Por isso funcionam em **todos os jogos**, sem alterar nada no console nem no jogo.
- **Com fio e Bluetooth juntos**: o Pico lê a própria linha de dado e descobre sozinho se há controle com fio. Havendo, ele é o jogador 1 e os Bluetooth vêm depois. Tirou o controle com fio, o Bluetooth volta a ser o jogador 1.
- **Filtro de ruído no fio do relógio**: sem ele os botões saíam trocados. Com o filtro, a ligação dispensa resistor.
- **Mapa de botões**, por controle ou para todos, com os nomes dos botões de cada marca.
- **Turbo** por botão, com a velocidade escolhida, e um botão para ligar e desligar.
- **Mouse e manche do 3DO emulados** por um controle Bluetooth, com a velocidade do mouse. A emulação só vale dentro do jogo: no menu o controle continua normal.
- **Combinação para voltar ao menu**, com os botões e o tempo escolhidos pelo usuário.
- **Bateria de cada controle** informada ao menu.
- **Convive com o mod de reset pelo controle (IGR).**
- Tudo fica guardado no arquivo `3docontroller.ode`, no pendrive.

### 📶 Wi-Fi

- **Procurar redes e conectar**, com a rede guardada nas opções do menu.
- **Conexão ao ligar**, com 3 tentativas, e reconexão quando o sinal cai.
- **Wi-Fi sem economia de energia** (mais estável) e **quieto durante o jogo**, para não atrapalhar a leitura do disco.
- **Sinal, canal, IP, máscara, gateway, DNS e MAC** informados ao menu, e os testes de ping, de nomes e de velocidade.
- **Hora pela internet (NTP)** com fuso horário, gravada no relógio DS3231.

### ⬇️ Downloads

- **http e https** (TLS 1.2), com redirecionamentos e links longos: baixa do GitHub (inclusive dos *Releases*) e do archive.org.
- **Direto para o pendrive**, em qualquer pasta que o menu pedir. O arquivo é baixado numa área de espera (`.3do/temp`) e só vai para o lugar quando chega inteiro.
- **Tamanho antes de baixar**, para o menu conferir o espaço.
- **Download que caiu continua de onde parou.**
- **Arquivos do sistema protegidos**: um download não pode gravar por cima do menu, das opções nem do registro de diagnóstico.
- **Capas, telas e vídeos dos seus jogos**: o ODE compara os jogos do pendrive com a biblioteca do projeto e baixa só o que falta.
- **Juntar no pacote (.pak)** as capas e as telas baixadas, pelo próprio ODE.
- **Atualização do menu (`boot.iso`) pela internet**, conferida por CRC antes de trocar. O menu anterior fica guardado: se o menu novo não abrir, o ODE **volta sozinho para o anterior**.

### 🌐 Página do ODE

- **Um site servido pelo próprio Pico**, na sua rede, para abrir no celular ou no computador.
- **Estado do console**: firmware, espaço do USB e da NVRAM, Wi-Fi e controles.
- **Todas as opções do menu**, nos 6 idiomas, com a prévia da tela principal. Enquanto a página está aberta, é ela quem manda nas opções, e o menu acompanha.
- **Capas e telas**: mostra a que o jogo já tem (solta ou de dentro do pacote) e recebe outra.
- **Apagar jogos**, inclusive dentro de pastas.
- **Senha de 4 números mostrada na TV** e a opção de proibir gravações pela página.
- **Baixar o registro de diagnóstico** pelo navegador.

### 🛡️ Atualização do firmware

- **Duas vagas (A/B), opcional** (veja a primeira instalação, abaixo): o firmware em uso nunca é tocado; o novo vai para a outra vaga. Depois de gravar, o Pico reinicia no firmware novo **em prova** e só o confirma quando o menu abre e fala com ele. Se o firmware novo travar, se o menu não abrir em 2 minutos ou se faltar energia, **volta sozinho para a vaga anterior**.
- **Recusa com motivo**: tamanho, arquivo incompleto, CRC, firmware de outro chip, firmware antigo demais para as vagas, arquivo que não é firmware ou erro ao gravar.
- **Proteção de chip**: o firmware informa ao menu qual é o Pico (RP2350, Pico 2 W), e um arquivo de outra placa não é aceito.
- **O console reinicia sozinho** no fim da atualização.
- **Gravação mais rápida**: 6 bytes por comando em vez de 4, e o rádio fica quieto enquanto o firmware é gravado.
- **Backup do firmware** só até o fim do firmware: arquivo menor e cópia mais rápida.

### 🔌 Primeira instalação (pelo cabo)

Num **Pico 2 W novo**: segure o **BOOTSEL**, ligue o cabo no computador e arraste o **`TADEU_PICO2W_2.0.uf2`**. Com isso funciona tudo (jogos, Wi-Fi, Bluetooth, página e atualização pelo menu).

**Opcional: proteção extra (duas vagas, A/B).** Só siga esta etapa se quiser a proteção extra; sem ela, se a energia cair no meio de uma atualização, pode ser preciso regravar pelo cabo. Uma vez só, antes do firmware:

1. Segure o **BOOTSEL**, ligue o cabo e arraste o **`TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2`**.
2. O Pico reinicia e volta sozinho como pendrive. Se não voltar, segure o BOOTSEL e ligue de novo.
3. Arraste o **`TADEU_PICO2W_2.0.uf2`**.

| Arquivo | Para que serve |
|---|---|
| `TADEU_PICO2W_2.0.uf2` | O firmware. É também o arquivo das atualizações. |
| `TADEU_PICO2W_2.0_STEP1_TABLE_AB.uf2` | Opcional. Prepara as duas vagas (A/B), antes do firmware. |
| `TADEU_PICO2W_2.0_UNDO_TABLE_AB.uf2` | Desfaz as duas vagas e devolve o Pico ao formato comum. |

### 📁 Arquivos e pastas

- **Comandos de arquivo para o menu**: mover, apagar, criar pasta, consultar e acrescentar no fim de um arquivo. É o que permite a pasta `.3do`, a migração automática do pendrive antigo e o jogo baixado entrar na lista sem reler o USB.
- **Pasta `.3do`**: o firmware lê as opções e os controles de `.3do/config` quando a pasta existe.
- **Formato do pendrive** (FAT32 ou exFAT) informado ao menu.
- **Vez no pendrive**: o rádio, a página e os downloads só mexem no pendrive quando a leitura do jogo ou da lista não está usando. Um não atropela o outro.

### 🐞 Correções (as mesmas da 1.0.9, e mais estas)

- **Capas com defeito por uma disputa entre os dois núcleos** do RP2350, na cópia dos dados do USB.
- **Resposta ao console perdida** em alguns comandos, quando a rotina de resposta rodava da flash: passou para a RAM.
- ***Só se houver novos* não achava o jogo novo**: a lista do pendrive vinha vazia quando o menu pedia a raiz duas vezes seguidas.
- **Apagar um jogo dentro de pasta pela página** respondia "não encontrado".
- **Tirar o controle com fio** com o Bluetooth conectado não devolvia o lugar de jogador 1.
- **Trava em "Lista guardada"** ao voltar de um jogo: o núcleo do USB fica fora do pendrive enquanto o outro lista as pastas.
- **Controle com fio contado mesmo com o `wired_bytes` fixo** no `3docontroller.ode` (antes vinha 0 e o ícone sumia). Deixe em `auto`, o padrão; com valor fixo diferente da porta, o registro de debug avisa.

### 🔧 Checkup e relógio

- **Checkup dos pinos**: o firmware testa os fios do relógio, a plaquinha dos controles e o botão de ejetar, e diz a função de cada pino. O menu mostra tudo desenhado em *Opções → Dispositivo ODE → Diagnóstico → Checkup do Pico*.
- **Indicador da plaquinha dos controles (BSS138)** em *Recursos*.
- **Relógio procurado com mais paciência**: ~200 ms ao ligar e de novo a cada 10 s no primeiro minuto. Pega o módulo sem pilha que demora a acordar, sem religar o console.
- **Comando desconhecido respondido**: um menu mais novo nunca trava perguntando algo que este firmware não tem.

### 🧾 Diagnóstico

- **`TADEU_DEBUG.TXT`**: um registro único no pendrive, ligado pelo menu quando o suporte pedir. Anota a partida, o pendrive, os comandos do menu, o Wi-Fi, os downloads, as atualizações, o botão EJECT, as trocas de disco e os resets do console. Logo no começo vêm o **checkup dos pinos** e a **configuração dos controles** (`wired_bytes` auto ou fixo, e o que a porta mediu).

---

## 1.0.9 — 🟣 o que mudou da 1.0.8 para a 1.0.9

> 🛠️ **Uma versão de estabilidade para o Pico comum.** Nada muda na tela: a 1.0.9 conserta o que foi achado durante o desenvolvimento do 2.0. Vários desses defeitos vinham do firmware original e existiam em todas as versões anteriores. **Se o seu pendrive ou HD às vezes não era lido, esta é a versão.**

### 💾 Leitura do USB

| O que acontecia | A causa | O que a 1.0.9 faz |
|---|---|---|
| **Tela preta depois do logo, em laço** (preto, logo, preto...), com pendrive ou HD que antes funcionava. Piorava depois de trocar a `boot.iso` algumas vezes; formatar "resolvia" por um tempo. A pessoa desligava e ligava várias vezes até pegar. | Ao montar o pendrive, os dois núcleos do Pico tentavam carregar o menu ao mesmo tempo. Às vezes um apagava o pedido do outro, e o firmware ficava "pronto" sem ter carregado nada. | Confere se o menu foi mesmo carregado e, se não foi, pede de novo (até 3 vezes). |
| **Depois de vários jogos seguidos sem desligar**, o jogo seguinte ou o menu não abria. | O arquivo do jogo anterior nunca era fechado. A biblioteca de arquivos tem um limite de arquivos abertos, e ele estourava. | Fecha o arquivo e a pasta anteriores antes de abrir os próximos. Dois pequenos vazamentos de memória a cada volta ao menu também saíram. |
| **Menu parado em "Lista guardada..."** depois de sair de um jogo pelo reset. | Ao lançar o jogo, o firmware esquecia de zerar em que ponto da pasta a listagem estava; na volta, continuava de um lugar que não existia mais. | A posição da listagem é zerada ao lançar o jogo e ao carregar o menu, e a leitura de pasta não fica mais presa quando o pendrive some. |
| **Leituras e gravações grandes** podiam sair erradas. | A contagem de setores por pedido era guardada num número pequeno demais (até 255). | Os pedidos são divididos em pedaços de 32 KB. |
| **Lixo no fim de um arquivo** lido pelo menu. | Quando o arquivo acabava antes do bloco de 2 KB, o resto vinha com a sobra da leitura anterior. | O resto do bloco vem zerado. |

### 📚 Biblioteca de arquivos nova: FatFs R0.16

- A biblioteca que lê FAT32 e exFAT passou da **R0.13a** para a **R0.16**, com as correções de segurança publicadas em 2026.
- Ela entra **sem nenhuma alteração**. O que é do ODE (o acesso ao USB, a busca de arquivos por nome, a data e a hora do relógio) fica numa camada separada, e trocar de versão no futuro vira trocar uma pasta.
- O uso da biblioteca foi revisto ponto por ponto: toda pasta e todo arquivo abertos são fechados, e só um núcleo do Pico mexe no pendrive de cada vez.

### 🔌 Conversa com o console

- **Troca de direção dos pinos de dados** na resposta ao console: a ordem da troca estava errada e podia causar falhas de leitura. Corrigida.
- **Botão EJECT da placa no meio do jogo**: não voltava ao menu, porque o aviso ao console era curto demais para ser visto durante o jogo. Agora volta; em jogo de vários discos, passa para o disco seguinte.
- **Pedir a raiz estando na raiz** reabre a pasta: o menu consegue se recuperar sem reler tudo.
- **Limites conferidos** nos comandos de leitura e gravação de arquivo do menu: um pedido maior que o bloco não escreve fora da área.

### 🔄 Atualização e backup

- **O console reinicia sozinho** depois de atualizar o firmware pelo menu. Não é mais preciso desligar e ligar.
- **Backup do firmware** só até o fim do firmware: antes, o que sobrava de versões antigas na memória ia junto, e o arquivo ficava grande e a cópia demorada.

### 🧾 Diagnóstico

- **`TADEU_DEBUG.TXT`**, o mesmo registro do Pico 2 W, gravado em `.3do/logs`, ligado pelo menu (em *Testar o ODE e o USB*, segurando L + R por 10 segundos) quando o suporte pedir. Anota a partida, o pendrive, as listagens, o botão EJECT, as trocas de disco e os resets. No começo vêm o **checkup dos pinos** e se o relógio foi achado.

### 🔧 Checkup, relógio e informações da placa

- **Checkup dos pinos**, o mesmo do Pico 2 W: o menu mostra o Pico desenhado em *Opções → Dispositivo ODE → Diagnóstico → Checkup do Pico*.
- **Informações da placa** (chip, revisão e memória) iguais às do Pico 2 W.
- **Relógio procurado de novo no primeiro minuto** depois de ligar.
- **Comando desconhecido respondido**: um menu mais novo nunca trava perguntando algo que este firmware não tem.
- **Recursos informados ao menu** num byte próprio: o menu sabe o que cada versão tem sem depender do número.

### O que não muda

- **Um arquivo só para todas as placas com o Pico comum (RP2040, sem Wi-Fi)**, como na 1.0.8: o firmware descobre a placa sozinho, e o ajuste que ele aprendeu continua valendo depois de atualizar.
- **Atualiza pelo menu**, a partir de qualquer TADEU.
- O relógio DS3231, o Otimizar USB, a leitura direta e os pacotes de capas continuam iguais.

---

## 1.0.8 — ⭐ um firmware só para todas as placas com o Pico comum

> 🏆 **Nenhum outro firmware de ODE do 3DO faz isso.** Acabou a dúvida "minha placa é DIR-HIGH ou DIR-LOW?" e acabou gravar o arquivo errado e ficar na tela preta. **Um arquivo só: o firmware descobre a placa sozinho.**

- 🧠 **Aprende a placa sozinho.** As placas do ODE usam um de dois chips de direção dos dados, que funcionam com o sinal invertido um do outro. Antes havia um arquivo para cada (DIR alto e DIR baixo). Agora, na primeira ligada, o firmware testa, descobre qual é a sua placa e guarda o ajuste dentro do Pico. Acontece uma vez só.
- 📦 **Um arquivo para tudo: `TADEU_1.0.8_HIBRIDA.uf2`.** Serve em FZ-1, FZ-10, GoldStar e Sanyo; em placas só com o ODE e em placas ODE + CD-ROM com chave física; em Pico de 2 MB ou de 4 MB.
- 🔁 **GoldStar / Sanyo: fim do logo repetindo.** Com o pendrive já plugado ao ligar, o logo ficava em laço. O USB agora começa 1 segundo depois do ODE (antes era 0,5 s).
- 🕐 **Placas com três 74LVC4245 (dual)**: o relógio só é iniciado depois do ODE e do USB, e a partida fica igual à do firmware original.
- 💾 **O ajuste não se perde.** Atualizar o firmware depois, pelo menu ou pelo BOOTSEL, mantém o que ele aprendeu. Em outra placa, de tipo diferente, o Pico aprende de novo.

> ⚠️ **Tela preta na primeira vez? É normal!**
> 1. **Não desligue ainda.**
> 2. Espere o **LED do Pico piscar rápido** (10 a 30 segundos).
> 3. Desligue o console, espere 5 segundos e ligue de novo.
> 4. O menu abre. O ajuste ficou gravado e **isso não se repete**.
>
> LED piscando **devagar** = não conseguiu gravar. Desligue, ligue e repita.

**Como instalar**
- **Já tem o TADEU**: grave o cartão pela página web (ou pelo gerador) e use *Opções → Dispositivo ODE → Atualizar firmware* no menu.
- **Não tem o TADEU**: faça antes o backup do firmware original; depois segure o BOOTSEL, ligue o Pico no PC e arraste o `TADEU_1.0.8_HIBRIDA.uf2`.

Nenhum comando do firmware mudou: o menu 1.6 e o 1.7 funcionam com a 1.0.8 sem alteração.

## 1.0.7
- ⚠️ **Antes de instalar o TADEU pela primeira vez, faça o backup do firmware original** com o `picotool` (passo a passo no README). O TADEU ainda não foi testado nas placas dual do FZ-10, nem em GoldStar e Sanyo.
- ⚡ **Otimizar USB: as pastas de mídia vão para o começo.**
  - **O problema.** Um cartão guarda os nomes dos arquivos numa lista, na ordem em que foram gravados. Para abrir uma capa, o ODE lê essa lista desde o começo até achar a pasta `covers`. Quando você copia os jogos primeiro e as mídias depois, a pasta fica no fim, depois de centenas de jogos, e cada capa custa essa leitura inteira. Num HD com 650 itens isso dava perto de 0,2 segundo por capa só para achar a pasta.
  - **Por que o computador não resolve.** No formato exFAT, o Windows sempre grava o que é novo no fim da lista. Renomear, mover ou copiar de novo pelo PC não muda a posição.
  - **O que o firmware faz.** O próprio ODE reorganiza a lista: tira as pastas `covers`, `screenshots`, `videos` e `.config` do lugar onde estão e as recoloca nas primeiras posições. São cerca de 20 operações de troca de nome. **Nenhum jogo e nenhuma capa são copiados ou apagados.**
  - **O resultado.** Nos testes, com 650 jogos na raiz, achar a pasta de capas caiu de cerca de 290 leituras do cartão para 3, em exFAT e em FAT32.
  - **Quanto demora.** Conferir se o cartão precisa leva um instante e é feito toda vez que o console liga. Otimizar leva de 10 a 30 segundos e só precisa ser feito **uma vez por cartão** (de novo só se você formatar ou recriar as pastas).
  - **Se a energia cair no meio**, na próxima vez o firmware percebe o que ficou pela metade e termina o serviço.
  - Precisa do menu **1.6** ou mais novo, que é quem pergunta e manda otimizar.
- 🎯 **Leitura direta dentro de um arquivo (*seek*).** O firmware agora pula para qualquer ponto de um arquivo aberto, em vez de ler tudo desde o começo. Com isso o menu busca a descrição de um jogo indo direto ao texto dele, e fica aberto o caminho para guardar todas as capas num arquivo só.
- 📦 **Arquivos: `TADEU_1.0.7_DIR-HIGH` e `TADEU_1.0.7_DIR-LOW`**, um para cada tipo de placa (veja a explicação na 1.0.6).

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

## 1.0.6
- 🕒 **O relógio se protege sozinho.** Ao ligar, o firmware procura o chip do relógio (DS3231). Se ele não existe na placa, os dois pinos do relógio são liberados e as funções de data e hora ficam desligadas, em vez de atrapalhar o resto.
- 📦 **Dois arquivos, um para cada tipo de placa: `TADEU_1.0.6_DIR-HIGH` e `TADEU_1.0.6_DIR-LOW`.**

**Qual arquivo usar: DIR-HIGH ou DIR-LOW?**

As placas do ODE têm um chip que controla o sentido dos dados entre o ODE e o console. Existem dois modelos desse chip, e eles funcionam com o sinal de direção invertido um em relação ao outro. O firmware precisa ser o da sua placa.

- **`TADEU_1.0.6_DIR-LOW`**: placa original Waveshare (chip 74HC245).
- **`TADEU_1.0.6_DIR-HIGH`**: placas clone, como tzmwx e TaiHu (chip 74LVC4245).

**Se gravar o errado:** o console mostra o logo do 3DO e depois a tela fica preta. Não estraga nada: ponha o Pico em modo BOOTSEL (segure o botão ao ligar no computador) e grave o outro arquivo.

## 1.0.5
- **Relógio de tempo real (DS3231)**: data, hora, temperatura e estado da pilha.
- **Arquivos gravados com data e hora** certas.
- Acerto do relógio pelo console.

## 1.0.4
- **Espaço do USB**: tamanho total e espaço livre informados ao menu.

## 1.0.3
- **Uma só base de código para as duas placas** (a original e a clone com Pico comum), escolhida na compilação.

## 1.0.2
- **Marcador de versão** dentro do firmware, que o menu lê e mostra.

## 1.0 e 1.0.1
- **Lista rápida por extensão**: os jogos são reconhecidos por `.cue` e `.iso` sem abrir cada arquivo. Lançar um jogo do fim do USB caiu de cerca de 30 s para 2 a 4 s.
- **Paginação incremental** da lista.
- **Criação de pastas** pelo console.
- **Backup do firmware** pelo console, conferido byte a byte.
- **Atualização pelo menu**, com área de espera, conferência por CRC e verificação de cada bloco gravado. O firmware em uso nunca é sobrescrito antes da conferência.
- **Atualização à prova de erro ao ligar**: confere antes e depois de copiar; se algo falhar, entra em modo de recuperação em vez de ligar quebrado.
- **Número de série do chip.**
- Abertura de arquivos corrigida: ler um arquivo que não existe não cria mais um arquivo vazio.
- Mapa da memória flash ajustado para chips de 2 MB.
- Recuperação sempre possível pelo BOOTSEL.

---
