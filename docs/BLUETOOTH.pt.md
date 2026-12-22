# 🎮 Controles Bluetooth no 3DO — instalação da plaquinha

[← Voltar ao início](../README.pt.md) · [English](BLUETOOTH.md) · **Português** · [Español](BLUETOOTH.es.md)

Com um **Raspberry Pi Pico 2 W** no ODE, o firmware **TADEU 2.0** e uma **plaquinha conversora de nível** de poucos reais, o seu 3DO passa a aceitar **controles Bluetooth**: DualSense, DualShock 4, Xbox, Switch Pro, 8BitDo e outros. Até **4 ao mesmo tempo**, junto com os controles com fio.

São **7 fios**: 5 da plaquinha para o Pico e 2 para a porta de controle. Quem instalou o relógio DS3231 consegue fazer.

---

## O que você ganha

- Controle sem fio em **todos os jogos**: o Pico entra na porta de controle do console, do mesmo jeito que um controle com fio.
- Controle com fio e Bluetooth **juntos**: o com fio é o jogador 1 e os Bluetooth vêm depois. Sem controle com fio, o Bluetooth é o jogador 1.
- Mapa de botões, turbo, mouse e manche do 3DO.
- Voltar ao menu pelo controle, sem levantar.
- A bateria de cada controle na tela principal, com aviso de bateria fraca.

## Detecção automática

Você não configura nada. Ao parear o primeiro controle, o Pico escuta a porta de controle e descobre sozinho se há um controle com fio ligado.

- **Sem a plaquinha**: o menu, o Wi-Fi, o Homebrew e os downloads funcionam normalmente. Só os controles Bluetooth não chegam ao console.
- **Sem controle Bluetooth conectado**: o Pico não mexe na porta. O controle com fio funciona como sempre.

## O que você precisa

| Item | Observação |
|---|---|
| **Raspberry Pi Pico 2 W** com o firmware **TADEU 2.0** | Já instalado no lugar do Pico da placa do ODE. O Pico comum e o Pico 2 sem "W" não têm rádio. |
| **Plaquinha conversora de nível, 4 canais, com BSS138** | O módulo azul comum, "bidirecional", com os pinos **LV, HV, GND, LV1 a LV4 e HV1 a HV4**. O Pico trabalha em 3,3 V e a porta de controle em 5 V: a plaquinha faz a ponte. |
| 7 fios finos | De preferência em cores diferentes. |
| Ferro de solda e estanho | Ponta fina. |

---

## A ligação

<p align="center"><img src="../github/bt-plaquinha-pinos.png" width="760" alt="Ligação do Pico 2 W, da plaquinha e da porta de controle"></p>

| Pino do Pico 2 W | Nome | Plaquinha | Vai para |
|:---:|---|:---:|---|
| **22** | GP17 | **LV1 — HV1** | **Pino 7** da porta de controle (relógio) |
| **25** | GP19 | **LV2 — HV2** | **Pino 9** da porta de controle (dado) |
| **36** | 3V3 (OUT) | **LV** | — |
| **39** | VSYS (5 V) | **HV** | — |
| **23** | GND | **GND** | — |

Os canais 3 e 4 da plaquinha ficam sem ligar. **A alimentação da plaquinha vem toda do Pico** (3,3 V, 5 V e GND): no console você solda só os dois fios de sinal.

**Como achar os pinos do Pico:** olhe o Pico de cima, com o conector USB para cima. Do lado direito, de cima para baixo, os pinos são 40, **39**, 38, 37, **36**... até o 21 lá embaixo. O **39** é o segundo e o **36**, o quinto. O **22** é o penúltimo, o **23** fica logo acima dele e o **25**, dois acima.

**A porta de controle** é ligada **por dentro do console**, na solda do conector do controle 1: o **pino 7** é o relógio e o **pino 9** é o dado.

> ⚠️ **Não troque o LV com o HV.** O **LV** vai no **3V3 (pino 36)** e o **HV** vai no **5 V (pino 39)**. Com 5 V no lado LV, a plaquinha manda 5 V para os pinos do Pico e pode danificá-lo.

> ⚠️ **Não ligue o Pico direto na porta de controle**, nem só com resistores. A porta trabalha em 5 V.

> ℹ️ **Sem resistor em série.** O firmware tem filtro de ruído e não precisa de resistor nos fios de relógio e de dado. Com resistor, o controle com fio e o Bluetooth não funcionam juntos.

---

## Passo a passo

