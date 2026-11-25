#!/usr/bin/env python3
"""Gera a cópia final do site de um cliente, para o domínio dele.

Uso:
    python .claude/skills/landing-cliente/scripts/versao_final.py clientes/<slug> <dominio> <pasta-destino>
    (no Mac: python3)

Exemplo:
    python .claude/skills/landing-cliente/scripts/versao_final.py clientes/thais-dresch thaisdresch.com.br ../site-thais-dresch

A pasta clientes/<slug>/ não muda: continua com noindex, como fonte e prévia.
No destino ficam index.html, img/ e CNAME, prontos para o repositório do cliente.
O .git do destino (se existir) não é tocado.
Recusa se a página ainda tiver item "confirmar" ou bloco "foto aqui".
"""
import os
import re
import shutil
import subprocess
import sys

CLASSE = r"""class\s*=\s*["'][^"']*\b{}\b"""


def sair(msg):
    print("✗", msg)
    sys.exit(1)


def trocar_ou_inserir(html, padrao, nova, ancora):
    """Troca a primeira tag que casa com `padrao`; se não houver, insere `nova` depois de `ancora`."""
    if re.search(padrao, html, re.I):
        return re.sub(padrao, lambda m: nova, html, count=1, flags=re.I)
    return re.sub(ancora, lambda m: m.group(0) + "\n" + nova, html, count=1, flags=re.I)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    origem, dominio, destino = sys.argv[1:]

    dominio = re.sub(r"^https?://", "", dominio.strip().lower()).strip("/")
    if not re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+", dominio):
        sair(f"domínio estranho: {dominio!r} (esperado algo como cliente.com.br)")
    base = f"https://{dominio}/"

    pagina = os.path.join(origem, "index.html")
    if not os.path.isfile(pagina):
        sair(f"não achei {pagina}")
    o, d = os.path.abspath(origem), os.path.abspath(destino)
    if d == o or d.startswith(o + os.sep) or o.startswith(d + os.sep):
        sair("o destino não pode ser a pasta do cliente nem estar dentro dela (nem o contrário)")
    if "_privado" in d.split(os.sep):
        sair("o destino não pode ficar dentro de _privado")

    with open(pagina, encoding="utf-8") as f:
        html = f.read()

    # nada de prévia na versão final (conta fora dos comentários, que também falam de "confirmar")
    sem_comentarios = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    pendente = []
    n = len(re.findall(CLASSE.format("confirmar"), sem_comentarios, re.I))
    if n:
        pendente.append(f"{n} item(ns) com class=\"confirmar\" (abra a prévia com ?revisao para ver)")
    n = len(re.findall(CLASSE.format("foto-aqui"), sem_comentarios, re.I))
    if n:
        pendente.append(f"{n} bloco(s) \"foto aqui\" sem a foto do cliente")
    if pendente:
        sair("a página ainda não está pronta para o domínio:\n  - " + "\n  - ".join(pendente))

    # comentário de protótipo (fala de prints e itens a confirmar) não vai para o site do cliente
    html = re.sub(r"<!--(.*?)-->\n?",
                  lambda m: "" if re.search(r"PROT[ÓO]TIPO|confirmar|revisao|prints", m.group(1), re.I) else m.group(0),
                  html, flags=re.S)

    robots = r"<meta\s+name=[\"']robots[\"'][^>]*>"
    html = trocar_ou_inserir(html, robots, '<meta name="robots" content="index, follow">',
                             r"<meta\s+name=[\"']viewport[\"'][^>]*>")
    # os dois entram logo depois do robots (o último inserido fica mais perto dele)
    html = trocar_ou_inserir(html, r"<meta\s+property=[\"']og:url[\"'][^>]*>",
                             f'<meta property="og:url" content="{base}">', robots)
    html = trocar_ou_inserir(html, r"<link\s+rel=[\"']canonical[\"'][^>]*>",
                             f'<link rel="canonical" href="{base}">', robots)

    # og:image precisa de endereço completo para aparecer no WhatsApp
    def absoluta(m):
        url = m.group(2)
        if re.match(r"^https?://", url):
            return m.group(0)
        return m.group(1) + base + re.sub(r"^\./|^/", "", url) + m.group(3)
    html = re.sub(r"""(<meta\s+property=["']og:image["']\s+content=["'])([^"']*)(["'])""", absoluta, html, flags=re.I)

    # escreve o destino
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(d, "CNAME"), "w", encoding="utf-8") as f:
        f.write(dominio + "\n")

    img_o, img_d = os.path.join(o, "img"), os.path.join(d, "img")
    if os.path.isdir(img_o):
        shutil.copytree(img_o, img_d, dirs_exist_ok=True)
        # tira do destino as fotos que não existem mais na fonte (só dentro de img/)
        for raiz, _, arquivos in os.walk(img_d):
            for nome in arquivos:
                alvo = os.path.join(raiz, nome)
                if not os.path.exists(os.path.join(img_o, os.path.relpath(alvo, img_d))):
                    os.remove(alvo)

    print(f"✓ cópia final em {d} (index.html, img/, CNAME → {dominio})")
    checar = os.path.join(os.path.dirname(os.path.abspath(__file__)), "checar.py")
    r = subprocess.run([sys.executable, checar, "--final", os.path.join(d, "index.html")])
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
