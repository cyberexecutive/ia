# Blueprint Editorial A4 (50 Páginas Exatas) & Pipeline de Renderização

## 1. Mapa Fixo das 50 Páginas

| Páginas | Seção | Fundo | Elementos Obrigatórios |
| :--- | :--- | :--- | :--- |
| **p. 01** | Capa Editorial Full-Bleed | `#12101A` | Grade sutil + glows radiais, barra degradê topo, pill edição, título impactante c/ degradê, selo centralizado, manifesto em caixa, 4–5 pílulas de temas, rodapé `6 Módulos • 30 Lições • 6 Estudos de Caso` |
| **p. 02** | Folha de Rosto, Ficha & Legal | `#FFFFFF` | Barra degradê topo, selo `30mm`, título/subtítulo, divisor degradê, card Ficha Editorial (grid 2 cols), card Aviso Legal & Direitos Autorais |
| **p. 03** | Apresentação | `#FFFFFF` | Cabeçalho corrente, pill, título + lead c/ barra lateral, painel dark com visão geral do método, 3 cards numerados (`01/02/03`), callout de leitura no rodapé |
| **p. 04–05** | Sumário Completo Clicável | `#FFFFFF` | Links internos reais `<a href="#pXX">` (funcionam nativamente no PDF Chrome!), p. 04: Frente + Módulos 01–03; p. 05: Módulos 04–06 + Apêndices & Posfácio |
| **p. 06, 13, 20, 27, 34, 41** | Divisórias dos 6 Módulos | Topo `#12101A` + Base `#FFFFFF` | Marca d'água gigante (`01`..`06`), pill `MÓDULO 0X DE 06`, título, introdução, linha degradê, lista clicável `ROTEIRO DE EXECUÇÃO DESTE MÓDULO` (5 lições + ★ Estudo de Caso) |
| **30 páginas** | 30 Lições (5 por módulo) | `#FFFFFF` | Running header, pill compacta, H1, lead, **painel visual/diagrama/prompt exclusivo** (`#12101A` c/ barra degradê topo), 3 cards numerados (`01` amarelo, `02` laranja, `03` rosa), callout ácido/prático no rodapé |
| **p. 12, 19, 26, 33, 40, 47** | 6 Estudos de Caso + Plano de Ação | `#FFFFFF` | 3 cards empilhados (`A SITUAÇÃO REAL` itálico amarelo suave, `A DECISÃO ESTRATÉGICA` dark `#12101A`, `ANÁLISE & LIÇÃO COMENTADA`), caixa imprimível `PLANO DE AÇÃO PRÁTICO` com 4 checkboxes |
| **p. 48** | Apêndice A — Guia de Bolso | `#FFFFFF` | Folha única "cole na parede": 2 tabelas lado a lado + tabela termômetro Saudável vs. UTI + barra visual de regra + 4 KPIs dark no rodapé |
| **p. 49** | Apêndice B — Glossário | `#FFFFFF` | Grid `2×8` com exatamente **16 termos-chave** sem enrolação |
| **p. 50** | Posfácio Executivo | `#12101A` | Texto final motivador e duro, manifesto em destaque, assinatura CEO em branco + nome/cargo + selo + copyright `Página 50 de 50` |

---

## 2. Regras de CSS Anti-Estouro (Zero Overflow)

- `@page { size: A4; margin: 0; }`
- `html, body { width: 210mm; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }`
- `.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; break-after: page; display: flex; flex-direction: column; }`
- `.page:last-child { page-break-after: auto; break-after: auto; }`
- `.page-inner { padding: 13mm 15mm 12mm 15mm; display: flex; flex-direction: column; height: 100%; }`
- Rodapé e callout usam `margin-top: auto;` para ancoragem limpa sem empurrar conteúdo para fora.
- Embutir `logo-all-solutions-viral.png` e `assinatura-ceo.png` como `data:image/png;base64,...` dentro do HTML compilado para evitar falhas de caminho em arquivos temporários.

---

## 3. Comandos Chrome Headless (Sem Dependências Externas Python)

Executável padrão Windows: `C:\Program Files\Google\Chrome\Application\chrome.exe`

1. **PDF A4 (50 páginas):**
   ```text
   --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=<OUT_PDF> <FILE_URI>
   ```
2. **Prévias reais A4 (4 PNGs em `imagens/ebook-preview/`):**
   Envolver apenas o `<section class="page">` alvo (p. 04, lição destaque, p. 12, p. 48) num HTML temporário com `width: 794px; height: 1123px;` e rodar:
   ```text
   --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1.5 --window-size=794,1123 --virtual-time-budget=6000 --screenshot=<OUT_PNG> <TMP_URI>
   ```
3. **Criativos de Marketing:**
   - `imagens/ebook-preview/og-ebook.png` → `--window-size=1200,630 --force-device-scale-factor=1`
   - `imagens/capa-ebook-1x1.png` → `--window-size=1200,1200 --force-device-scale-factor=1`
   - `imagens/criativo-ebook-pix-1x1.png` → `--window-size=1200,1200 --force-device-scale-factor=1`

---

## 4. Checklist de QA Obrigatório Antes de Entregar

1. **Contagem exata de páginas no PDF:**
   ```python
   import re
   data = open(OUT_PDF, "rb").read()
   assert len(re.findall(rb"/Type\s*/Page\b", data)) == 50
   ```
2. **Auditoria de overflow vertical (págs. 02–49):** rodar script via Chrome `--dump-dom` confirmando `inner.scrollHeight <= inner.clientHeight + 2` em todas as páginas do miolo.
3. **Inspeção visual real (`read_file`):** abrir e revisar `preview-sumario.png`, `preview-licao.png`, `preview-caso.png`, `preview-guia.png`, `og-ebook.png`, `capa-ebook-1x1.png`, `criativo-ebook-pix-1x1.png` e screenshots da landing page (Hero desktop, Oferta+FAQ e Mobile) corrigindo qualquer quebra de linha, desalinhamento ou contraste antes de finalizar.

