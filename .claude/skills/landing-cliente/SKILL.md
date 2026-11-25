---
name: landing-cliente
description: Skill de Produção da Vixen Conecta (substitui a agente-producao-vixen). Cria o site do cliente (Landing Page, Site Institucional ou Catálogo Digital) a partir de prints do Instagram, com o briefing e o roteiro da reunião; depois da venda, faz as novas versões e a entrega no domínio do cliente. Atualiza o lead no Super Admin (o CRM da Vixen) pelo conector Vixen Super Admin, como agente de Produção. Use quando a Laís mandar prints de um cliente ou prospect, pedir "monta a landing do cliente X", "página para a reunião com…", "faz o site da fulana para eu mostrar", "prepara a 1ª versão do lead tal", "aplica os ajustes da fulana", "faz a v2", "o cliente aprovou, coloca no domínio dele", ou invocar /landing-cliente.
---

# Produção de sites · Vixen Conecta

A Vixen Conecta mostra o site pronto **antes** de o cliente pagar. O processo é:
Diagnóstico → **Apresentação** → Proposta → Produção → Revisão → No ar.

Esta skill faz o Diagnóstico e a versão que a Laís mostra na Apresentação. Se o cliente
fechar, essa mesma página vai para o ar na hora (os primeiros 50%). Por isso ela precisa
sair **publicável**, não um rascunho. Depois, ela leva o site até a entrega.

No **Super Admin** (o CRM da Vixen), esta skill é todo o trabalho do **agente de Produção**.
Ela substitui a skill `agente-producao-vixen`: se as duas aparecerem, siga esta.

| Momento | Etapa do lead | O que seguir |
|---|---|---|
| 1ª versão, para a reunião | Reunião agendada (ou lead novo) | passos 0 a 9 |
| Novas versões, depois da venda | Fechado · produção | "Depois da venda" |
| Site no domínio do cliente | Fechado · produção, versão aprovada | "Entrega final" |

Exemplo completo de referência: `clientes/thais-dresch/` (página, fotos e `_privado/`).

---

## Regras que não mudam

1. **Só front.** Um `index.html` com CSS e JS dentro dele, mais a pasta `img/`. Sem back-end,
   sem build, sem framework, sem biblioteca JS. O único recurso externo permitido é o Google Fonts.
2. **O botão principal é o WhatsApp do cliente** (`https://wa.me/<DDI+DDD+número>?text=<mensagem>`).
   A mensagem identifica a origem ("Vim pela sua página…"). Nenhum formulário que envie dados.
3. **Nada inventado.** Só entra como fato o que está nos prints, o que a Laís disse ou o que
   está no lead do Super Admin.
   Depoimento, número, preço, formação, prêmio, data, cidade, parceria: se não veio, não entra.
   Quando faltar informação, use uma destas saídas:
   - mandar a dúvida para o WhatsApp ("datas e valores são passados na conversa");
   - escrever de forma neutra e marcar `class="confirmar" data-nota="o que falta confirmar"`.
   Tudo marcado aparece com `?revisao` no fim do endereço e vira pendência no Super Admin.
4. **Profissão regulamentada** (psicologia, medicina, odontologia, nutrição, fisioterapia,
   advocacia, educação física…): sem depoimento, sem promessa de resultado, sem antes e depois.
   Se a formação não estiver clara nos prints, não afirme e coloque a pergunta no briefing.
5. **`noindex, nofollow`** em `clientes/<slug>/`, sempre (o Google não indexa a prévia).
   Só a cópia que vai para o domínio do cliente sai sem ele (`scripts/versao_final.py`).
6. **Celular primeiro.** Funciona em 360 px de largura, sem rolagem lateral, botões com 48 px ou mais.
7. **Acessível e leve.** Respeita `prefers-reduced-motion` (tudo montado e parado), conteúdo
   visível sem JavaScript, contraste de texto 4.5:1 ou mais, `alt` nas fotos que informam.
8. **Voz do cliente, não da Vixen.** Português do Brasil, "você", frases curtas, sem jargão
   ("alavancar", "solução completa", "transforme sua vida"). Gênero neutro quando o público é misto.
9. **Cada cliente é outro site.** Use o kit (vidro, botões, revelar), mas a composição, o motivo
   visual e as seções mudam. Não copie o layout da Thaís.
10. **Crédito discreto no rodapé:** "Página criada pela Vixen Conecta".
11. **Não publique, não faça commit e não mande nada para o cliente** sem a Laís pedir.
    O Super Admin é o painel da própria Laís: atualizar o lead faz parte do trabalho (passo 8),
    sempre com `agente: "producao"`.
