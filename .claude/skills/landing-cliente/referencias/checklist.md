# Checklist antes da reunião

## Automático
```bash
python .claude/skills/landing-cliente/scripts/checar.py clientes/<slug>/index.html
```
(No Mac: `python3`.)
Confere:
- HTML bem fechado e JavaScript sem erro de sintaxe (`node --check`);
- `noindex`, `viewport`, `lang="pt-BR"` e título;
- fotos existem e têm `alt`;
- links do WhatsApp com número válido;
- nenhum recurso externo além do Google Fonts, nenhum `fetch` ou formulário;
- nada do servidor da Vixen (`/api/contato`, `/mcp/`, `superadmin`, tokens);
- nenhum `{{marcador}}` esquecido.

No fim, lista os itens `confirmar`.

## Conteúdo
- [ ] Todo fato da página está nos prints ou foi dito pela Laís.
- [ ] Nada de depoimento, número, preço, formação ou prêmio inventado.
- [ ] Profissão regulamentada: sem depoimento, sem promessa, sem antes e depois.
- [ ] Os itens `confirmar` estão no briefing, na seção "A confirmar".
- [ ] Nome, @ e número de WhatsApp conferidos letra por letra.
- [ ] A mensagem do WhatsApp abre certa (acentos aparecem, não `%C3%AD`).

## Visual (a Laís abre a página: dois cliques no `index.html`, ou `open` no Mac)
- [ ] Celular (360 a 400 px): nada vaza para o lado, botões cabem, título não quebra feio.
- [ ] Computador: o hero cabe na primeira tela com o botão visível.
- [ ] Texto legível em cima do vidro e das fotos.
- [ ] Fotos sem ícone do Instagram, sem borda do avatar, sem texto cortado.
- [ ] Com "reduzir movimento" ligado no sistema, a página aparece montada e parada.
- [ ] `?revisao` no fim do endereço mostra os itens a confirmar.

## Entrega
- [ ] `_privado/briefing.md`, `_privado/roteiro-reuniao.md` e `_privado/crm.json` preenchidos.
- [ ] Super Admin: lead criado ou atualizado, pendências sem repetir as que já existiam, versão
      registrada, passagem pedida só se o lead estava em Reunião agendada. O que não foi enviado
      está com `envio` vazio no `crm.json`.
- [ ] Nada de `_privado/` vai para o commit.

## Nova versão (depois da venda)
- [ ] O que o cliente respondeu saiu do `confirmar`; o que não respondeu continua marcado.
- [ ] Fotos provisórias trocadas pelas originais recebidas.
- [ ] Versão registrada com o que mudou, item por item, e rodada anotada em `rodadas`.
- [ ] A Laís sabe quais pendências marcar como "Aplicado no site" e quantas rodadas já foram usadas.

## Entrega final (domínio do cliente)
- [ ] No painel: saldo pago, nenhuma pendência "Bloqueia publicação" aberta, última versão
      "Aprovada", domínio preenchido e contratado. Ou a Laís mandou seguir assim mesmo.
- [ ] `versao_final.py` rodou sem erro (ele já roda o `checar.py --final`).
- [ ] `og:image` com endereço completo: o link no WhatsApp aparece com foto.
- [ ] Domínio abrindo com HTTPS, no celular e no computador.
- [ ] Lead com o link do site, passagem pedida para Entregue e data de fim da garantia (15 dias).