1. **Desligue o console da tomada** e abra-o até chegar na placa do ODE e na solda do conector do controle.
2. **Confira o firmware**: em *Opções → Dispositivo ODE → Informações do ODE* deve aparecer **TADEU 2.0** e, na linha *Rádio*, **Bluetooth + Wi-Fi**.
3. **Solde os fios na plaquinha**: LV, HV, GND, LV1, LV2, HV1 e HV2.
4. **Solde no Pico**: LV1 no pino 22, LV2 no pino 25, LV no pino 36, HV no pino 39 e GND no pino 23.
5. **Solde no console**: HV1 no pino 7 da porta de controle e HV2 no pino 9.
6. **Confira com o multímetro**, console ligado no menu e sem controle com fio: o fio do **pino 9** deve marcar perto de **5 V**. Se marcar zero, falta o 5 V no pino HV (confira o fio do pino 39).
7. **Isole a plaquinha** com fita e prenda onde não encoste em nada de metal.
8. **Feche o console e ligue.**

## Parear o primeiro controle

1. Abra *Opções → Dispositivo ODE → Controles Bluetooth → Parear novo controle*.
2. Ponha o controle em modo de pareamento:

| Controle | Como |
|---|---|
| **DualSense / DualShock 4** | Segure **Share (Create) + PS** até a luz piscar rápido. |
| **Xbox** | Segure o botão de parear, em cima do controle. |
| **Switch Pro** | Segure o botão **sync**, em cima do controle. |
| **8BitDo** | Veja o manual do controle (use o modo que imita um dos de cima). |

3. A tela mostra **"Controle conectado!"**. O pareamento fica guardado: da próxima vez é só ligar o controle.
4. Abra *Teste de botões* e aperte tudo: cada botão acende na linha do seu controle.

A ordem de conexão é a ordem dos jogadores. Com um controle com fio na porta, ele é o jogador 1.

## Ajustes

Todos ficam em *Opções → Dispositivo ODE*, no grupo **CONTROLES**:

| Item | O que faz |
|---|---|
| **Mapear botões** | Para todos os controles ou para um só: escolha a linha (A, B, C, L, R, P, X) e aperte o botão do seu controle. |
| **Turbo** | Normal ou Turbo para cada botão, a velocidade (toques por segundo) e um botão do controle para ligar e desligar. |
| **Modo e mouse** | Controle, Mouse ou Manche, por controle, e a velocidade do mouse. Vale nos jogos que aceitam mouse e manche. |
| **Voltar ao menu pelo controle** | A combinação de botões (o padrão é A + B + C + P + X) e por quantos segundos segurar. |
| **Aviso de bateria fraca** | Desligado, 10%, 20% ou 30%. O aviso aparece na tela principal e repete na metade do valor. |

Os ajustes ficam no arquivo `3docontroller.ode`, no pendrive.

---

## Se algo não funcionar

| O que acontece | O que olhar |
|---|---|
| O controle pareia, o ícone azul aparece, mas **nada responde** | O fio do relógio (pino 7 → HV1 → LV1 → pino 22). Sem ele, o console não vê os controles Bluetooth. |
| **Botões trocados ou sozinhos** | HV1 e HV2 invertidos, ou resistor em série nos fios. |
| Não sabe se a plaquinha está ligada | *Opções → Dispositivo ODE → Recursos*: **Controlador (BSS138)** diz Sim ou Não. O *Checkup do Pico* (em *Diagnóstico*) mostra os pinos 22 e 25. |
| Com fio e Bluetooth juntos se atrapalham (o B só funciona apertando nos dois) | Deixe `wired_bytes=auto` no `3docontroller.ode`. Um valor fixo errado põe o Bluetooth em cima do controle com fio. |
| Só funciona **com um controle com fio ligado** | Falta o 5 V no pino HV da plaquinha (fio do pino 39 do Pico). Meça o pino 9: tem de dar perto de 5 V. |
| O **controle com fio parou** depois da instalação | Curto entre os pinos 7 e 9, ou a plaquinha ligada ao contrário (LV e HV trocados). |
| O console **reinicia sozinho** e você tem um mod de reset pelo controle (IGR) | Atualize o firmware: as versões atuais convivem com o IGR. |
| O controle **não aparece** para parear | Confira se ele está mesmo em modo de pareamento e se já não está pareado com outro aparelho por perto. |

<p align="center"><img src="../github/56-recursos-bss138.png" width="380" alt="Recursos: Controlador (BSS138) Sim"> <img src="../github/54-checkup-pico2w.png" width="380" alt="Checkup do Pico 2 W: o relógio com fio solto"></p>

Para tirar tudo: *Controles Bluetooth → Esquecer todos os controles* apaga os pareamentos. Sem controle Bluetooth conectado, o Pico não toca na porta de controle.
