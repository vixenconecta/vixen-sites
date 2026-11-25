# Produto → estrutura do site

O produto vem do diagnóstico (`produto`), do fechamento (`fechamento.produto`) ou do que a Laís
disser. Todos seguem as regras da SKILL.md:
- um `index.html` com `img/`;
- só front;
- o WhatsApp como ação principal;
- nada inventado.

O que muda é a estrutura.

## Landing Page
Uma página, **um objetivo**, um botão principal. São de 5 a 8 seções, escolhidas em
`estrutura-e-textos.md`. É o padrão para a reunião, mesmo quando o produto ainda não está definido.

## Site Institucional
Continua sendo um `index.html` só, mais longo e com **menu**.
- **Topo:** menu com âncoras (`#sobre`, `#servicos`, `#contato`…).
  - No celular, o menu abre num botão. Use `<details><summary>Menu</summary>…</details>`, que
    funciona sem JavaScript, ou um `<button aria-expanded>`.
  - Cada seção com âncora leva `scroll-margin-top` igual à altura do topo fixo.
- **Seções típicas:** início, sobre, serviços, diferenciais, galeria, avaliações, endereço e horário,
  contato, rodapé.
  - **Serviços:** um bloco por serviço, cada um com o próprio botão de WhatsApp e o nome do serviço
    na mensagem.
  - **Endereço:** um link para o Google Maps (`https://maps.google.com/?q=…`), sem mapa embutido.
    O `checar.py` barra `iframe` externo.
  - **Rodapé:** razão social e CNPJ, só se vieram do cliente.
- **Mais de uma página:** só se o cliente pedir. Cada página é uma pasta com `index.html` próprio
  (`servicos/index.html`), que copia o `<style>` da principal e passa no `checar.py`.
  A `versao_final.py` publica só o `index.html` da raiz e o `img/`. Se houver mais páginas,
  copie as pastas delas para o destino à mão e rode o `checar.py --final` em cada uma.

## Catálogo Digital
Vitrine com o pedido feito pelo WhatsApp.
- **Sem back-end:** sem carrinho, sem pagamento, sem estoque e sem login. Se o cliente pedir isso,
  avise a Laís, porque está fora do padrão da Vixen.
- **Produtos escritos no HTML,** sem arquivo `.json` (o `checar.py` barra `fetch`):
  - um `<article class="produto" data-cat="…">` por produto, com foto, nome, descrição curta e
    preço só se o cliente divulga;
  - agrupe os produtos por categoria.
- **Filtro por categoria:** botões no topo da vitrine e JS simples que mostra e esconde
  (`hidden`). Sem JavaScript, tudo aparece. O botão ativo leva `aria-pressed="true"`.
- **Pedido:** cada produto tem um "Pedir no WhatsApp" com o nome dele na mensagem:
  `Oi! Vim pelo seu catálogo e quero o <produto>.`
  Gere os links como no passo 5 da SKILL.md (um `python -c` com uma lista dá todos de uma vez).
- **Fotos:**
  - 600 px de largura, em webp;
  - `loading="lazy"` a partir da segunda fileira;
  - proporção igual em todas (`aspect-ratio`), para a grade não pular.
  - Produto sem foto boa leva o bloco "foto aqui" e uma pendência "Imagens e logo".
- **Tamanho:** até uns 60 produtos numa página. Se passar disso, fale com a Laís (fica pesado no
  celular). Uma saída é mostrar os destaques e mandar o resto para o WhatsApp.
- **Na 1ª versão:** os produtos vêm dos posts e dos destaques. A lista completa, com preços, vira
  pendência "Textos e informações", com prioridade "Importante".

## Presença Digital Completa
O site segue o Site Institucional, ou a Landing Page se o cliente tem um objetivo só.
Identidade visual, kit de posts e destaques não são desta skill. O que o site precisar disso
(logo, paleta definitiva) vira pendência, e avise a Laís.