12. **O endereço do conector contém uma senha** (`…/mcp/<MCP_TOKEN>`). Nunca escreva esse
    endereço, nem nenhum token, em arquivo deste repositório: ele fica público no GitHub.
13. **A página do cliente não fala com o servidor da Vixen.** Nada de `/api/contato`, `/mcp/`
    ou `superadmin` na página. Quem visita fala com o cliente pelo WhatsApp e não vira lead da Vixen.

---

## Entrada

Se a Laís não mandou, peça só o que falta, de uma vez:

- Prints do Instagram: perfil **com a bio aberta** (clicar em "mais"), destaques, de 6 a 12 posts.
  Se tiver: site atual, perfil no Google, depoimentos, logo.
- O objetivo da página (agendar, entrar na turma, pedir orçamento, visitar a loja…).
  Se dá para deduzir pela bio, deduza e registre no briefing como "a confirmar".

Se o lead já está no Super Admin, parte disso vem de lá (passo 0): não peça de novo.

Organize assim (o `slug` é o nome em minúsculas, sem acento, com hífen):

```
clientes/<slug>/
  index.html          ← a página (vai para o GitHub)
  img/                ← fotos usadas na página (vai para o GitHub)
  _privado/           ← NUNCA vai para o GitHub (.gitignore)
    prints/           ← os prints originais
    briefing.md
    roteiro-reuniao.md
    crm.json          ← espelho do que foi (ou vai ser) enviado ao Super Admin
```

---

## Passo a passo

### 0. Puxar o lead do Super Admin
Use as ferramentas do conector **Vixen Super Admin**. No Claude Code o nome delas tem um prefixo
e termina em `ver_lead`, `listar_leads`, `atualizar_lead` etc. Se nenhuma estiver disponível
nesta sessão, siga sem o painel: a página não depende dele. Avise a Laís em uma linha (o README
explica como ligar) e deixe tudo no `crm.json` para enviar depois (passo 8).

1. `ver_estado` com `agente: "producao"`: preferências que a Laís já deu para a Produção.
2. `listar_leads` com `busca` = nome da marca e, se não achar, o primeiro nome da pessoa.
   A busca olha empresa, nicho, responsável e cidade; não olha o @ do Instagram.
3. **Achou:** `ver_lead`. Use como fonte, junto com os prints: contatos, diagnóstico, briefing,
   reunião (data e notas), pendências e versões que já existem. Anote `id` e etapa no `crm.json`.
   - Se estiver marcado **não contatar**, pare e pergunte à Laís antes de seguir.
   - Se aparecer um nome parecido mas não igual, pergunte à Laís se é o mesmo lead.
4. **Não achou:** o lead é criado no passo 8, depois que a página existir.

### 1. Diagnóstico → `_privado/briefing.md`
Leia todos os prints e preencha `modelos/briefing.md`: quem é, o que vende, para quem, ação
atual da bio, provas (verificado, mídia, parcerias, números visíveis), tom de voz, paleta, fotos
aproveitáveis, o que está travando e a lista do que confirmar.
Se o lead já tem diagnóstico no painel (feito pelo agente de Diagnóstico), parta dele e complete
com o que os prints mostram.

Use as dores que a Vixen resolve como lente: sem site, site antigo, Instagram sem link ou com
link cru para o WhatsApp, catálogo só em PDF, produtos sem vitrine, visual sem unidade.

### 2. Fotos → `img/`
Recorte as fotos dos prints com o que existir no computador. Teste antes com `magick -version`
ou `python -c "import PIL"`:

```bash
# ImageMagick (largura x altura + esquerda + topo)
magick _privado/prints/02-posts.webp -crop 307x381+634+36 +repage -quality 86 img/<slug>-mesa.webp
# Python com Pillow (esquerda, topo, direita, base)
python -c "from PIL import Image; Image.open('_privado/prints/02-posts.webp').crop((634,36,941,417)).save('img/<slug>-mesa.webp', quality=86)"
```

- No Mac, o Python é `python3`; no Windows, costuma ser `python` ou `py`. O Mac também tem o `sips`.
- Se não houver nenhum, pergunte à Laís se pode instalar o Pillow (`python -m pip install pillow`).
  Se ela não quiser, siga com o bloco "foto aqui" (último item abaixo) e peça as fotos ao cliente.
