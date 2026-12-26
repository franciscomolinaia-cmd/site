# Design System

Valores extraídos do `style.css` de https://www.lcsaudeintegrativa.com.br/ em 26/12/2026. Itens marcados **[aprovado]** mudam o uso atual e foram autorizados em 26/12/2026.

## Cores

| Papel | Valor | Contraste medido |
|---|---|---|
| Primária (bronze) | `#8B6F47` | 4,71 no branco; 4,19 em `#F5F1EC` |
| Primária escura | `#6B5437` | 6,33 em `#F5F1EC` |
| Primária clara | `#AB8F67` | 3,06 com texto branco |
| Nome da marca | `#7A6F63` | 4,90 no branco; 4,36 em `#F5F1EC` |
| Secundária (terracota) | `#C77A52` | 3,32 no branco; 2,95 em `#F5F1EC` |
| Fundos | `#FFFFFF`, `#FAF8F5`, `#F8F4F0`, `#F5F1EC` | n/a |
| Texto principal | `#2D2D2D` | 12,25 em `#F5F1EC` |
| Texto secundário | `#5D5D5D` | 6,58 no branco |

Regras de uso:

- **[aprovado]** Botão principal em `#8B6F47` sólido com texto branco, no lugar do degradê até `#AB8F67`.
- **[aprovado]** Texto pequeno em bronze sobre creme usa `#6B5437`.
- **[aprovado]** Terracota só em detalhes decorativos e na logo.
- **[aprovado]** Botão de WhatsApp na cor da marca: branco sobre `#25D366` tem contraste de 1,98.

## Tipografia

- Nome da marca: Belly Betty (licença a confirmar)
- Títulos: Playfair Display
- Textos: Poppins
- Escala atual: 12, 14, 16, 18, 20, 24, 30, 36, 48 e 60 px. Corpo de texto com no mínimo 16 px.

## Espaçamento, bordas e sombras

- Espaços: 8, 16, 24, 32, 48, 64 e 96 px
- Raios: 4, 8, 16 e 24 px
- Sombras: apenas os dois níveis mais leves do site atual
  - `0 1px 2px 0 rgba(0,0,0,.05)`
  - `0 4px 6px -1px rgba(0,0,0,.1), 0 2px 4px -1px rgba(0,0,0,.06)`

## Componentes

- **Botões:** principal (sólido) e secundário (contorno). Altura mínima de 44 px.
- **Links:** sublinhados no corpo do texto; a cor nunca é o único sinal.
- **Cards:** fundo claro, raio de 16 px, sombra leve.
- **Navegação:** menu curto, recolhível no celular, operável por teclado.
- **Estados:** hover, foco visível de no mínimo 2 px, ativo e página atual.

## Breakpoints

Mobile first: base, 640, 768, 1024 e 1280 px.

## Movimento

Transições de 150 a 300 ms, só em cor, opacidade e pequenos deslocamentos. Desativadas com `prefers-reduced-motion`.

## Grafismo

**[aprovado]** Padrão geométrico inspirado no painel vazado de madeira da clínica, discreto e apenas decorativo.
