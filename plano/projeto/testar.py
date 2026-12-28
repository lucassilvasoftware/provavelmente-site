"""Lê pedidos de bolo, pede para a IA separar sabor, quilos e data, e conta quantos ela acertou.

python testar.py --sem-ia      testa uma regra simples, sem IA e sem conta em lugar nenhum
python testar.py --quantos 5   testa a IA com 5 mensagens (comece por aqui)
python testar.py               testa a IA com as 50

Para usar a IA, crie uma chave em https://aistudio.google.com/apikey e guarde em um
arquivo chamado chave.txt, nesta pasta. Nunca publique esse arquivo.
"""
import argparse, csv, json, os, re, time, unicodedata
import urllib.error, urllib.request
from datetime import date, timedelta
from pathlib import Path

PASTA = Path(__file__).parent
MODELO = os.environ.get("MODELO", "gemini-3.8-flash")  # os nomes mudam: https://ai.google.dev/gemini-api/docs/models
SERVIDOR = os.environ.get("SERVIDOR", "https://generativelanguage.googleapis.com")
HOJE = date(2027, 1, 11)  # uma segunda-feira. É fixo para o gabarito não mudar com o dia
CARDAPIO = ["chocolate", "cenoura", "morango", "coco", "limão", "milho", "laranja"]
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def pedir_para_ia(mensagem, chave):
    """É aqui que a IA trabalha. A instrução está em instrucao.txt: mude lá e teste de novo."""
    instrucao = (PASTA / "instrucao.txt").read_text(encoding="utf-8")
    texto = (instrucao.replace("{hoje}", f"{DIAS[HOJE.weekday()]}, {HOJE:%d/%m/%Y}")
             .replace("{cardapio}", ", ".join(CARDAPIO)).replace("{mensagem}", mensagem))
    pedido = urllib.request.Request(
        f"{SERVIDOR}/v1beta/models/{MODELO}:generateContent",
        data=json.dumps({"contents": [{"parts": [{"text": texto}]}]}).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    for tentativa in range(5):
        try:
            with urllib.request.urlopen(pedido, timeout=60) as r:
                resposta = json.load(r)
            break
        except urllib.error.HTTPError as erro:
            if erro.code not in (429, 500, 503) or tentativa == 4:
                raise SystemExit(f"A API respondeu {erro.code}: {erro.read().decode()[:400]}")
            espera = 15 * (tentativa + 1)
            print(f"  limite ou instabilidade ({erro.code}), esperando {espera} s")
            time.sleep(espera)
    try:
        escrito = "".join(p.get("text", "") for p in resposta["candidates"][0]["content"]["parts"])
        return json.loads(escrito[escrito.index("{"):escrito.rindex("}") + 1])
    except (KeyError, IndexError, ValueError):
        return {"sabor": "resposta fora do formato", "quilos": None, "data": None}


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def regra_simples(mensagem):
    """O que dá para fazer sem IA: procurar palavras. Serve para comparar."""
    m = sem_acento(mensagem)
    sabor = next((s for s in CARDAPIO if sem_acento(s) in m), None)
    q = re.search(r"(\d+)\s*(kg|quilo)", m)
    data = None
    if d := re.search(r"(\d{1,2})/(\d{1,2})", m):
        data = f"{int(d[1]):02d}/{int(d[2]):02d}"
    elif "amanha" in m:
        data = f"{HOJE + timedelta(days=1):%d/%m}"
    else:
        for i, dia in enumerate(DIAS):
            if sem_acento(dia) in m:
                data = f"{HOJE + timedelta(days=(i - HOJE.weekday() - 1) % 7 + 1):%d/%m}"
                break
    return {"sabor": sabor, "quilos": int(q[1]) if q else None, "data": data}


def igual(campo, certo, veio):
    veio = "" if veio is None else str(veio).strip()
    if campo == "quilos":
        try:
            return certo == veio or float(certo) == float(veio.replace(",", "."))
        except ValueError:
            return False
    return sem_acento(certo) == sem_acento(veio)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sem-ia", action="store_true")
    p.add_argument("--quantos", type=int, default=50)
    op = p.parse_args()
    chave = ""
    if not op.sem_ia:
        arquivo = PASTA / "chave.txt"
        if not arquivo.exists():
            raise SystemExit("Falta o arquivo chave.txt com a sua chave. Sem chave, rode: python testar.py --sem-ia")
        chave = arquivo.read_text(encoding="utf-8").strip()
    with open(PASTA / "pedidos.csv", encoding="utf-8", newline="") as f:
        pedidos = list(csv.DictReader(f))[:op.quantos]
    acertos, por_tipo, erros = 0, {}, []
    for x in pedidos:
        veio = regra_simples(x["mensagem"]) if op.sem_ia else pedir_para_ia(x["mensagem"], chave)
        errou = [c for c in ("sabor", "quilos", "data") if not igual(c, x[c], veio.get(c))]
        acertos += not errou
        t = por_tipo.setdefault(x["tipo"], [0, 0])
        t[0] += not errou
        t[1] += 1
        print("ok  " if not errou else "ERRO", x["numero"].rjust(2), x["mensagem"])
        for c in errou:
            erros.append([x["numero"], x["tipo"], x["mensagem"], c, x[c] or "(vazio)", veio.get(c) or "(vazio)"])
    print(f"\nAcertou {acertos} de {len(pedidos)} ({100 * acertos / len(pedidos):.0f}%)")
    for t, (a, n) in por_tipo.items():
        print(f"  {t}: {a} de {n}")
    # utf-8-sig faz o Excel abrir os acentos do jeito certo
    with open(PASTA / "erros.csv", "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([["numero", "tipo", "mensagem", "campo", "certo", "veio"], *erros])
    print("Os erros estão em erros.csv. Abra e procure o que eles têm em comum.")


if __name__ == "__main__":
    main()
