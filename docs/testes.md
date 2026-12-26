# Testes

Executados em 26/12/2026, em servidor local. O site não foi publicado.

## Navegadores

Chrome, Edge, Firefox e WebKit (motor do Safari), via Playwright. Todas as verificações passaram na rodada final:

- 12 tamanhos de tela, de 320×568 a 2560×1440, em pé e deitado: sem rolagem horizontal, sem elementos fora da tela e com botões e links de no mínimo 44 px de altura (exceto o link da marca e o de pular conteúdo)
- Menu por clique e por teclado; Esc fecha e devolve o foco
- Links internos levam às seções; todas as imagens carregam; sem erros de JavaScript
- Menu disponível sem JavaScript (só no Chrome)

## Acessibilidade

axe-core em 390, 768 e 1440 px, no Chrome: nenhuma violação automática. O axe pediu revisão manual de contraste em textos sobre o grafismo.

## Lighthouse

As notas e os tempos da medição final estão na tabela abaixo.

| | Celular | Desktop |
|---|---|---|
| Performance | 100 | 100 |
| Acessibilidade | 100 | 100 |
| Boas práticas | 100 | 100 |
| SEO | 100 | 100 |
| LCP | 1,4 s | 0,3 s |
| CLS | 0 | 0,006 |

INP não é medido em laboratório.

## Links externos

WhatsApp, Instagram, Google Maps e site principal responderam 200.

## Não testado

- Aparelhos físicos (iPhone, Android) e Samsung Internet
- Leitores de tela
- Envio real de mensagem pelo WhatsApp
- Desempenho no endereço definitivo
