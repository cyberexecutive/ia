---
name: ebook-editorial-pipeline
description: >-
  Padrão oficial Cyber Executive — All Solutions (v2.0) para criar e-books editoriais A4 de 50 páginas,
  prévias reais, criativos 1:1/OG, landing page de alta conversão (/ebook.html + /index.html) e
  publicação blindada no GitHub Pages com proteção rigorosa contra vazamento do PDF pago.
  Ative sempre que o usuário mencionar "ebook-editorial-pipeline", "nosso padrão de e-book",
  ou pedir para criar/atualizar um e-book A4 editorial e sua página de vendas.
---

# E-book Editorial Pipeline — Padrão Oficial v2.0 (Cyber Executive • All Solutions)

Este padrão define a arquitetura ponta a ponta para gerar **e-books editoriais A4 de 50 páginas exatas**, ativos visuais de conversão, **landing page (`/ebook.html` + `/index.html`)** e **repositório GitHub Pages blindado** (zero exposição de PDF pago, scripts ou assinatura).

> **Referências detalhadas (leia conforme a etapa):**
> - Identidade visual, paleta, fontes e regras de contraste: [design-system.md](./references/design-system.md)
> - Arquitetura das 50 páginas A4, compilação Chrome Headless e QA: [editorial-50p-blueprint.md](./references/editorial-50p-blueprint.md)
> - Blindagem Git/GitHub Pages, pre-commit hook e checklist de deploy: [security-github-pages.md](./references/security-github-pages.md)
> - Ativos mestres prontos para copiar em todo novo projeto:
>   - Selo oficial (`1024×1024` PNG): [logo-all-solutions-viral.png](./resources/logo-all-solutions-viral.png)
>   - Assinatura CEO (usar apenas no Posfácio p. 50 — **nunca** commitar): [assinatura-ceo.png](./resources/assinatura-ceo.png)

---

## 1. Dados de Entrada a Coletar ou Centralizar

Antes de compilar, identifique os dados comerciais (se algum faltar, centralize em constantes claramente marcadas no topo de `scripts/compile_ebook_landing.py` para troca rápida):
- `BOOK_TITLE`: nome de divulgação do e-book/curso
- `PRICE_CARD`: valor padrão no cartão (ex.: `R$ 47,00`)
- `PIX_DISCOUNT_PCT`: percentual de desconto no Pix (padrão `20` → `R$ 37,60`, economia `R$ 9,40`)
- `CHECKOUT_URL` e `GATEWAY_NAME` (ex.: `https://pay.cakto.com.br/...` / `"checkout oficial da Cakto"`)
- `GITHUB_REPO` e `CANONICAL_URL` (ex.: `https://cyberexecutive.github.io/<repo>/ebook.html`)
- Material base (PDF, roteiro, notas ou briefing) e tom editorial (padrão: **contundente, direto ao ponto, bem-humorado, irônico, duro quando necessário, sem meias palavras e sem promessas mágicas**).

---

## 2. Estrutura de Diretórios do Novo Projeto

```text
<projeto>/
├── .github/
│   ├── CODEOWNERS                      # * @cyberexecutive (PÚBLICO)
│   └── workflows/jekyll-gh-pages.yml   # Deploy Pages somente push na main (PÚBLICO)
├── .gitignore                          # Blindagem aplicada ANTES do 1º commit (PÚBLICO)
├── _config.yml                         # Exclusões explícitas do Jekyll (PÚBLICO)
├── README.md                           # Vitrine pública limpa sem caminhos internos (PÚBLICO)
├── sitemap.xml                         # / e /ebook.html (PÚBLICO)
├── index.html                          # OG tags + redirect preservando UTMs -> ebook.html (PÚBLICO)
├── ebook.html                          # Landing page compilada (PÚBLICO)
├── css/ebook-landing.css               # Design System v2.0 (PÚBLICO)
├── imagens/
│   ├── logo-all-solutions-viral.png    # Copiado de ./resources/ (PÚBLICO)
│   ├── assinatura-ceo.png              # Copiado de ./resources/ (SOMENTE LOCAL — IGNORADO)
│   ├── capa-ebook-1x1.png              # 1200×1200 gerada pelo compilador (PÚBLICO)
│   ├── criativo-ebook-pix-1x1.png      # 1200×1200 oferta Pix (PÚBLICO)
│   └── ebook-preview/
│       ├── og-ebook.png                # 1200×630 Open Graph (PÚBLICO)
│       ├── preview-sumario.png         # Página 04 real (PÚBLICO)
│       ├── preview-licao.png           # Lição destaque real (PÚBLICO)
│       ├── preview-caso.png            # Estudo de Caso 01 real (PÚBLICO)
│       └── preview-guia.png            # Apêndice A Guia de Bolso real (PÚBLICO)
├── ebook/                              # SOMENTE LOCAL — BLOQUEADO NO .gitignore + hook
│   ├── ebook-a4.html                   # HTML completo 50 páginas
│   └── <Slug-do-Ebook>-Ebook.pdf       # PDF A4 final (50 páginas exatas)
└── scripts/                            # SOMENTE LOCAL — BLOQUEADO NO .gitignore + hook
    ├── compile_ebook.py                # Compila HTML/PDF + 4 prévias + OG + criativos 1:1
    └── compile_ebook_landing.py        # Compila ebook.html
```

