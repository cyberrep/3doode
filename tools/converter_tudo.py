#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
converter_tudo.py  -  converte TODA a biblioteca de midias do 3DO ODE para o formato do cartao.

Le as suas pastas de ORIGEM (dentro da pasta das midias):
    covers/        imagens das capas   (png, jpg, webp...)
    covers/homebrew/  capas dos jogos da lista Homebrew (mesmo nome do bloco [Nome] do homebrew.txt)
    screenshots/   imagens das telas
    videos/        videos              (mp4, avi, mkv...)

e cria a pasta  media/  ja no formato que a pessoa usa no cartao:
    media/covers/small         capas 56x78      (.cel)
    media/covers/large         capas 100x140    (.cel)
    media/screenshots/medium   telas 120x90     (.cel)
    media/screenshots/large    telas 304x228    (.cel)
    media/videos               previas em Cinepak (.cvd), no tamanho, quadros por segundo e segundos escolhidos
    media/covers/homebrew.pak  as capas de covers/homebrew/ num arquivo so (a tela Homebrew do menu
                               baixa ele uma vez e mostra as capas na hora)

As capas de covers/homebrew/ tambem vao para media/covers/small e large, como as outras: quando a
pessoa baixa o jogo, o menu pega a capa, a tela e o video dele igual aos outros jogos.

Usa as funcoes do proprio generate_usb.py (deixe-o ao lado deste arquivo), entao o resultado e
identico ao que o gerador grava. Depois, o sobe_3doode.py so manda essa pasta media/ para o GitHub.

USO:
  py converter_tudo.py                 (pergunta tudo, passo a passo)
  py converter_tudo.py --sim           (sem perguntas: usa as respostas da ultima vez / os padroes)
  py converter_tudo.py --limpar        (tambem apaga da media/ o que nao tem mais origem)
  py converter_tudo.py --jogo "Where's Derpy"
                                       (SO esse jogo: procura a capa, a tela e o video com esse nome
                                        nas pastas de origem e converte de novo, sem perguntas, com as
                                        opcoes da ultima vez. Pode repetir: --jogo "A" --jogo "B")

So converte o que e NOVO ou foi ALTERADO: guarda em converter_tudo.estado.json (na pasta das midias) o
tamanho e a data de cada origem e as opcoes usadas. Trocou a imagem/o video, ou mudou tamanho, fps,
segundos ou preparo: so esses sao refeitos.
  py converter_tudo.py --midias "C:\...\Game List e Midias" --tamanho small --fps 15 --seg 20 --sim

