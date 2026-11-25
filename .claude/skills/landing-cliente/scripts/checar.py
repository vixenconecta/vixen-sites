#!/usr/bin/env python3
"""Checagem automática de um site da Vixen Conecta.

Uso:
    python .claude/skills/landing-cliente/scripts/checar.py clientes/<slug>/index.html
    python .claude/skills/landing-cliente/scripts/checar.py --final ../site-<slug>/index.html
    (no Mac: python3)

Sem --final: confere a prévia (com noindex e itens "confirmar").
Com --final: confere a cópia que vai para o domínio do cliente. Aí noindex, item "confirmar"
e bloco "foto aqui" viram erro.
Sai com código 1 se encontrar erro. Avisos não bloqueiam.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from html.parser import HTMLParser

VAZIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
          "param", "source", "track", "wbr"}
EXTERNOS_OK = ("https://fonts.googleapis.com", "https://fonts.gstatic.com")
CARREGA_RECURSO = {"link", "script", "img", "iframe", "source", "video", "audio"}


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.erros = [], []
        self.scripts, self._em_script, self._buf = [], False, []
        self.imgs, self.zaps, self.externos, self.confirmar = [], [], [], []
        self.meta, self.lang, self.titulo, self._em_titulo = {}, None, "", False
        self.og, self.canonical, self.foto_aqui = {}, None, []
        self.forms = 0

    def _atributos(self, tag, a):
        linha = self.getpos()[0]
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta" and a.get("name"):
            self.meta[a["name"].lower()] = a.get("content", "")
        if tag == "meta" and (a.get("property") or "").startswith("og:"):
            self.og[a["property"]] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href", "")
        if tag == "img":
            self.imgs.append((linha, a))
        if tag == "form":
            self.forms += 1
        for chave in ("href", "src"):
            valor = a.get(chave)
            if not valor:
                continue
            if "wa.me/" in valor or "api.whatsapp.com" in valor:
                self.zaps.append((linha, valor))
            if tag in CARREGA_RECURSO and re.match(r"^(https?:)?//", valor) and not valor.startswith(EXTERNOS_OK):
                # preconnect e canonical não carregam nada
                if not (tag == "link" and a.get("rel") in ("preconnect", "canonical")):
                    self.externos.append((linha, tag, valor))
        classes = (a.get("class") or "").split()
        if "confirmar" in classes:
            self.confirmar.append((linha, a.get("data-nota") or "(sem data-nota)"))
        if "foto-aqui" in classes:
            self.foto_aqui.append((linha, a.get("aria-label") or "(sem aria-label)"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self._atributos(tag, a)
        if tag in VAZIOS:
            return
        self.pilha.append((tag, self.getpos()[0]))
        if tag == "script" and not a.get("src"):
            self._em_script, self._buf = True, []
        if tag == "title":
            self._em_titulo = True

    def handle_startendtag(self, tag, attrs):
        self._atributos(tag, dict(attrs))

    def handle_endtag(self, tag):
        if tag in VAZIOS:
            return
        if tag == "script" and self._em_script:
            self.scripts.append((self.getpos()[0], "".join(self._buf)))
            self._em_script = False
        if tag == "title":
            self._em_titulo = False
        if self.pilha and self.pilha[-1][0] == tag:
            self.pilha.pop()
            return
        if tag in [t for t, _ in self.pilha]:
            while self.pilha[-1][0] != tag:
                t, l = self.pilha.pop()
                self.erros.append(f"linha {l}: <{t}> não foi fechado antes de </{tag}>")
            self.pilha.pop()
        else:
            self.erros.append(f"linha {self.getpos()[0]}: </{tag}> sem abertura")

    def handle_data(self, data):
        if self._em_script:
            self._buf.append(data)
        if self._em_titulo:
            self.titulo += data


def main():
    args = [a for a in sys.argv[1:] if a != "--final"]
    final = len(args) != len(sys.argv) - 1
    if len(args) != 1:
        print(__doc__)
        sys.exit(2)
    caminho = args[0]
    pasta = os.path.dirname(os.path.abspath(caminho))
    with open(caminho, encoding="utf-8") as f:
        bruto = f.read()

    erros, avisos, ok = [], [], []
    p = Leitor()
    p.feed(bruto)
    p.close()

    erros += p.erros
    for t, l in p.pilha:
        erros.append(f"linha {l}: <{t}> nunca foi fechado")
    if not p.erros and not p.pilha:
        ok.append("HTML bem fechado")

    # cabeçalho
    if p.lang == "pt-BR":
        ok.append('lang="pt-BR"')
    else:
        erros.append(f'<html lang> deveria ser "pt-BR" (está "{p.lang}")')
    if "viewport" in p.meta:
        ok.append("viewport para celular")
    else:
        erros.append("falta <meta name=viewport>")
    noindex = "noindex" in p.meta.get("robots", "")
    if final:
        if noindex:
            erros.append("noindex na versão final: o Google não vai mostrar o site do cliente")
        else:
            ok.append("sem noindex (versão final)")
        if p.canonical and p.canonical.startswith("https://"):
            ok.append(f"canonical: {p.canonical}")
        else:
            avisos.append("sem <link rel=canonical> com https:// (a versao_final.py coloca)")
        img_og = p.og.get("og:image", "")
        if not img_og:
            avisos.append("sem og:image: o link compartilhado no WhatsApp aparece sem foto")
        elif not img_og.startswith("https://"):
            avisos.append(f"og:image sem endereço completo ({img_og}): o WhatsApp não mostra a foto")
        if not p.meta.get("description"):
            avisos.append("sem <meta name=description>: é o texto que aparece no Google")
    elif noindex:
        ok.append("noindex (o Google não indexa a prévia)")
    else:
        avisos.append("sem noindex: a prévia em clientes/<slug>/ fica sempre com noindex")
    if p.titulo.strip():
        ok.append(f"título: {p.titulo.strip()}")
    else:
        erros.append("<title> vazio")
    marcador = re.compile(r"\{\{[^{}]+\}\}")
    linhas = [str(i + 1) for i, t in enumerate(bruto.splitlines()) if marcador.search(t)]
    if linhas:
        erros.append("marcador {{…}} esquecido nas linhas " + ", ".join(linhas[:12]))
    if "prefers-reduced-motion" not in bruto:
        avisos.append("não encontrei @media (prefers-reduced-motion)")

    # sem back-end
    if p.forms:
        avisos.append(f"{p.forms} <form> na página: confirme que não envia dados para lugar nenhum")
    for linha, js in p.scripts:
        if re.search(r"\bfetch\s*\(|XMLHttpRequest|sendBeacon", js):
            erros.append(f"script da linha {linha} envia dados (fetch/XHR/sendBeacon): a landing é só front")
    if p.externos:
        for linha, tag, url in p.externos:
            erros.append(f"linha {linha}: recurso externo <{tag}> {url} (só Google Fonts é permitido)")
    else:
        ok.append("nenhum recurso externo além do Google Fonts")
    servidor = re.compile(r"/mcp/|/api/contato|superadmin|workers\.dev|MCP_TOKEN|ADMIN_TOKEN|X-Admin-Token", re.I)
    linhas = [str(i + 1) for i, t in enumerate(bruto.splitlines()) if servidor.search(t)]
    if linhas:
        erros.append("endereço ou senha do servidor da Vixen nas linhas " + ", ".join(linhas[:12])
                     + ": a página do cliente não fala com o Super Admin")
    else:
        ok.append("nada do servidor da Vixen (Super Admin) na página")

    # imagens
    peso = os.path.getsize(caminho)
    for linha, a in p.imgs:
        src = a.get("src", "")
        if "alt" not in a:
            erros.append(f'linha {linha}: <img src="{src}"> sem alt (use alt="" se for decorativa)')
        if src and not re.match(r"^(data:|https?:|//)", src):
            arquivo = os.path.join(pasta, urllib.parse.unquote(src))
            if os.path.exists(arquivo):
                peso += os.path.getsize(arquivo)
            else:
                erros.append(f"linha {linha}: imagem não encontrada: {src}")
    ok.append(f"{len(p.imgs)} imagens conferidas")
    if peso > 3 * 1024 * 1024:
        avisos.append(f"página + imagens pesam {peso / 1048576:.1f} MB: comprima as fotos (webp, até ~250 KB cada)")

    # WhatsApp
    mensagens = set()
    for linha, url in p.zaps:
        u = urllib.parse.urlparse(url)
        numero = re.sub(r"\D", "", u.path) or urllib.parse.parse_qs(u.query).get("phone", [""])[0]
        if not re.fullmatch(r"55\d{10,11}", numero):
            avisos.append(f"linha {linha}: número do WhatsApp estranho ({numero}); esperado 55 + DDD + número")
        texto = urllib.parse.parse_qs(u.query).get("text", [""])[0]
        mensagens.add((numero, texto))
    if p.zaps:
        ok.append(f"{len(p.zaps)} links de WhatsApp")
        for numero, texto in sorted(mensagens):
            print(f"  WhatsApp {numero}: “{texto or '(sem mensagem)'}”")
    else:
        erros.append("nenhum link de WhatsApp: a ação principal da landing é o WhatsApp")

    # JavaScript
    node = shutil.which("node")
    if not p.scripts:
        ok.append("sem JavaScript")
    elif not node:
        avisos.append("node não encontrado: não deu para checar a sintaxe do JavaScript")
    else:
        for linha, js in p.scripts:
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
                tmp.write(js)
            r = subprocess.run([node, "--check", tmp.name], capture_output=True, text=True)
            os.unlink(tmp.name)
            if r.returncode:
                erros.append(f"JavaScript com erro (script que termina na linha {linha}):\n{r.stderr.strip()}")
        if not any(e.startswith("JavaScript") for e in erros):
            ok.append(f"JavaScript sem erro de sintaxe ({len(p.scripts)} bloco(s))")

    # o que ainda é de prévia
    if p.foto_aqui:
        texto = f"{len(p.foto_aqui)} bloco(s) \"foto aqui\" (linhas " + ", ".join(str(l) for l, _ in p.foto_aqui[:12]) + ")"
        (erros if final else avisos).append(texto + (": troque pelas fotos do cliente" if final else ": peça as fotos"))
    if final and p.confirmar:
        erros.append(f"{len(p.confirmar)} item(ns) \"confirmar\" na versão final: resolva com o cliente antes")

    # relatório
    print()
    for item in ok:
        print("  ✓", item)
    for item in avisos:
        print("  !", item)
    for item in erros:
        print("  ✗", item)
    print(f"\nItens a confirmar com o cliente ({len(p.confirmar)}) · abra a página com ?revisao para vê-los:")
    for linha, nota in p.confirmar:
        print(f"  - linha {linha}: {nota}")
    print()
    print("Resultado:", "COM ERROS" if erros else "OK", f"· {len(erros)} erro(s), {len(avisos)} aviso(s)")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