---

## 3. Fluxo Obrigatório de Execução (6 Etapas)

1. **Scaffold & Ativos Mestres:**
   - Crie as pastas acima e copie `./resources/logo-all-solutions-viral.png` e `./resources/assinatura-ceo.png` para `imagens/`.
   - Crie **imediatamente** `.gitignore`, `_config.yml` e `.github/CODEOWNERS` conforme [security-github-pages.md](./references/security-github-pages.md).
2. **Arquitetura Editorial (50 Páginas Exatas):**
   - Planeje os **6 Módulos × 7 páginas** (Divisória + 5 Lições com diagrama/prompt exclusivo + Estudo de Caso Comentado + Plano de Ação com 4 checkboxes), mais Págs. 01–05 (Capa, Rosto/Legal, Apresentação, Sumário Clicável I e II) e Págs. 48–50 (Apêndice A Guia de Bolso, Apêndice B Glossário 16 termos, Posfácio dark com assinatura branca + selo).
   - Siga rigorosamente os tokens de cor, tipografia e contraste de [design-system.md](./references/design-system.md).
3. **Compilação do E-book & Ativos Visuais (`scripts/compile_ebook.py`):**
   - Gere `ebook/ebook-a4.html` com CSS `@page { size: A4; margin: 0; }` e `.page { width: 210mm; height: 297mm; overflow: hidden; page-break-after: always; }`.
   - Use **Google Chrome Headless** (`--headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=...`) — zero dependência de `pip install`.
   - Renderize na mesma execução as 4 prévias reais A4 (`794×1123` a `1.5x`), `og-ebook.png` (`1200×630`), `capa-ebook-1x1.png` (`1200×1200`) e `criativo-ebook-pix-1x1.png` (`1200×1200`).
4. **Landing Page de Alta Conversão (`css/ebook-landing.css` + `scripts/compile_ebook_landing.py`):**
   - Compile `ebook.html` contendo: Promo Bar → Header fixo → Hero + Mockup 3D CSS → 4 Argumentos Fatais + Callout ROI → 4 Prévias A4 clicáveis com Lightbox → Mapa dos 6 Módulos + 2 Apêndices → Filtro Sincero Sim/Não → Box de Oferta (Cartão vs. Pix 20% OFF + Garantia 7 dias) → FAQ Accordion (6 perguntas) → Footer + Aviso Legal + Barra Sticky Mobile + propagação de UTMs + JSON-LD (`Book` + `Offer` + `FAQPage`).
   - Gere `index.html` (redirect imediato preservando UTMs + meta OG) e `sitemap.xml`.
5. **Auditoria Visual & Técnica Obrigatória (QA):**
   - Valide `PDF_PAGE_COUNT == 50` via regex `/Type\s*/Page\b` no PDF gerado.
   - Rode auditoria automática em Chrome Headless checando `scrollHeight <= clientHeight + 2` em todas as 50 `.page` (desconsiderando glows decorativos de fundo na capa/posfácio).
   - Inspecione visualmente (`read_file`) as 4 prévias, `og-ebook.png`, `capa-ebook-1x1.png`, `criativo-ebook-pix-1x1.png`, capa/posfácio e screenshots da `ebook.html` (Hero, Oferta/FAQ e Mobile) — garantindo zero quebra estranha de preço, `.pill-tag` compacta (`align-self: flex-start`) e contraste perfeito.
6. **Publicação Blindada no GitHub (quando o usuário informar o repositório):**
   - Instale o hook local `.git/hooks/pre-commit` antes do primeiro commit.
   - Audite `git status --short --untracked-files=all` e `git ls-tree -r --name-only HEAD` garantindo **zero** PDF, `ebook/`, `scripts/` ou `assinatura-ceo.png` rastreados.
   - Ao receber o link definitivo de checkout (Cakto/Kiwify/Hotmart), atualize `CHECKOUT_URL` / `GATEWAY_NAME`, recompile `ebook.html`, atualize `README.md`, sincronize com `git pull --rebase origin main` e faça push.