PRECISA: Python e, para os videos, o FFmpeg (winget install -e --id Gyan.FFmpeg).
"""
import os, struct, sys, time, argparse, configparser, json

# Pasta padrao das midias. Se ela nao existir neste computador, vale a pasta de onde o script foi chamado.
MIDIAS_PADRAO = r"B:\OneDrive\Games\Projetos\3do\Game List e Midias"
if not os.path.isdir(MIDIAS_PADRAO):
    MIDIAS_PADRAO = os.getcwd()
HERE = os.path.dirname(os.path.abspath(__file__))
INI = os.path.join(HERE, "converter_tudo.ini")
SAIDA = "media"
# O que ja foi convertido, de qual origem e com quais opcoes (fica na pasta das midias, fora da media/).
ESTADO = "converter_tudo.estado.json"

ORIGENS = {"covers": {"covers", "cover", "capa", "capas"},
           "screenshots": {"screenshots", "screenshot", "tela", "telas"},
           "videos": {"videos", "video"}}
TAMANHOS = [("mini", 80, 60), ("box", 128, 96), ("small", 160, 120), ("medium", 240, 180), ("large", 320, 240)]
PADRAO = {"midias": MIDIAS_PADRAO, "capas": "s", "telas": "s", "videos": "s", "tamanho": "small", "fps": "15",
          "seg": "20", "inicio": "0", "q": "4", "preparo": "texto", "refazer": "n"}


# ------------------------------------------------------------------ utilitarios
def find_dir(base, names):
    try:
        for d in sorted(os.listdir(base)):
            if d.lower() in names and os.path.isdir(os.path.join(base, d)):
                return os.path.join(base, d)
    except OSError:
        pass
    return None


# --jogo: so os arquivos com esses nomes (sem a extensao; vazio = todos).
JOGOS = []


def arquivos(d, exts):
    if not d or not os.path.isdir(d):
        return []
    return sorted(os.path.join(d, f) for f in os.listdir(d)
                  if os.path.isfile(os.path.join(d, f)) and not f.startswith("._")
                  and os.path.splitext(f)[1].lower() in exts)


def pasta_homebrew(midias):
    """covers/homebrew/ (as capas da lista Homebrew), ou None."""
    return find_dir(find_dir(midias, ORIGENS["covers"]) or "", {"homebrew"})


def fontes(midias, tipo, exts):
    d = find_dir(midias, ORIGENS[tipo])
    if not d:
        return []
    todos = arquivos(d, exts)
    if tipo == "covers":
        # As capas do Homebrew viram capas normais tambem (mesmas pastas de saida).
        todos = sorted(todos + arquivos(pasta_homebrew(midias), exts))
    if not JOGOS:
        return todos
    sel = []
    for j in JOGOS:
        jl = j.lower()
        iguais = [p for p in todos if os.path.splitext(os.path.basename(p))[0].lower() == jl]
        # Sem o nome exato: o que contem o nome (ex.: "Derpy" acha "Where's Derpy.png").
        sel += iguais or [p for p in todos if jl in os.path.splitext(os.path.basename(p))[0].lower()]
    return sorted(set(sel))


def carregar_gerador(midias):
    """importa o generate_usb.py como modulo (ao lado deste arquivo, ou na pasta das midias)."""
    import importlib.util
    for d in (HERE, os.path.join(HERE, "tools"), midias, os.path.join(midias, "tools"), os.path.join(midias, "scripts")):
        p = os.path.join(d, "generate_usb.py")
        if os.path.isfile(p):
            # Outra copia do generate_usb.py, diferente desta, em outra das pastas: avisa (uma copia antiga
            # esquecida na raiz ja fez as capas sairem esticadas).
            try:
                meu = open(p, "rb").read()
                for d2 in (HERE, os.path.join(HERE, "tools"), midias, os.path.join(midias, "tools"), os.path.join(midias, "scripts")):
                    p2 = os.path.join(d2, "generate_usb.py")
                    if os.path.isfile(p2) and os.path.normcase(os.path.abspath(p2)) != os.path.normcase(os.path.abspath(p)) \
                            and open(p2, "rb").read() != meu:
                        print("  AVISO: ha outro generate_usb.py, diferente, em %s (este nao e usado; apague se for antigo)" % p2)
            except OSError:
                pass
            spec = importlib.util.spec_from_file_location("generate_usb_mod", p)
            g = importlib.util.module_from_spec(spec)
            argv, sys.argv = sys.argv, [p]
            try:
                spec.loader.exec_module(g)
            finally:
                sys.argv = argv
            return g, p
    raise SystemExit("Nao achei o generate_usb.py. Deixe-o ao lado do converter_tudo.py.")


def tam_txt(n):
    return ("%.1f MB" % (n / 1048576.0)) if n >= 1048576 else ("%d KB" % ((n + 1023) // 1024))


def tempo_txt(s):
    s = int(round(s))
    m, s = divmod(s, 60)
    if m >= 60:
        return "%d h %02d min" % (m // 60, m % 60)
    return ("%d min %02d s" % (m, s)) if m else ("%d s" % s)


def pasta_tam(d):
    n = t = 0
    if os.path.isdir(d):
        for f in os.listdir(d):
            p = os.path.join(d, f)
            if os.path.isfile(p) and not f.startswith("."):
                n += 1; t += os.path.getsize(p)
    return n, t


def velho(saida, origem):
    return (not os.path.isfile(saida)) or os.path.getsize(saida) == 0 or os.path.getmtime(saida) < os.path.getmtime(origem)


def assinatura(origem, opcoes):
    """o que identifica uma conversao: tamanho e data da origem + as opcoes usadas."""
    st = os.stat(origem)
    return {"tam": st.st_size, "data": int(st.st_mtime), "op": opcoes}


def situacao(estado, base, origem, saidas, opcoes):
    """'novo' (nao existe a saida), 'alterado' (a origem ou as opcoes mudaram) ou '' (esta em dia).
    Saida que ja existia antes de haver o arquivo de estado vale pela data (como era antes)."""
    if any((not os.path.isfile(o)) or os.path.getsize(o) == 0 for o in saidas):
        return "novo"
    ant = estado.get(os.path.relpath(saidas[0], base).replace(os.sep, "/"))
    if ant is None:
        return "alterado" if any(velho(o, origem) for o in saidas) else ""
    return "" if ant == assinatura(origem, opcoes) else "alterado"


# ------------------------------------------------------------------ perguntas
def perg(txt, padrao):
    r = input("%s [%s]: " % (txt, padrao)).strip().strip('"')
    return r or padrao


def perg_sn(txt, padrao):
    while True:
        r = perg(txt + " (s/n)", padrao).lower()[:1]
        if r in ("s", "n", "y"):
            return "s" if r in ("s", "y") else "n"


def perg_num(txt, padrao, mn, mx):
    while True:
        r = perg(txt, padrao)
        try:
            v = float(r.replace(",", "."))
            if mn <= v <= mx:
                return ("%g" % v)
        except ValueError:
            pass
        print("   Digite um numero de %g a %g." % (mn, mx))


def perg_lista(txt, itens, padrao):
    """itens = [(chave, descricao)]; aceita o numero ou a chave."""
    print(txt)
    for i, (k, d) in enumerate(itens, 1):
        print("   %d) %-10s %s%s" % (i, k, d, "   <- atual" if k == padrao else ""))
    chaves = [k for k, _ in itens]
    while True:
        r = perg("   Escolha", padrao).lower()
        if r in chaves:
            return r
        if r.isdigit() and 1 <= int(r) <= len(itens):
            return chaves[int(r) - 1]


def assistente(c, g):
    print("\n=== 3DO ODE - converter tudo ===\n")
    while True:
        c["midias"] = perg("1. Pasta das midias (onde estao covers, screenshots e videos)", c["midias"])
        if os.path.isdir(c["midias"]):
            break
        print("   Essa pasta nao existe.")
    nc = len(fontes(c["midias"], "covers", g.IMG_EXT))
    nt = len(fontes(c["midias"], "screenshots", g.IMG_EXT))
    nv = len(fontes(c["midias"], "videos", g.VIDEO_EXT))
    print("   Achei: %d capas, %d telas, %d videos de origem.\n" % (nc, nt, nv))

    c["capas"] = perg_sn("2. Converter as CAPAS (56x78 e 100x140)?", c["capas"]) if nc else "n"
    if c["capas"] == "s":
        # (O "preparo da imagem" nao e mais perguntado: desde o boot 1.4 so existe a imagem limpa.)
        c["preparo"] = "limpa" if "limpa" in g.CEL_PRESETS else c["preparo"]
    c["telas"] = perg_sn("3. Converter as TELAS (120x90 e 304x228)?", c["telas"]) if nt else "n"
    c["videos"] = perg_sn("4. Converter os VIDEOS (Cinepak)?", c["videos"]) if nv else "n"
    if c["videos"] == "s":
        c["tamanho"] = perg_lista("   Tamanho do video:", [(k, "%dx%d" % (w, h)) for k, w, h in TAMANHOS], c["tamanho"])
        c["fps"] = perg_num("   Quadros por segundo (1 a 30)", c["fps"], 1, 30)
        c["seg"] = perg_num("   Segundos de cada video (1 a 600)", c["seg"], 1, 600)
    c["refazer"] = perg_sn("5. Refazer TUDO? (n = so o que e novo ou mudou: origem trocada, tamanho, fps, segundos ou preparo)", c["refazer"])
    return c


# ------------------------------------------------------------------ conversao
# ------------------------------------------------------------------ homebrew.pak
# O pacote das capas da tela Homebrew do menu: o mesmo formato dos pacotes do generate_usb
# (big-endian): "3DPK", 1, 0, quantas (2 bytes); quantas x {hash, posicao} em ordem de hash;
# as imagens .cel. Cada jogo entra duas vezes: a capa grande (hash do nome) e a pequena
# (hash do nome + "#small"). hash = FNV-1a 32 com A-Z em minusculas (igual ao menu).
PAK_HB = "homebrew.pak"


def pak_hash(nome):
    h = 2166136261
    for b in nome.encode("utf-8"):
        if 65 <= b <= 90:
            b += 32
        h = ((h ^ b) * 16777619) & 0xffffffff
    return h


def monta_pak_homebrew(midias, out, exts):
    """Monta media/covers/homebrew.pak com as capas de covers/homebrew/ ja convertidas.
    Devolve a linha do resumo (ou None quando nao ha a pasta covers/homebrew/)."""
    import unicodedata
    d = pasta_homebrew(midias)
    destino = os.path.join(out, "covers", PAK_HB)
    if not d:
        return None
    itens, faltam, iguais = {}, [], []
    for p in arquivos(d, exts):
        nome = unicodedata.normalize("NFC", os.path.splitext(os.path.basename(p))[0])
        for tam, suf in (("large", ""), ("small", "#small")):
            cel = os.path.join(out, "covers", tam, os.path.splitext(os.path.basename(p))[0] + ".cel")
            if not os.path.isfile(cel):
                faltam.append(nome)
                break
            k = pak_hash(nome + suf)
            if k in itens and itens[k][0] != nome:
                iguais.append("%s / %s" % (itens[k][0], nome))
                continue
            itens[k] = (nome, cel)
    if not itens:
        if os.path.isfile(destino):
            os.remove(destino)
        return "homebrew.pak: nenhuma capa em covers/homebrew/ convertida (pacote nao gerado)"
    if len(itens) > 1000:
        return "homebrew.pak: NAO gerado - %d capas (o limite e 500 jogos)" % (len(itens) // 2)
    chaves = sorted(itens)
    pos, tab, corpo = 8 + 8 * len(chaves), [], []
    for k in chaves:
        with open(itens[k][1], "rb") as fp:
            dado = fp.read()
        dado += b"\0" * (-len(dado) % 4)
        tab.append(struct.pack(">II", k, pos))
        corpo.append(dado)
        pos += len(dado)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    tmp = destino + ".tmp"
    with open(tmp, "wb") as fp:
        fp.write(b"3DPK" + bytes([1, 0]) + struct.pack(">H", len(chaves)) + b"".join(tab) + b"".join(corpo))
    os.replace(tmp, destino)
    linha = "homebrew.pak: %d jogos, %s" % (len(chaves) // 2, tam_txt(pos))
    if faltam:
        linha += " (sem o .cel convertido, ficaram de fora: %s)" % ", ".join(sorted(set(faltam))[:10])
    if iguais:
        linha += " (nomes com o mesmo codigo, so o primeiro entrou: %s)" % ", ".join(iguais[:5])
    return linha


def converter(c, g):
    import concurrent.futures as cf
    midias = c["midias"]
    out = os.path.join(midias, SAIDA)
    refazer = c["refazer"] == "s"
    nuc = max(1, (os.cpu_count() or 2) - 1)
    erros, linhas = [], []
    arq_estado = os.path.join(midias, ESTADO)
    try:
        with open(arq_estado, encoding="utf-8") as fp:
            estado = json.load(fp)
    except (OSError, ValueError):
        estado = {}
    orfaos = []

    def chave(saida):
        return os.path.relpath(saida, out).replace(os.sep, "/")

    def grava_estado():
        try:
            with open(arq_estado, "w", encoding="utf-8") as fp:
                json.dump(estado, fp, ensure_ascii=False, indent=0, sort_keys=True)
        except OSError:
            pass

    def sobras(pastas, ext, trabalhos):
        """saidas cuja origem nao existe mais (a pessoa apagou ou renomeou a imagem/o video)."""
        tem = {os.path.splitext(os.path.basename(t[0]))[0].lower() for t in trabalhos}
        if not tem or JOGOS:
            return                              # sem nenhuma origem, ou so alguns jogos (--jogo): nao mexe
        for d in pastas:
            for f in os.listdir(d) if os.path.isdir(d) else []:
                if f.lower().endswith(ext) and os.path.splitext(f)[0].lower() not in tem:
                    orfaos.append(os.path.join(d, f))

    def lote(rotulo, trabalhos, func, forcar, opcoes="", conferir=None):
        # So o que e NOVO (sem saida) ou ALTERADO (a origem mudou de tamanho/data, ou as opcoes mudaram).
        sit = {t[0]: ("alterado" if forcar else situacao(estado, out, t[0], t[1], opcoes)) for t in trabalhos}
        # conferir(t): olha o PROPRIO arquivo pronto (nao so o registro). Pega capa que ficou no formato
        # errado mesmo com o registro dizendo "em dia" (ex.: capas antigas copiadas de outra pasta).
        if conferir and not forcar:
            for t in trabalhos:
                if not sit[t[0]] and not conferir(t):
                    sit[t[0]] = "alterado"
        if forcar:
            for t in trabalhos:
                if any(not os.path.isfile(o) for o in t[1]):
                    sit[t[0]] = "novo"
        fazer = [t for t in trabalhos if sit[t[0]]]
        novos = sum(1 for t in fazer if sit[t[0]] == "novo")
        for t in trabalhos:                     # em dia e ainda sem registro: passa a ter
            if not sit[t[0]] and chave(t[1][0]) not in estado:
                estado[chave(t[1][0])] = assinatura(t[0], opcoes)
        tot, feitos, t0 = len(fazer), 0, time.time()
        if tot:
            with cf.ThreadPoolExecutor(max_workers=nuc) as pool:
                futs = {pool.submit(func, t): t for t in fazer}
                for fu in cf.as_completed(futs):
                    feitos += 1
                    try:
                        fu.result()
                        estado[chave(futs[fu][1][0])] = assinatura(futs[fu][0], opcoes)
                    except Exception as e:
                        estado.pop(chave(futs[fu][1][0]), None)
                        msg = (str(e).strip().splitlines() or [type(e).__name__])[-1][:140]
                        erros.append("%s: %s  (%s)" % (rotulo, os.path.basename(futs[fu][0]), msg))
                        for o in futs[fu][1]:
                            try:
                                os.remove(o)
                            except OSError:
                                pass
                    dec = time.time() - t0
                    falta = dec / feitos * (tot - feitos)
                    sys.stdout.write("\r  %s: %d de %d (%d%%) - falta %s      " % (rotulo, feitos, tot, feitos * 100 // tot, tempo_txt(falta)))
                    sys.stdout.flush()
            sys.stdout.write("\n")
            grava_estado()
        linhas.append("%s: %d novos, %d alterados, %d ja estavam em dia" % (rotulo, novos, tot - novos, len(trabalhos) - tot))

    def imagens(rotulo, tipo, caixas, fill, opcoes=""):
        dirs = [os.path.join(out, tipo, nome) for nome, _ in caixas]
        for d in dirs:
            os.makedirs(d, exist_ok=True)
        tr = [(p, [os.path.join(d, os.path.splitext(os.path.basename(p))[0] + ".cel") for d in dirs])
              for p in fontes(midias, tipo, g.IMG_EXT)]

        def um(t):
            for saida, (_, caixa) in zip(t[1], caixas):
                data = g.cel_image(t[0], caixa, fill=fill)[0]
                with open(saida, "wb") as fp:
                    fp.write(data)
        sobras(dirs, ".cel", tr)
        conferir = None
        if fill:
            # Capas: o tamanho gravado no .cel grande tem que bater com a proporcao da imagem de origem
            # (100x140 so quando a capa e quase da proporcao da caixa). Se nao bate, refaz.
            esticar = os.environ.get("CAPAS_ESTICADAS") == "1"
            caixa = caixas[-1][1]

            def conferir(t):
                try:
                    with open(t[1][-1], "rb") as fp:
                        h = fp.read(80)
                    if len(h) < 80 or h[:4] != b"CCB ":
                        return False
                    tem = struct.unpack(">II", h[72:80])
                    if esticar or tem != tuple(caixa):
                        return tem == tuple(caixa) if esticar else True
                    # gravada na caixa inteira: so vale se a capa (sem a borda preta) e quase dessa proporcao
                    return g.cel_image_size(t[0], caixa) == tem
                except Exception:
                    return True
        lote(rotulo, tr, um, refazer, opcoes, conferir)

    # Versoes antigas deixavam um arquivo ".params" em cada pasta: nao e mais usado, sai.
    for sub in ("covers", "screenshots", "videos"):
        try:
            os.remove(os.path.join(out, sub, ".params"))
        except OSError:
            pass

    t_ini = time.time()
    print("\nConvertendo para: %s\n" % out)
    if c["capas"] == "s":
        g.cel_set_options(c["preparo"])
        imagens("capas", "covers", (("small", g.CEL_COVER_SMALL), ("large", g.CEL_COVER_BOX)), True,
                ("formato=esticado" if os.environ.get("CAPAS_ESTICADAS") == "1" else "formato=real") + " imagem=limpa")
    # O pacote das capas do Homebrew: sempre com TODAS as capas de covers/homebrew/ (mesmo com --jogo).
    linha = monta_pak_homebrew(midias, out, g.IMG_EXT)
    if linha:
        linhas.append(linha)
    if c["telas"] == "s":
        imagens("telas", "screenshots", (("medium", g.CEL_SHOT_MEDIUM), ("large", g.CEL_SHOT_LARGE)), False, "imagem=limpa")
    if c["videos"] == "s":
        if g.vconv is None or not g.vconv.ffmpeg_ok():
            linhas.append("videos: PULADOS - falta o FFmpeg (winget install -e --id Gyan.FFmpeg)")
        elif not g.vconv.cinepak_ok():
            linhas.append("videos: PULADOS - este FFmpeg nao tem o codificador Cinepak")
        else:
            w, h = {k: (a, b) for k, a, b in TAMANHOS}[c["tamanho"]]
            fps, seg, ini, q = int(float(c["fps"])), float(c["seg"]), float(c["inicio"]), int(float(c["q"]))
            vd = os.path.join(out, "videos")
            os.makedirs(vd, exist_ok=True)
            tr = [(p, [os.path.join(vd, os.path.splitext(os.path.basename(p))[0] + ".cvd")])
                  for p in fontes(midias, "videos", g.VIDEO_EXT)]

            def um_video(t):
                frames = g.vconv.encode_cinepak(t[0], w, h, fps, seg, ini, q)
                if not frames:
                    raise RuntimeError("o video nao gerou nenhum quadro")
                with open(t[1][0], "wb") as fp:
                    fp.write(g.vconv.build_cvd(frames, w, h, fps))
            print("  (%d videos ao mesmo tempo)" % nuc)
            sobras([vd], ".cvd", tr)
            lote("videos %dx%d %dfps %gs" % (w, h, fps, seg), tr, um_video, refazer,
                 "%dx%d fps=%d seg=%g inicio=%g q=%d" % (w, h, fps, seg, ini, q))

    # Saidas sem origem: so avisa; com --limpar, apaga.
    if orfaos:
        if c.get("limpar") == "s":
            for o in orfaos:
                try:
                    os.remove(o); estado.pop(chave(o), None)
                except OSError:
                    pass
            linhas.append("sobras: %d arquivos apagados (a origem nao existe mais)" % len(orfaos))
        else:
            linhas.append("sobras: %d arquivos na media/ sem origem (rode com --limpar para apagar)" % len(orfaos))
    grava_estado()
    print("\n=== Pronto ===")
    for l in linhas:
        print("  " + l)
    if orfaos and c.get("limpar") != "s":
        for o in orfaos[:15]:
            print("      " + chave(o))
        if len(orfaos) > 15:
            print("      ... e mais %d" % (len(orfaos) - 15))
    total = 0
    print("\n  O que ficou em %s:" % out)
    for sub in ("covers/small", "covers/large", "screenshots/medium", "screenshots/large", "videos"):
        n, t = pasta_tam(os.path.join(out, *sub.split("/")))
        total += t
        print("    %-20s %5d arquivos  %10s" % (sub, n, tam_txt(t)))
    pak = os.path.join(out, "covers", PAK_HB)
    if os.path.isfile(pak):
        total += os.path.getsize(pak)
        print("    %-20s %5s           %10s" % ("covers/" + PAK_HB, "", tam_txt(os.path.getsize(pak))))
    print("    %-20s %5s           %10s" % ("TOTAL", "", tam_txt(total)))
    print("  Tempo: %s" % tempo_txt(time.time() - t_ini))
    if erros:
        log = os.path.join(out, "falhas.txt")
        with open(log, "w", encoding="utf-8") as fp:
            fp.write("\n".join(erros) + "\n")
        print("\n  FALHAS (%d) - lista completa em %s:" % (len(erros), log))
        for e in erros[:15]:
            print("    " + e)
    elif os.path.isfile(os.path.join(out, "falhas.txt")):
        os.remove(os.path.join(out, "falhas.txt"))
    print("\n  Agora e so rodar o sobe_3doode.py para mandar para o GitHub.")


def main():
    ap = argparse.ArgumentParser(description="Converte covers, screenshots e videos para a pasta media/ (formato do cartao).")
    ap.add_argument("--midias", help="pasta das midias (onde estao covers, screenshots e videos)")
    ap.add_argument("--tamanho", choices=[k for k, _, _ in TAMANHOS], help="tamanho dos videos")
    ap.add_argument("--fps", help="quadros por segundo dos videos")
    ap.add_argument("--seg", help="segundos de cada video")
    ap.add_argument("--inicio", help="segundo do video de origem em que a previa comeca")
    ap.add_argument("--q", help="qualidade do video, 1 (melhor) a 31. Padrao 4, o mesmo do generate_usb")
    ap.add_argument("--preparo", help="preparo da capa (texto, nitida, suave, sempontos, corfiel)")
    ap.add_argument("--sem-capas", action="store_true")
    ap.add_argument("--sem-telas", action="store_true")
    ap.add_argument("--sem-videos", action="store_true")
    ap.add_argument("--refazer", action="store_true", help="refaz tudo, mesmo o que ja esta pronto")
    ap.add_argument("--limpar", action="store_true", help="apaga da media/ o que nao tem mais imagem/video de origem")
    ap.add_argument("--sim", action="store_true", help="nao pergunta nada: usa as ultimas respostas / os padroes")
    ap.add_argument("--jogo", action="append", metavar="NOME",
                    help="so esse jogo (o nome do arquivo sem extensao): capa, tela e video; pode repetir")
    a = ap.parse_args()

    c = dict(PADRAO)
    ini = configparser.ConfigParser()
    if os.path.isfile(INI):
        try:
            ini.read(INI, encoding="utf-8")
            c.update({k: v for k, v in ini["converter"].items() if k in PADRAO})
        except Exception:
            pass
    c["refazer"] = "n"                      # refazer tudo nunca fica guardado
    c["q"], c["inicio"] = PADRAO["q"], PADRAO["inicio"]   # iguais ao generate_usb (qualidade 4, do inicio); so mudam por --q / --inicio
    for k in ("midias", "tamanho", "fps", "seg", "inicio", "q", "preparo"):
        if getattr(a, k):
            c[k] = getattr(a, k)
    g, onde = carregar_gerador(c["midias"])
    print("(usando %s)" % onde)
    if a.jogo:
        # So esses jogos: sem perguntas, com as opcoes da ultima vez, e sempre convertidos de novo
        # (o pedido e justamente refazer esse). Capas, telas e videos: o que existir com esse nome.
        JOGOS[:] = [j.strip() for j in a.jogo if j.strip()]
        a.sim = True
        a.refazer = True
        for tipo, ch, exts in (("covers", "capas", g.IMG_EXT), ("screenshots", "telas", g.IMG_EXT),
                               ("videos", "videos", g.VIDEO_EXT)):
            achou = fontes(c["midias"], tipo, exts)
            c[ch] = "s" if achou else "n"
            print("  %-12s %s" % (tipo + ":", ", ".join(os.path.basename(p) for p in achou) or "(nao achei)"))
        if c["capas"] == "n" and c["telas"] == "n" and c["videos"] == "n":
            raise SystemExit("Nao achei capa, tela nem video com o nome: " + ", ".join(JOGOS))
    if not a.sim:
        c = assistente(c, g)
    if not os.path.isdir(c["midias"]):
        raise SystemExit("Pasta nao existe: " + c["midias"])
    if a.sem_capas: c["capas"] = "n"
    if a.sem_telas: c["telas"] = "n"
    if a.sem_videos: c["videos"] = "n"
    if a.refazer: c["refazer"] = "s"
    c["limpar"] = "s" if a.limpar else "n"
    if c["preparo"] not in g.CEL_PRESETS:
        c["preparo"] = "limpa" if "limpa" in g.CEL_PRESETS else "texto"
    # (Com --jogo as escolhas de capas/telas/videos sao so deste jogo: nao ficam guardadas.)
    if not JOGOS:
        ini["converter"] = {k: v for k, v in c.items() if k not in ("refazer", "q", "inicio", "limpar")}
        try:
            with open(INI, "w", encoding="utf-8") as fp:
                ini.write(fp)
        except OSError:
            pass
    if c.get("capas") == "s" and os.environ.get("CAPAS_ESTICADAS") == "1":
        print("\n" + "!" * 72)
        print("  ATENCAO: a variavel CAPAS_ESTICADAS=1 esta ligada neste Windows.")
        print("  As capas sairiam no formato ANTIGO (esticadas na caixa inteira), e o menu")
        print("  mostraria todas iguais em qualquer Formato das capas.")
        print("  Para tirar:  reg delete HKCU\\Environment /v CAPAS_ESTICADAS /f   (e abra outro Prompt)")
        print("!" * 72)
        if input("  Converter ESTICADAS assim mesmo? (s/N) ").strip().lower() != "s":
            sys.exit(2)
    converter(c, g)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrompido. O que ja foi convertido fica; rode de novo para continuar.")