- Pegue as coordenadas lendo o print; abra o recorte e confira antes de usar.
- Evite fotos com texto por cima, com outra pessoa no centro, com o ícone do Instagram
  (canto superior direito do post) ou com a moldura do avatar.
- Os prints têm baixa resolução: registre no briefing que as fotos são provisórias e peça as originais.
- Se nenhuma foto servir, use o bloco "foto aqui" (cor da marca, nunca foto de banco):
  `<div class="foto-aqui" role="img" aria-label="Foto da Fulana atendendo">foto aqui</div>`.
  O `modelos/base.html` já tem o estilo. A versão final não sai com esse bloco.

### 3. Direção visual
Leia `referencias/design-glass.md` e `referencias/fontes.md`. Decida e anote no briefing em
poucas linhas: fundo (escuro ou claro), cor de acento, par de fontes, **um** motivo visual do
nicho (naipes no poker, gotas numa clínica, fios numa costureira…) e o efeito de movimento principal.

### 4. Estrutura e textos
Leia `referencias/produtos.md`: o produto (do diagnóstico, do fechamento ou o que a Laís disser)
decide a estrutura. Landing Page, Site Institucional e Catálogo Digital são montados de jeitos
diferentes. Na dúvida, para a reunião, faça Landing Page.
Depois leia `referencias/estrutura-e-textos.md`. Escolha as seções conforme o objetivo e escreva
os textos a partir da bio e dos posts. A frase da bio costuma ser o melhor título.

### 5. Página → `clientes/<slug>/index.html`
Comece de `modelos/base.html` e consulte `clientes/thais-dresch/index.html` para ver o kit em uso.
Gere o link do WhatsApp com a mensagem codificada:

```bash
python -c "import urllib.parse as u; print('https://wa.me/55DDNUMERO?text='+u.quote('Oi Fulana! Vim pela sua página e quero…', safe=''))"
```

### 6. Checagem
Siga `referencias/checklist.md`. No mínimo:

```bash
python .claude/skills/landing-cliente/scripts/checar.py clientes/<slug>/index.html
```

O script valida o HTML, extrai o JavaScript para o `node --check`, confere os links do WhatsApp,
barra endereços do servidor da Vixen e lista os itens `confirmar`. Depois peça para a Laís abrir
a página no navegador e conferir no tamanho de celular também: no Windows, dois cliques no
`index.html`; no Mac, `open clientes/<slug>/index.html`.

### 7. Roteiro da reunião → `_privado/roteiro-reuniao.md`
Preencha `modelos/roteiro-reuniao.md`: o que você viu, o que trava, a ordem para mostrar a
página, as perguntas para completar, o produto sugerido e as objeções prováveis.

### 8. Super Admin → lead atualizado (e `_privado/crm.json`)
Primeiro preencha `modelos/crm.json` em `_privado/crm.json`: é o espelho do que vai para o painel.
Depois envie, nesta ordem, sempre com `agente: "producao"`:

1. **Lead novo** (não apareceu no passo 0): `criar_leads` com `empresa` (o nome que a Laís usa:
   a marca ou o nome da pessoa), `nicho`, `responsavel`, `cidade`, `instagram`, `whatsapp`, `site`,
   `origem: "Instagram"` (ou o que a Laís disser) e `notas` (o principal problema, em uma linha).
   Ele entra como **Novo lead**. Pegue o `id` com `listar_leads` logo depois.
2. **`atualizar_lead`** com `dados`, `diagnostico`, `briefing` e `nota`.
   - **Mande só os campos que estão vazios no painel.** A ferramenta troca qualquer campo que
     você mandar, e o que já está lá pode ter vindo do Diagnóstico ou da Laís. Se os prints
     contradizem o painel, não troque: conte para a Laís na entrega.
   - `diagnostico`:
     - `temSite`, `temLP`, `temGMN` e `temInstagram` são "Sim", "Não" ou "Não sei";
     - `igMovimento` é "Parado", "Baixa", "Média" ou "Alta";
     - `produto` é "Landing Page", "Site Institucional", "Catálogo Digital" ou "Presença Digital Completa";
     - `temperatura` ("Quente", "Morno" ou "Frio") só se a Laís disser;
     - `apresentar` é a ordem para mostrar a página, tirada do roteiro.
   - `briefing.empresa` precisa ficar preenchido: o painel cobra isso na etapa Reunião agendada.
   - `nota`: "1ª versão da página pronta em clientes/<slug>/ · N pendências".
