# Glass UI · como a Vixen usa vidro

O vidro só funciona quando tem **algo bonito atrás** para desfocar: gradientes da cor da marca,
manchas de luz, uma foto, um motivo gráfico grande. Vidro em cima de fundo liso vira só um cartão cinza.

## 1. Escolha o modo pela marca do cliente

| Modo | Quando | Fundo | Vidro | Texto |
|---|---|---|---|---|
| **Escuro** | marcas noturnas, premium, esporte, jogo, tecnologia | cor da marca bem escura + 2 ou 3 manchas de luz | `rgba(255,255,255,.06 a .12)` | creme / branco |
| **Claro** | saúde, beleza, bem-estar, infantil, gastronomia diurna | creme ou pastel + manchas da cor da marca | `rgba(255,255,255,.45 a .65)` | quase preto |

## 2. Tokens (sempre no `:root`)

```css
:root{
  --fundo:#050f0b;  --marca:#0a2a1f;  --marca-2:#0f3d2e;   /* cores do cliente */
  --acento:#e8c88f; --acento-2:#c99a52;                    /* uma cor de destaque só */
  --texto:#f5f0e7;  --texto-2:rgba(245,240,231,.76);  --texto-3:rgba(245,240,231,.54);
  --borda:rgba(255,255,255,.13);
  --display:"Instrument Serif", Georgia, serif;
  --corpo:"Manrope", system-ui, sans-serif;
  --mono:"DM Mono", ui-monospace, monospace;
  --raio:26px; --max:1160px;
}
```

Tire as cores **das fotos e da identidade do cliente**: o tom dominante do feed vira o fundo,
um detalhe recorrente (o dourado de um colar, o rosa de uma embalagem) vira o acento.

## 3. Receitas

**Vidro escuro**
```css
.vidro{position:relative;border-radius:var(--raio);border:1px solid var(--borda);
  background:linear-gradient(145deg,rgba(255,255,255,.115),rgba(255,255,255,.035) 62%);
  -webkit-backdrop-filter:blur(18px) saturate(150%);backdrop-filter:blur(18px) saturate(150%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 40px 80px -40px rgba(0,0,0,.85)}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){
  .vidro{background:rgba(13,42,32,.95)}}   /* sem suporte: cor sólida da marca */
```

**Vidro claro**
```css
.vidro{border-radius:var(--raio);border:1px solid rgba(255,255,255,.7);
  background:linear-gradient(145deg,rgba(255,255,255,.7),rgba(255,255,255,.4));
  -webkit-backdrop-filter:blur(16px) saturate(160%);backdrop-filter:blur(16px) saturate(160%);
  box-shadow:inset 0 1px 0 #fff,0 30px 60px -30px rgba(60,40,30,.35)}
```

**Fundo com profundidade** (camada fixa atrás de tudo)
```html
<div class="ambiente" aria-hidden="true"><div class="aurora a1"></div><div class="aurora a2"></div></div>
```
```css
.ambiente{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;
  background:radial-gradient(120% 85% at 50% -15%,var(--marca-2),var(--marca) 40%,var(--fundo) 78%)}
.aurora{position:absolute;border-radius:50%}
.aurora.a1{width:60vmax;height:60vmax;left:-22vmax;top:-6vmax;background:radial-gradient(circle,rgba(35,135,98,.55),transparent 62%)}
```
Use gradiente radial para as manchas, **não** `filter: blur()` em elemento grande (pesa no celular).
Um granulado leve por cima (SVG `feTurbulence` em data URI, opacidade .15 a .2) tira o aspecto de plástico.

**Reflexo que segue o mouse** (só em quem tem mouse): veja `.reflexo` no exemplo da Thaís.

## 4. Regras de ouro

- **Contraste primeiro.** Texto em cima de vidro precisa de 4.5:1. Se a foto atrás for clara
  demais, aumente a opacidade do vidro ou escureça a foto com um gradiente.
- **Não aninhe vidro dentro de vidro.** O vidro de dentro só desfoca o de fora e fica sujo.
- **Limite no celular:** até uns 12 elementos com `backdrop-filter` visíveis ao mesmo tempo.
  Faixas largas (topo, rodapé) podem ser vidro; listas longas, prefira cartão sólido translúcido.
- **Borda de 1 px clara + brilho interno no topo** (`inset 0 1px 0`) é o que dá cara de vidro.
- **Raio generoso** (20 a 34 px) e sombras longas e suaves.
- **Um acento só.** O dourado da Thaís aparece em botões, ícones e títulos em itálico, e em mais nada.
- `opacity` menor que 1 num elemento pai desliga o desfoque dos filhos durante a animação.
  Tudo bem na entrada, mas não deixe nada parado com opacidade parcial em volta de vidro.

## 5. Movimento (JavaScript puro)

Escolha **um efeito principal** que conte algo do nicho, mais 2 ou 3 de apoio:

| Efeito | Uso | No exemplo |
|---|---|---|
| Revelar ao rolar (`.revela` + IntersectionObserver) | sempre | todas as seções |
| Elementos flutuantes com profundidade (mouse e rolagem) | hero | fichas em volta da foto |
| Cartas, cards ou peças que se montam ao entrar na tela | pilares, serviços | cartas em leque |
| Faixa infinita de palavras-chave | entre o hero e o resto | faixa dos pilares |
| Linha que se desenha nas etapas | como funciona | linha dourada |
| Fotos inclinadas tipo polaroid | estilo de vida, bastidores | "sem sacrificar sua vida" |
| Comparar antes e depois (arrastar) | estética, reforma (não usar em saúde regulamentada) | site da Vixen |
| Números que sobem | **só com número real** | — |

Sempre:
- `requestAnimationFrame` e um único listener de rolagem;
- `@media (prefers-reduced-motion:reduce)` deixa tudo montado e parado;
- `html.js .revela{opacity:0}`: sem JS, o conteúdo continua visível.
