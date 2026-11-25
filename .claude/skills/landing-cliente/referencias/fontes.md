# Fontes · pares testados (Google Fonts)

Regra: **1 fonte de título + 1 de texto + (opcional) 1 mono** para pequenos detalhes.
Carregue só os pesos usados e sempre com `&display=swap`. Todas abaixo têm ç, ã, õ, é.

Formato do link:
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=TITULO&family=TEXTO&display=swap" rel="stylesheet">
```

| Clima da marca | Título | Texto | Família no link (copiar) | Nichos |
|---|---|---|---|---|
| Elegante, editorial | Instrument Serif (só 400 + itálico) | Manrope | `Instrument+Serif:ital@0;1` · `Manrope:wght@400;500;600;700` | mentoria, consultoria, coach, advocacia |
| Clássico refinado | Cormorant Garamond | Hanken Grotesk | `Cormorant+Garamond:ital,wght@0,500;0,600;1,500` · `Hanken+Grotesk:wght@400;500;600` | joalheria, noivas, arquitetura |
| Luxo de moda | Bodoni Moda | Jost | `Bodoni+Moda:ital,wght@0,500;1,500` · `Jost:wght@300;400;500` | estética, beleza, moda |
| Acolhedor, orgânico | Fraunces | DM Sans | `Fraunces:wght@400;500;600` · `DM+Sans:wght@400;500;700` | saúde, terapias, café, artesanato |
| Doce, afetivo | Young Serif (só 400) | Outfit | `Young+Serif` · `Outfit:wght@300;400;600` | confeitaria, festas, infantil, pet |
| Criativo, atual | Bricolage Grotesque | Figtree | `Bricolage+Grotesque:wght@400;600;800` · `Figtree:wght@400;500;700` | estúdio, design, social media, eventos |
| Tecnologia, precisão | Space Grotesk | Inter | `Space+Grotesk:wght@500;700` · `Inter:wght@400;500;600` | TI, odontologia digital, engenharia |
| Moderno, arredondado | Unbounded | Manrope | `Unbounded:wght@500;700` · `Manrope:wght@400;600` | apps, educação, cursos online |
| Força, esporte | Anton (só 400) | Barlow | `Anton` · `Barlow:wght@400;600;700` | academia, luta, personal, esportes |
| Gastronomia marcante | Gloock (só 400) | Hanken Grotesk | `Gloock` · `Hanken+Grotesk:wght@400;600` | restaurante, bar, vinho |

Mono para etiquetas, números e "olhos" de seção: `DM+Mono:wght@400;500` ou `JetBrains+Mono:wght@400;500`.

## Como usar bem
- Título grande e com contraste de tamanho: `clamp(46px, 7vw, 96px)` no hero.
- Itálico do serifado na palavra que importa (`<em>sem sacrificar</em>`) com a cor de acento.
- Texto corrido entre 16 e 19 px, altura de linha 1.5 a 1.65.
- Olho de seção em mono, caixa-alta, 12 a 13 px, espaçamento .12em a .14em.
- Se a marca já tem fonte própria e ela existe no Google Fonts, use a dela.
- Fonte com peso único (marcada "só 400"): não peça `wght@600`, senão o link quebra.