3. **`adicionar_pendencias`**: um item para cada `.confirmar` da página e para cada coisa a pedir
   ao cliente (fotos, logo, domínio, formação…). Antes, compare com as pendências que o lead já
   tem e não repita: a ferramenta não ignora itens iguais.
   - `texto`: o que falta, curto ("Confirmar se a mentoria é em turma ou individual").
   - `categoria`: "Contato", "Imagens e logo", "Textos e informações", "Redes e links",
     "Domínio e acessos", "Dados da empresa", "Aprovação" ou "Outros".
   - `prioridade`:
     - "Bloqueia publicação": número do WhatsApp, fato da página que pode estar errado,
       formação em profissão regulamentada, domínio;
     - "Importante": fotos originais, formato do serviço;
     - "Desejável": logo, depoimentos, extras.
   - `onde`: a seção da página ("Como funciona, etapa 2").
   - `provisorio`: o que está na página agora ("texto neutro", "foto recortada do Instagram").
   - `mensagem`: a pergunta pronta para a Laís mandar ao cliente, em uma linha.
4. **`registrar_versao`**: uma por rodada.
   - A v1 é a página para a call. Depois da venda, registre uma nova a cada rodada de ajustes.
   - Ajuste pequeno antes da call não é versão nova.
   - Mande `status: "Em produção"`, `url` (o link publicado, ou vazio) e `notas` (pasta, itens a
     confirmar, fotos provisórias). A Laís troca o status no painel quando mostrar ou o cliente aprovar.
5. **Reunião:** se a Laís disse a data e o lead não tem reunião, `agendar_reuniao` com `data`
   (AAAA-MM-DD), `hora` e `canal`.
