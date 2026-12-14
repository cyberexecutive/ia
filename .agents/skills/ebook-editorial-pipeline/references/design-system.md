# Design System Oficial v2.0 — Paleta Degradê Instagram + Grafite

## 1. Paleta de Cores (Obrigatória)

| Papel | Nome | HEX | RGB | Onde Usar |
| :--- | :--- | :--- | :--- | :--- |
| Início do degradê (0%) | Amarelo | `#FFD600` | `255, 214, 0` | Degradê, destaques em fundo escuro, badges de urgência/Pix (sempre com texto `#12101A`) |
| Meio do degradê (50%) | Laranja | `#FF7A30` | `255, 122, 48` | Degradê, bordas quentes, divisores, setas, acentos de cards |
| Fim do degradê (100%) | Rosa | `#FF0169` | `255, 1, 105` | Degradê, alertas, barras de contraste, sombra glow dos CTAs |
| Fundo principal escuro | Grafite escuro | `#12101A` | `18, 16, 26` | Capa, Posfácio, painéis visuais/prompts, fundo da Landing Page, escudo e gravata |
| Superfície escura | Grafite médio | `#1B1824` | `27, 24, 36` | Cards internos, círculo interno do selo, terminais de prompt, caixas de comparação |
| Fundo claro / destaque | Branco | `#FFFFFF` | `255, 255, 255` | Miolo das páginas A4 (impressão econômica), títulos no modo dark, camisa do selo |

### Gradientes Oficiais
- **Diagonal (padrão principal):** `linear-gradient(135deg, #FFD600 0%, #FF7A30 50%, #FF0169 100%)`
- **Horizontal (barras topo/divisor):** `linear-gradient(90deg, #FFD600 0%, #FF7A30 50%, #FF0169 100%)`

---

## 2. Regras de Contraste & Legibilidade (Críticas)

1. **Nunca use `#FFD600` como cor de texto sobre fundo branco `#FFFFFF`.** Em páginas brancas do miolo A4, use variantes escuras da mesma família para texto/labels:
   - Texto principal: `#12101A` • Corpo secundário: `#3D384D` • Metadados: `#6C6580`
   - Acentos legíveis no branco: Laranja escuro `#E05212`, Rosa escuro `#D60058` / `#C70052`, Âmbar escuro `#996E00`.
2. **Texto sobre `#FFD600` ou sobre o degradê principal deve ser SEMPRE `#12101A`** (contraste máximo).
3. **Símbolos em fundos amarelos/degradê:** nunca coloque emoji amarelo (`⚡`) sobre o início amarelo (`#FFD600`) de uma barra/botão em degradê; use `★` ou ícone `<svg>` em `currentColor` (`#12101A`).
4. **Assinatura CEO em página escura (p. 50):** aplicar `filter: brightness(0) invert(1); opacity: 0.94;` sobre `assinatura-ceo.png`.
5. **Pílulas de seção no miolo A4 (`.pill-tag`):** sempre declarar `align-self: flex-start;` dentro de containers `flex-direction: column` para nunca esticar a 100% da largura.
6. **Preços nos criativos (`og-ebook.png` e `criativo-ebook-pix-1x1.png`):** sempre aplicar `white-space: nowrap;` no botão/preço Pix (`PIX: R$ 37,60 (20% OFF)` e `R$ 37,60`) para impedir quebra de linha feia.

---

## 3. Tipografia Oficial (Google Fonts)

```html
<link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:ital,wght@0,600;0,700;0,800;1,700&family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,500;1,600&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet" />
```

- **Display / Títulos / Números / Badges / Botões / Capas:** `'Barlow Semi Condensed', sans-serif` (pesos `700`, `800` ExtraBold — mesma fonte da legenda do selo).
- **Corpo / Subtítulos / Cards / FAQ / Copy:** `'Montserrat', sans-serif` (pesos `400..900` + itálico `500/600` — mesma fonte da logo).
- **Prompts copiáveis / Specs técnicos / Caminhos de arquivo:** `'JetBrains Mono', 'Consolas', monospace`.

---

## 4. Ativos Mestres de Marca

- **Selo circular:** `../resources/logo-all-solutions-viral.png` (`1024×1024`, fundo transparente, legenda `CYBER EXECUTIVE - ALL SOLUTIONS`). Copiar para `imagens/logo-all-solutions-viral.png` em todo novo projeto.
- **Assinatura CEO:** `../resources/assinatura-ceo.png`. Copiar para `imagens/assinatura-ceo.png` apenas localmente (embutida em base64 no HTML do PDF; nunca publicada no GitHub).

