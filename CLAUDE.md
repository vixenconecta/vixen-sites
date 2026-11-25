# Vixen Sites · instruções para o Claude

Repositório da Vixen Conecta (agência da Laís, Florianópolis): sites dos clientes, com as
prévias hospedadas no GitHub Pages.

- Para criar, ajustar ou entregar o site de um cliente, use a skill `landing-cliente`
  (`.claude/skills/landing-cliente/SKILL.md`). Exemplo de referência: `clientes/thais-dresch/`.
- A `landing-cliente` é a skill de Produção da Vixen e **substitui a `agente-producao-vixen`**.
  Se as duas aparecerem, siga a `landing-cliente`.
- `clientes/<slug>/` é a fonte e a prévia, sempre com `noindex`. O site no domínio do cliente é
  uma cópia gerada pela `scripts/versao_final.py`, num repositório só dele (`site-<slug>`).
- Páginas são só front: um `index.html` por cliente + `img/`. Sem back-end, sem build, sem bibliotecas JS.
  A página nunca chama o servidor da Vixen (`/api/contato`, `/mcp/`, `superadmin`).
- `clientes/*/_privado/` guarda prints, briefing, roteiro e o espelho do que foi enviado ao CRM.
  **Nunca** entra em commit (está no `.gitignore`; não use `git add -f`).
- Não faça commit, push nem publique nada sem a Laís pedir.
- Responda em português do Brasil, curto e sem jargão técnico: a Laís não é programadora.
  Ela usa Windows: prefira `python` a `python3` e "dois cliques no arquivo" a `open`.
- CRM = **Super Admin** da Vixen, pelo conector **Vixen Super Admin** (ferramentas `ver_lead`,
  `atualizar_lead`, `adicionar_pendencias`…). Aqui o Claude age como agente de Produção:
  sempre `agente: "producao"`. O passo 8 da skill diz o que enviar.
- O endereço do conector contém a senha `MCP_TOKEN`. Nunca grave esse endereço nem nenhum token
  em arquivo deste repositório (é público) e nunca configure o conector com `--scope project`.
- No começo de uma conversa com o conector ligado, se algum `clientes/*/_privado/crm.json` tiver
  chamadas com `envio` vazio, diga em uma linha e ofereça enviar (passo 8 da skill).

## Preparar o computador (quando a Laís pedir "prepara meu computador" ou algo não funcionar)
Confira nesta ordem e diga, em linguagem simples, o que está ok e o que falta. Instale só com o
ok dela. Depois de instalar, ela precisa fechar e abrir o Claude Code de novo.
1. **Python:** `python --version` (ou `py --version`). Se faltar: `winget install Python.Python.3.12`,
   ou o instalador do python.org com "Add python.exe to PATH" marcado.
2. **Recorte das fotos:** `python -c "import PIL"`. Se faltar: `python -m pip install pillow`.
3. **Git:** `git --version`. Se faltar: `winget install Git.Git`.
4. **Node** (opcional, só confere o JavaScript): `node --version`. Se faltar: `winget install OpenJS.NodeJS.LTS`.
5. **Super Admin:** chame `resumo_painel`. Se a ferramenta não existir, explique a seção
   "Ligar o Super Admin" do README. Ela cola o comando com a senha no terminal; nunca peça a senha.
6. **GitHub:** `git remote -v`. Se a pasta não estiver ligada a um repositório, peça o endereço
   do repositório e só então rode `git init -b main` e `git remote add origin <endereço>`.
   O primeiro envio (push) só com ela pedindo.
7. **GitHub CLI** (opcional, para publicar no domínio do cliente): `gh --version`. Se faltar:
   `winget install GitHub.cli` e depois `gh auth login`.
No fim, rode o `checar.py` na página da Thaís para provar que está tudo funcionando.
