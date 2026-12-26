# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Página única e estática que divulga o espaço da LC Estética e Saúde Integrativa a pacientes. HTML, CSS e JavaScript puros, sem build.

- Servidor local: `python ferramentas/servidor.py` (http://localhost:4173)
- Gerar imagens: `python ferramentas/gerar-imagens.py`

Regras do cliente:

- Não inventar informações, nem incluir tratamentos ou sublocação.
- Usar somente as fotos fornecidas, sem retoque; recortar o que expõe certificados, QR codes ou papéis.
- `materiais/` nunca é publicada. Publicar o site só com autorização expressa.
- Cores e tokens ficam em `assets/css/variables.css`; decisões em `docs/design-system.md`, escopo e pendências em `docs/planejamento.md`.
- Telefone, endereço e horário se repetem no texto, nos links e no JSON-LD de `index.html`.
