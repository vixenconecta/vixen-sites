# Publicar no domínio do cliente

O repositório `vixen-sites` serve as **prévias**, em
`https://<usuário>.github.io/<repositório>/clientes/<slug>/`, sempre com `noindex`.
O GitHub Pages aceita **um domínio por repositório**. Por isso, o site final de cada cliente vai
para um repositório só dele, chamado `site-<slug>`.

Faça isso só quando a Laís pedir, e depois da conferência da "Entrega final" na SKILL.md.

## 1. Repositório do cliente
A `versao_final.py` cria a pasta (por exemplo `../site-thais-dresch`) com `index.html`, `img/`
e `CNAME`.

**Primeira vez**, com o GitHub CLI (`gh`) instalado e logado (`gh auth status`):
```bash
cd ../site-<slug>
git init -b main
git add index.html img CNAME
git commit -m "Site <cliente>"
gh repo create site-<slug> --public --source . --push
```
Sem o `gh`:
1. Crie no site do GitHub um repositório vazio, sem README.
2. Siga o bloco "push an existing repository" que ele mostra.

**Atualizações (manutenção):**
1. Ajuste em `vixen-sites/clientes/<slug>/`, nunca direto na cópia.
2. Rode a `versao_final.py` de novo. Ela troca os arquivos e não mexe no `.git` da pasta.
3. Faça `git add`, `git commit` e `git push` dentro de `../site-<slug>`.

## 2. Ligar o GitHub Pages
1. No repositório do cliente, abra **Settings → Pages**.
2. Em **Deploy from a branch**, escolha `main` / `(root)`.
3. Em **Custom domain**, confira o domínio (o `CNAME` já preenche).
4. Quando o certificado sair, marque **Enforce HTTPS**. Pode levar de minutos a algumas horas.

Recomendado, uma vez por domínio: **verificar o domínio** nas configurações da conta do GitHub
(**Settings → Pages → Add a domain**). Assim ninguém mais consegue usar esse domínio no GitHub Pages.

## 3. Apontar o domínio (DNS)
Faça isso onde o domínio foi registrado. No Brasil, normalmente é o registro.br (em "DNS" →
"Editar zona"). O domínio fica no nome do cliente; a Laís ou o cliente faz com o acesso dele.

| Nome | Tipo | Valor |
|---|---|---|
| (vazio, o domínio sem www) | A | `185.199.108.153` |
| (vazio) | A | `185.199.109.153` |
| (vazio) | A | `185.199.110.153` |
| (vazio) | A | `185.199.111.153` |
| `www` | CNAME | `<usuário>.github.io` |

- Se o DNS do cliente estiver na Cloudflare, deixe esses registros como **DNS only** (nuvem
  cinza). Com o proxy ligado, o GitHub não consegue emitir o certificado.
- A propagação pode levar algumas horas.

## 4. Depois
- Abra `https://<dominio>/` no celular e no computador. Confira o botão do WhatsApp e se o
  cadeado (HTTPS) aparece.
- Siga o passo 4 da "Entrega final": atualizar o lead e pedir a passagem para Entregue.
- A prévia em `vixen-sites/clientes/<slug>/` pode continuar no ar. Ela tem `noindex`, então não
  concorre com o site do cliente no Google.