6. **`pedir_passagem`** com uma `nota` curta, **só se o lead estiver em Reunião agendada**. Ele vai
   para a mesa da Laís, que libera para **Call com a Laís**.
   Em outra etapa, não peça aqui (a passagem de Fechado · produção para Entregue é na "Entrega
   final"). Diga à Laís onde o lead está; por exemplo, lead novo fica em Novo lead e, se a reunião
   já está marcada, ela move o card no painel.
7. **`registrar_no_escritorio`**: de 3 a 5 linhas para o escritório da Produção. Diga o cliente,
   a pasta, o produto sugerido e quantas pendências há (e quantas bloqueiam), e o que a Laís precisa fazer.
8. Se a Laís deu uma preferência que vale para os próximos clientes ("não gosto de fundo escuro"),
   use `ver_estado`, ajuste o texto e mande o texto inteiro com `salvar_estado`.

Marque cada envio em `envio` no `crm.json`, com data e hora. O status das pendências ("Recebido",
"Aplicado no site") e a etapa do lead são mudados pela Laís no painel: o conector não altera.

**Se o conector não estiver na sessão ou uma chamada falhar:**
- Diga qual chamada falhou e deixe o `envio` dela vazio. Na próxima vez que a skill rodar com
  o conector, envie o que ficou pendente.
- Não tente outro caminho: não chame o Worker por `curl` e não peça o token.

### 9. Entrega para a Laís
Responda curto:
- onde está a página e como abrir (e `?revisao` no fim do endereço para ver o que falta);
- quantos itens estão a confirmar e quais fotos pedir;
- o produto sugerido para a proposta;
- **Super Admin:** o que foi feito (lead criado ou atualizado, quantas pendências, versão, passagem
  pedida) e em que etapa o lead está. Se algo ficou sem enviar, diga o que foi e por quê.

**Publicar** só quando a Laís pedir: `git add clientes/<slug>/index.html clientes/<slug>/img`,
commit e push. O GitHub Pages serve em `https://<usuário>.github.io/<repositório>/clientes/<slug>/`
(veja o usuário e o repositório em `git remote -v`). `_privado/` nunca entra no commit.
Depois de publicar, `atualizar_lead` com `previa_url` = o link. É o link que a Laís abre na call.

---

## Depois da venda: novas versões (Fechado · produção)

Quando a Laís pedir "aplica as respostas da Fulana", "faz a v2" ou "o cliente pediu ajustes":

1. **Leia o lead** com `ver_lead`:
   - `fechamento`: resultado, produto fechado, domínio e se a entrada e o saldo foram pagos;
   - `briefing.notas`: as notas da reunião;
   - `pendencias` com status "Recebido": a resposta ou o material chegou. O painel guarda o status,
     não a resposta. Se a resposta não estiver nas notas, peça para a Laís colar no chat. Fotos e
     logo recebidos vão para `_privado/recebido/`;
   - a última versão com status "Ajustes pedidos" e as `notas` dela: é o pedido do cliente.
   Se o produto fechado não for o da página (por exemplo, fechou Catálogo Digital), reorganize
   seguindo `referencias/produtos.md`.
   Sem o conector, trabalhe com o que a Laís colar no chat e com o `crm.json`.
2. **Conte as rodadas.** O escopo da Vixen tem 2 rodadas de ajuste. Uma rodada é cada vez que o
   cliente vê uma versão e pede mudança. A versão que só aplica as respostas da reunião não conta.
   - Se o pedido de agora for a 3ª rodada, avise a Laís antes de fazer: está fora do escopo, e
     quem decide é ela.
   - Também avise antes se o pedido mudar o escopo: outro produto, página nova, ou algo que
     precise de back-end (carrinho, pagamento, login, agenda online). Isso não entra na página.
3. **Aplique na página**, item por item:
   - troque o texto e tire o `class="confirmar"` e o `data-nota` do que foi respondido;
   - o que o cliente ainda não respondeu continua marcado;
   - troque as fotos provisórias pelas originais (recorte e comprima como no passo 2, até
     ~250 KB cada) e os blocos "foto aqui" pelas fotos recebidas;
   - rode o `checar.py` (passo 6).
4. **Super Admin**, sempre com `agente: "producao"`:
   - `registrar_versao` com `status: "Em produção"` e `notas` dizendo o que mudou, item por item
     ("Formato: turma online, 8 encontros semanais"). Uma versão por rodada, não por ajuste pequeno;
   - `adicionar_pendencias` só para o que apareceu agora (sem repetir as que existem);
   - `registrar_no_escritorio`: a versão, o que mudou e o que ainda falta;
   - diga à Laís quais pendências ela marca como "Aplicado no site" no painel: o conector não muda status.
5. Registre a rodada em `rodadas` no `crm.json`. Se a Laís pedir, publique a prévia (passo 9):
   o link continua o mesmo.
6. **Para a Laís:** versão pronta, o que mudou, o que ainda falta e as rodadas usadas ("1 de 2").

---

## Entrega final (site no domínio do cliente)

Quando a Laís disser que o cliente aprovou e pedir para colocar o site no ar.

1. **Confira antes**, com `ver_lead`:
   - `fechamento.saldoPago` marcado: o painel pede o saldo de 50% antes da publicação;
   - nenhuma pendência "Bloqueia publicação" em aberto (status diferente de "Aplicado no site"
     e "Não se aplica");
   - a última versão com status "Aprovada";
   - `fechamento.dominio` preenchido e `fechamento.dominioContratado` marcado.
   Se algo faltar, não publique: diga à Laís o que falta. Só siga se ela disser que quer publicar
   assim mesmo.
2. **Gere a cópia final:**
   ```bash
   python .claude/skills/landing-cliente/scripts/versao_final.py clientes/<slug> <dominio> ../site-<slug>
   ```
   - O script recusa se ainda houver item `confirmar` ou bloco "foto aqui".
   - Na cópia, ele:
     - tira o `noindex`;
     - aponta `canonical`, `og:url` e `og:image` para o domínio;
     - tira o comentário de protótipo;
     - cria o `CNAME`;
     - roda o `checar.py --final`.
   - A pasta `clientes/<slug>/` não muda: continua com `noindex`, como fonte e prévia. Ajuste
     futuro (manutenção) é feito nela, e depois o script roda de novo.
3. **Publicar**, só com a Laís pedindo: siga `referencias/publicar-dominio.md`. Cada cliente tem um
   repositório só dele, porque o GitHub Pages aceita um domínio por repositório. Lá também está
   como apontar o domínio.
4. **Super Admin**, sempre com `agente: "producao"`:
   - `atualizar_lead` com `nota` "Site no ar em https://<dominio>/" e `dados.site` = esse link,
     se o campo estiver vazio. Se tiver o site antigo do cliente, pergunte à Laís antes de trocar;
   - `pedir_passagem` com uma `nota` curta: vai de Fechado · produção para a mesa da Laís, que
     libera para **Entregue**;
   - `registrar_no_escritorio`: no ar, o domínio e até quando vai a garantia.
   Registre tudo em `entrega` no `crm.json`.
5. **Para a Laís:**
   - o link do site;
   - a garantia técnica de 15 dias, até `<data>`;
   - a manutenção mensal, que é opcional (R$ 99 a R$ 199);
   - o lembrete de pedir ao cliente para trocar o link da bio do Instagram.
