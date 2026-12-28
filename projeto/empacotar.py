"""Gera docs/leitor-de-pedidos.zip com os arquivos desta pasta."""
import pathlib, zipfile
AQUI = pathlib.Path(__file__).parent
with zipfile.ZipFile(AQUI.parent / "docs" / "leitor-de-pedidos.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for nome in ("LEIA.md", "testar.py", "instrucao.txt", "pedidos.csv", ".gitignore"):
        z.write(AQUI / nome, f"projeto/{nome}")
