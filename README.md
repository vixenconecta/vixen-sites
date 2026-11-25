# Vixen Sites

Sites dos clientes da **Vixen Conecta** e a skill de Produção do Claude Code. A skill:
- monta a 1ª versão a partir dos prints do Instagram do cliente;
- faz as novas versões depois da venda;
- entrega o site no domínio do cliente;
- atualiza o lead no **Super Admin** (o CRM da Vixen), como o agente de Produção.

Ela substitui a skill `agente-producao-vixen`.

## Como usar

1. Abra esta pasta no Claude Code.
2. Mande os prints do Instagram do cliente no chat (perfil com a bio aberta, destaques e posts)
   e peça, por exemplo:
   > /landing-cliente monta a página da Fulana para a reunião de quinta
3. O Claude procura o lead no Super Admin e usa o que já está lá: diagnóstico, briefing e reunião.
4. Ele cria, em `clientes/<nome-do-cliente>/`:
   - `index.html` e `img/`: a página (é o que vai para o ar);
   - `_privado/`: os prints e três arquivos que **não** vão para o GitHub:
     - `briefing.md`: o diagnóstico;
     - `roteiro-reuniao.md`: o que falar e perguntar na reunião;
     - `crm.json`: cópia do que foi enviado ao Super Admin.
5. No Super Admin, ele:
   - cria o lead (se não existia) ou completa os campos vazios;
   - registra as pendências para você cobrar na call;
   - registra a 1ª versão;
   - pede a passagem de bastão, se o lead estiver em **Reunião agendada**;
   - deixa um recado no escritório da Produção.
6. Abra a página no navegador: dois cliques no `index.html` (no Mac, `open clientes/<nome>/index.html`).
   Para ver o que ainda falta confirmar com o cliente, coloque `?revisao` no fim do endereço
   na barra do navegador.

Exemplo pronto: `clientes/thais-dresch/`.

### Depois da reunião
- **Fechou:**
  1. No painel, marque a etapa, as pendências respondidas e o status da versão.
  2. Peça "aplica as respostas da Fulana" ou "o cliente pediu estes ajustes: …".
  3. O Claude lê o painel, faz a nova versão, registra no lead e conta as rodadas. São 2 rodadas
     de ajuste no escopo; ele avisa antes da 3ª.
- **Aprovou e pagou o saldo:** peça "coloca o site da Fulana no domínio dela".
  1. O Claude confere no painel o saldo pago, se não há pendência bloqueando e se a versão está
     aprovada e o domínio contratado.
  2. Ele gera a cópia final, sem `noindex` e sem nada de prévia.
  3. Ele explica como publicar e apontar o domínio
     (`.claude/skills/landing-cliente/referencias/publicar-dominio.md`).
  4. Ele pede a passagem para **Entregue**.

## Ligar o Super Admin no Claude Code (uma vez só)

A skill usa o mesmo conector **Vixen Super Admin** que os agentes usam nos Projetos do Claude.

1. Se o Claude Code está com a mesma conta do Claude onde o conector foi adicionado, ele
   normalmente já aparece. Para testar, peça no chat: "me dá o resumo do painel".
2. Se não aparecer, rode uma vez num terminal, trocando `SEU_MCP_TOKEN` pela senha `MCP_TOKEN`
   do Worker:
   ```bash
   claude mcp add --transport http --scope user vixen-super-admin "https://vixenconecta.com.br/mcp/SEU_MCP_TOKEN"
   ```
   O `--scope user` guarda o endereço no seu computador, fora desta pasta.

**O endereço do conector é uma senha.** Não cole esse endereço em nenhum arquivo deste
repositório: ele é público no GitHub. Se vazar, troque o `MCP_TOKEN` no Worker e atualize
o conector.

Sem o conector, a skill funciona igual. O que seria enviado fica no `crm.json`, e o Claude envia
na próxima vez que o conector estiver ligado.

## Publicar (GitHub Pages)

Configuração (uma vez só): no GitHub, **Settings → Pages → Deploy from a branch → `main` / `(root)`**.

Quando o cliente fechar (ou quando quiser mostrar por link), peça ao Claude para publicar,
ou faça você mesma:

```bash
git add clientes/<nome-do-cliente>/index.html clientes/<nome-do-cliente>/img
git commit -m "Página da <cliente>"
git push
```

A página fica em `https://<seu-usuário>.github.io/<nome-do-repositório>/clientes/<nome-do-cliente>/`.
Depois de publicar, o Claude coloca esse link no lead, no campo **Link da prévia**.
O site final não fica aqui. Ele vai para um repositório só do cliente, porque o GitHub Pages
aceita um domínio por repositório. Veja `referencias/publicar-dominio.md` dentro da skill.

**Privacidade:** no plano gratuito, o GitHub Pages só publica repositórios públicos.
Por isso os prints e o briefing ficam em `_privado/`, que está no `.gitignore`. As páginas
têm `noindex` para não aparecerem no Google antes da hora.

## Checagem automática

```bash
python .claude/skills/landing-cliente/scripts/checar.py clientes/<nome-do-cliente>/index.html
```

No Mac, use `python3`. Para a cópia que vai para o domínio do cliente, use `--final`: aí
`noindex`, item a confirmar e bloco "foto aqui" viram erro.
