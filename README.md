# LC Estética e Saúde Integrativa: o espaço

Página única e estática que apresenta o espaço da clínica a pacientes. HTML, CSS e JavaScript puros, sem dependências nem etapa de build.

## Executar localmente

    python ferramentas/servidor.py

Abra http://localhost:4173.

## Estrutura

- `index.html`: todo o conteúdo
- `assets/css/`: `variables.css` (tokens e fontes), `base.css`, `components.css`, `responsive.css`
- `assets/js/main.js`: menu recolhível
- `assets/images/`: imagens geradas em AVIF, WebP e JPEG
- `ferramentas/`: servidor local e gerador de imagens
- `docs/`: planejamento, Design System, inventário e testes
- `materiais/`: fotos originais. **Nunca publicar** (está no `.gitignore`)

## Atualizar o conteúdo

- **Textos:** edite `index.html`.
- **Contatos e horário:** aparecem no texto, nos links `wa.me` e `tel:` e no bloco `application/ld+json`. Altere todos.
- **Fotos:** coloque a original em `materiais/fotos-originais/`, ajuste a lista em `ferramentas/gerar-imagens.py` e execute `python ferramentas/gerar-imagens.py` (requer Pillow com AVIF). Se as dimensões mudarem, atualize `srcset`, `width` e `height` no HTML.

## Antes de publicar

1. Confirmar telefone, endereço, horário e CNPJ.
2. Confirmar a licença da fonte Belly Betty (`assets/fonts/belly-betty.ttf`, Ef Studio).
3. Definir o endereço do site e então adicionar `canonical`, `og:url`, `og:image`, `sitemap.xml` e `robots.txt`. Todos exigem o endereço completo ou dependem dele.
4. Receber a logo e criar o favicon.

## Publicar no GitHub Pages (somente com autorização)

1. Envie o projeto a um repositório e confira que `materiais/` não foi incluída.
2. Em Settings > Pages, escolha a branch e a pasta raiz.
3. Se houver domínio próprio, informe-o na mesma tela e ajuste o DNS.

Com a publicação pela raiz, `docs/` e `ferramentas/` também ficam acessíveis.
