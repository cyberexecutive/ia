# -*- coding: utf-8 -*-
r"""
Compilador da Landing Page oficial do E-book:
  "COMO CRIAR VÍDEOS VIRAIS COM IA"

Gera c:\IA\curso\ebook.html (publicável em /ebook.html)
com preço R$ 47,00 + 20% OFF no Pix (R$ 37,60, economia de R$ 9,40), nova paleta
inspirada no degradê do Instagram (#FFD600 -> #FF7A30 -> #FF0169 + #12101A / #1B1824 / #FFFFFF),
fontes Barlow Semi Condensed ExtraBold + Montserrat, selo Cyber Executive - All Solutions,
prévias reais do PDF A4 e copy contundente, irônica, bem-humorada e sem moleza.

=============================================================================
NOTA SOBRE DADOS PENDENTES (ATUALIZAR ABAIXO E RODAR NOVAMENTE ESTE SCRIPT):
  1. BOOK_TITLE / BOOK_TITLE_HTML / BOOK_3D_TITLE_HTML -> se quiser complemento no nome
  2. CHECKOUT_URL   -> colar o link oficial de checkout (Cakto / Hotmart / Kiwify)
  3. GATEWAY_NAME   -> nome do gateway escolhido (ex.: "checkout oficial da Cakto")
  4. CANONICAL_URL  -> URL final publicada (ex.: "https://seusite.com/ebook.html")
  5. OG_IMAGE_URL   -> URL final da imagem og-ebook.png publicada
=============================================================================

Uso:
    python scripts/compile_ebook_landing.py
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
OUT_HTML = os.path.join(PROJECT_ROOT, "ebook.html")

# =============================================================================
# CONFIGURAÇÃO COMERCIAL DA OFERTA (ATUALIZAR QUANDO OS DADOS FINAIS CHEGAREM)
# =============================================================================
BOOK_TITLE = "COMO CRIAR VÍDEOS VIRAIS COM IA"
BOOK_TITLE_HTML = (
    'COMO CRIAR <span class="txt-grad">VÍDEOS VIRAIS</span> '
    'COM <span class="txt-yellow">IA</span>'
)
BOOK_3D_TITLE_HTML = (
    'COMO CRIAR<br/><span class="b-grad">VÍDEOS VIRAIS</span><br/>COM IA'
)

PRICE_CARD = "R$ 47,00"
PRICE_CARD_NUM = "47.00"
PIX_DISCOUNT_PCT = 20
PRICE_PIX = "R$ 37,60"
PRICE_PIX_NUM = "37.60"
PIX_SAVINGS = "R$ 9,40"

# >>> SUBSTITUIR QUANDO O CHECKOUT E O DOMÍNIO OFICIAL FOREM DEFINIDOS <<<
CHECKOUT_URL = "#oferta"  # Ex.: "https://pay.cakto.com.br/SEU_LINK_AQUI"
CHECKOUT_IS_EXTERNAL = CHECKOUT_URL.startswith("http")
GATEWAY_NAME = "checkout oficial"  # Ex.: "checkout oficial da Cakto"
CANONICAL_URL = "https://cyberexecutive.github.io/ia/ebook.html"
OG_IMAGE_URL = "https://cyberexecutive.github.io/ia/imagens/ebook-preview/og-ebook.png"


def build_landing_html() -> None:
    target_attr = ' target="_blank" rel="noopener"' if CHECKOUT_IS_EXTERNAL else ""

    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{BOOK_TITLE} | E-book Editorial A4 (Versão 1.0)</title>
  <meta name="description" content="Sem promessa de botão mágico. 50 páginas A4 diretas ao ponto: engenharia reversa frame a frame, personagens 3D travados, prompts 9:16 reais, auditoria anti-bug, edição cinematográfica e bastidores virais. {PRICE_CARD} ou {PRICE_PIX} no Pix ({PIX_DISCOUNT_PCT}% OFF)." />
  <meta name="keywords" content="como criar videos virais com ia, animacao 3d com ia, reels viral ia, tiktok ia, engenharia reversa videos virais, prompts video ia 9:16, personagens consistentes ia, ebook videos virais" />
  <meta name="author" content="Claudinei Lima — Cyber Executive • All Solutions" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#12101A" />

  <!-- Favicon & Ícone -->
  <link rel="icon" type="image/png" href="imagens/logo-all-solutions-viral.png" />
  <link rel="apple-touch-icon" href="imagens/logo-all-solutions-viral.png" />

  <!-- Canonical -->
  <link rel="canonical" href="{CANONICAL_URL}" />

  <!-- Open Graph / WhatsApp / Facebook / Instagram -->
  <meta property="og:site_name" content="Cyber Executive • All Solutions" />
  <meta property="og:type" content="book" />
  <meta property="og:url" content="{CANONICAL_URL}" />
  <meta property="og:title" content="{BOOK_TITLE} — E-book Editorial A4" />
  <meta property="og:description" content="Manual sem moleza de 50 páginas A4: do vídeo que já viralizou à sua animação 3D original de alto impacto. {PRICE_CARD} ({PIX_DISCOUNT_PCT}% OFF no Pix: {PRICE_PIX})." />
  <meta property="og:image" content="{OG_IMAGE_URL}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:locale" content="pt_BR" />

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{BOOK_TITLE}" />
  <meta name="twitter:description" content="50 páginas A4 sem enrolação: 6 módulos, 30 lições com prompts copiáveis, 6 estudos de caso reais e Guia de Bolso. {PRICE_PIX} no Pix." />
  <meta name="twitter:image" content="{OG_IMAGE_URL}" />

  <!-- Fontes Oficiais (Google Fonts: Barlow Semi Condensed ExtraBold + Montserrat) -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:ital,wght@0,600;0,700;0,800;1,700&family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/ebook-landing.css?v=1.0" />

  <!-- Schema.org JSON-LD (Book + Offer + FAQPage) -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Book",
        "@id": "{CANONICAL_URL}#book",
        "name": "{BOOK_TITLE}",
        "bookFormat": "https://schema.org/EBook",
        "bookEdition": "Versão 1.0",
        "numberOfPages": 50,
        "inLanguage": "pt-BR",
        "image": "{OG_IMAGE_URL}",
        "description": "Manual prático e editorial em PDF A4 (50 páginas) com o método completo para criar vídeos virais em 3D com Inteligência Artificial: garimpo de referências, engenharia reversa frame a frame, personagens travados, roteiro cena a cena, prompts 9:16, auditoria anti-bug, edição, legenda e escala de séries.",
        "author": {{
          "@type": "Person",
          "name": "Claudinei Lima"
        }},
        "publisher": {{
          "@type": "Organization",
          "name": "Cyber Executive — All Solutions"
        }},
        "offers": [
          {{
            "@type": "Offer",
            "name": "E-book PDF A4 — Pagamento à Vista no Pix ({PIX_DISCOUNT_PCT}% OFF)",
            "price": "{PRICE_PIX_NUM}",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": "{CHECKOUT_URL}"
          }},
          {{
            "@type": "Offer",
            "name": "E-book PDF A4 — Valor Padrão Cartão",
            "price": "{PRICE_CARD_NUM}",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": "{CHECKOUT_URL}"
          }}
        ]
      }},
      {{
        "@type": "FAQPage",
        "@id": "{CANONICAL_URL}#faq",
        "mainEntity": [
          {{
            "@type": "Question",
            "name": "Como funciona o desconto de {PIX_DISCOUNT_PCT}% no Pix?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "O valor padrão do e-book é {PRICE_CARD}. Ao finalizar pelo {GATEWAY_NAME} selecionando Pix, você garante {PIX_DISCOUNT_PCT}% de desconto imediato, pagando apenas {PRICE_PIX} (economia de {PIX_SAVINGS}) com liberação instantânea."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Preciso aparecer, ter câmera cara ou saber editar igual Hollywood?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Não precisa mostrar o rosto, não precisa de câmera nem de estúdio. Você precisa de um computador ou celular, ferramentas de IA e disciplina para seguir as 10 etapas — especialmente a conferência de 3 pontos e a edição limpa."
            }}
          }},
          {{
            "@type": "Question",
            "name": "O método fica preso a uma única ferramenta de IA?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Não. O método ensina a arquitetura universal de engenharia reversa, travamento de personagens, roteiro em pose inicial resolvida e anatomia de prompt 9:16 — funcionando em qualquer gerador moderno de imagem e vídeo com IA."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Posso ler no celular e também imprimir o Guia de Bolso?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Sim. As 50 páginas foram diagramadas no formato A4 Editorial de alto contraste, com sumário clicável para celular/PC e pronto para imprimir o Guia de Bolso e os 6 checklists."
            }}
          }}
        ]
      }}
    ]
  }}
  </script>
</head>
<body>

  <!-- BARRA SUPERIOR DE CONDIÇÃO PIX -->
  <div class="promo-bar">
    ★ CONDIÇÃO DIRETA NO PIX: <strong>{PIX_DISCOUNT_PCT}% OFF IMEDIATO</strong> — DE {PRICE_CARD} POR <strong>{PRICE_PIX}</strong> • DOWNLOAD IMEDIATO EM PDF A4
  </div>

  <!-- HEADER MINIMALISTA -->
  <header class="site-header">
    <div class="container nav-inner">
      <a href="#" class="brand-wrap" aria-label="Cyber Executive — All Solutions">
        <div class="brand-crest-ring">
          <img src="imagens/logo-all-solutions-viral.png" alt="Selo Cyber Executive All Solutions" />
        </div>
        <div class="brand-text">
          <span class="brand-main">VÍDEOS <span>VIRAIS</span> COM IA</span>
          <span class="brand-sub">Cyber Executive • All Solutions</span>
        </div>
      </a>

      <ul class="nav-links">
        <li><a href="#verdade">Sem Moleza</a></li>
        <li><a href="#por-dentro">Por Dentro</a></li>
        <li><a href="#conteudo">6 Módulos</a></li>
        <li><a href="#oferta">Oferta Pix</a></li>
        <li><a href="#faq">Dúvidas</a></li>
      </ul>

      <a href="#oferta" class="btn btn-pix btn-sm">
        Baixar — {PRICE_PIX} no Pix
      </a>
    </div>
  </header>

  <!-- ==================== HERO SECTION ==================== -->
  <section class="hero">
    <div class="hero-grid-bg"></div>
    <div class="container">
      <div class="hero-layout">
        <!-- Coluna Copy -->
        <div>
          <div class="eyebrow-pill">
            <span class="eyebrow-dot"></span>
            <span>E-BOOK EDITORIAL A4 • 50 PÁGINAS • VERSÃO 1.0</span>
          </div>

          <h1 class="hero-title">
            {BOOK_TITLE_HTML}
          </h1>

          <p class="hero-sub">
            Esqueça a conversa mole de “aperte 1 botão e acorde milionário”. Se você seguir este <strong>manual de 50 páginas à risca</strong>, vai criar animações 3D originais tão fortes quanto os vídeos que batem milhões no Reels e no TikTok — usando <strong>exatamente as mesmas técnicas</strong>. Mas aviso logo: exige dedicação, critério obsessivo e zero preguiça.
          </p>

          <div class="hero-price-strip">
            <div class="hps-pix">
              <span class="hps-badge">⚡ {PIX_DISCOUNT_PCT}% OFF NO PIX</span>
              <span class="hps-value">{PRICE_PIX}</span>
            </div>
            <div class="hps-divider"></div>
            <div class="hps-card">
              ou <strong>{PRICE_CARD}</strong> no cartão<br />
              <span>Entrega imediata em PDF A4</span>
            </div>
          </div>

          <div class="hero-ctas">
            <a href="#oferta" class="btn btn-pix btn-lg">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
              QUERO O MÉTODO COMPLETO ({PIX_DISCOUNT_PCT}% OFF PIX)
            </a>
            <a href="#por-dentro" class="btn btn-ghost btn-lg">
              Espiar Páginas por Dentro ↓
            </a>
          </div>

          <div class="hero-trust">
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              4 Prompts-Modelo copiáveis
            </span>
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              PDF A4 (Celular, PC &amp; Impressão)
            </span>
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              Garantia incondicional de 7 dias
            </span>
          </div>
        </div>

        <!-- Coluna Mockup 3D Editorial -->
        <div class="book-stage">
          <div class="book-glow"></div>
          <div class="book-3d" aria-label="Capa do E-book {BOOK_TITLE}">
            <div>
              <div class="book-top-tag">EDIÇÃO EDITORIAL A4 • VERSÃO 1.0</div>
              <div class="book-cover-title">
                {BOOK_3D_TITLE_HTML}
              </div>
            </div>

            <div class="book-crest">
              <img src="imagens/logo-all-solutions-viral.png" alt="Selo Cyber Executive All Solutions" />
            </div>

            <div class="book-quote">
              “A IA não faz milagre para preguiçoso. Siga o método à risca e seus vídeos vão jogar na liga dos que batem milhões.”
            </div>

            <div class="book-foot">
              6 Módulos • 30 Lições • 50 Páginas A4
            </div>
          </div>

          <div class="book-floating-pill">
            ⚡ Economia de {PIX_SAVINGS} pagando no Pix
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 1: VERDADES CONTUNDENTES ==================== -->
  <section class="section" id="verdade">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-pink">CHOQUE DE REALIDADE • SEM MASSAGEM NO EGO</div>
        <h2 class="section-title">Por Que 95% dos Vídeos de IA <span class="txt-grad">Morrem Com 200 Views</span></h2>
        <p class="section-desc">
          A culpa não é do algoritmo, nem de “shadowban misterioso”, nem de falta de sorte. A culpa é de quatro erros amadores que ninguém te conta porque dá mais clique vender fórmula mágica:
        </p>
      </div>

      <div class="fatal-grid">
        <article class="fatal-card">
          <div class="fatal-num">1,4 seg</div>
          <h3 class="fatal-label">Morte no Primeiro Pisco</h3>
          <p class="fatal-desc">
            Começou o vídeo com paisagem lenta, logo girando ou cena sem contraste? O polegar já foi embora. Você precisa <strong>esfregar o conflito na tela</strong> antes do segundo 3.
          </p>
        </article>

        <article class="fatal-card orange">
          <div class="fatal-num">400 cr.</div>
          <h3 class="fatal-label">Fogueira de Créditos</h3>
          <p class="fatal-desc">
            Gerar “videozinho de teste” sem roteiro aprovado em texto é o jeito mais rápido de torrar sua cota mensal e terminar o sábado com <strong>14 clipes inúteis</strong>.
          </p>
        </article>

        <article class="fatal-card yellow">
          <div class="fatal-num">1 letra</div>
          <h3 class="fatal-label">O Bug Que Derruba Tudo</h3>
          <p class="fatal-desc">
            Um “R$ 1 BILHÃO” na testa do neto, um rosto mudando na cena 9 ou uma foto com zoom mal disfarçada <strong>destroem a emoção inteira</strong> na frente do público.
          </p>
        </article>

        <article class="fatal-card grad">
          <div class="fatal-num">2×1</div>
          <h3 class="fatal-label">Obra + Mina dos Bastidores</h3>
          <p class="fatal-desc">
            Quem segue o método não joga erros fora: publica o <strong>filme limpo que faz chorar</strong> e transforma os bugs bizarros da IA num <strong>vídeo bônus narrado</strong> que explode comentários.
          </p>
        </article>
      </div>

      <div class="roi-callout">
        <p class="roi-text">
          <strong>A conta seca que fecha em 10 segundos:</strong> este manual completo custa <span class="em">{PRICE_PIX} no Pix</span> — menos do que um único pacote de créditos que um curioso queima testando prompt torto no primeiro fim de semana. Basta evitar <strong>um único lote de gerações jogadas no lixo</strong> (Lição 08) ou aplicar a <strong>Anatomia do Prompt 9:16</strong> (Lição 16) para o livro se pagar várias vezes logo no seu primeiro vídeo.
        </p>
        <a href="#oferta" class="btn btn-yellow btn-lg" style="white-space: nowrap;">
          Garantir por {PRICE_PIX} →
        </a>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 2: POR DENTRO DO E-BOOK ==================== -->
  <section class="section section-alt" id="por-dentro">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-yellow">PROVA VISUAL REAL • SEM ENROLAÇÃO</div>
        <h2 class="section-title">Espie <span class="txt-grad">Por Dentro das 50 Páginas</span> Antes de Comprar</h2>
        <p class="section-desc">
          Nada de bloco infinito de texto genérico escrito por quem nunca produziu um vídeo na vida. Cada página foi diagramada em formato editorial A4 de alto contraste — com prompts reais copiáveis, diagramas, casos reais e checklists. Clique para ampliar:
        </p>
      </div>

      <div class="preview-grid">
        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-sumario.png" data-caption="Sumário Completo Clicável — 6 Módulos, 30 Lições, 6 Estudos de Caso e Apêndices">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-sumario.png" alt="Prévia do Sumário Completo do E-book" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Sumário Clicável</h3>
          <p class="preview-desc">Navegação instantânea pelas 50 páginas na ordem exata de produção — do garimpo à escala.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-licao.png" data-caption="Lição 16 — Anatomia Cirúrgica do Prompt de Cena 9:16: Template Copiável, 3 Pilares e Mandamento">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-licao.png" alt="Prévia da Lição sobre Anatomia do Prompt 9:16" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">30 Lições Com Prompts Reais</h3>
          <p class="preview-desc">1 tema por página com terminal de prompt/diagrama exclusivo, 3 pilares técnicos e tapa de realidade.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-caso.png" data-caption="Estudo de Caso 01 Comentado + Plano de Ação Imprimível ao Final de Cada Módulo">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-caso.png" alt="Prévia do Estudo de Caso 01 e Plano de Ação" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Casos Reais &amp; Checklists</h3>
          <p class="preview-desc">Tombos reais de produção dissecados sem dó + plano de ação com caixinhas para executar.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-guia.png" data-caption="Apêndice A — Guia de Bolso Imprimível: Prompt Master, 7 Filtros Anti-Bug, Termômetro Viral vs. UTI e Specs">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-guia.png" alt="Prévia do Apêndice Guia de Bolso" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Guia de Bolso &amp; UTI</h3>
          <p class="preview-desc">Os 6 blocos do prompt, os 7 filtros anti-bug, termômetro viral e specs de exportação em 1 folha.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 3: MAPA DOS 6 MÓDULOS ==================== -->
  <section class="section" id="conteudo">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-orange">DO VÍDEO REFERÊNCIA À SUA OBRA ORIGINAL</div>
        <h2 class="section-title">O Que Você Vai Dominar na Marra em <span class="txt-yellow">Cada Módulo</span></h2>
        <p class="section-desc">
          Baseado no processo real de criação de <strong>“Dois Avôs, Dois Netos Gêmeos”</strong> (21 cenas + bastidores narrados). 30 lições cirúrgicas em 6 módulos progressivos, cada um fechado com Estudo de Caso Comentado e Plano de Ação Prático.
        </p>
      </div>

      <div class="modules-grid">
        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 01</span>
            <h3 class="mod-title">Mentalidade Anti-Moleza &amp; Garimpo Cirúrgico</h3>
          </div>
          <ul class="mod-list">
            <li>O mito do “botão mágico” e a Regra de Ouro: inspiração ≠ cópia</li>
            <li>Regra da Conta Pequena: achando formatos que viralizam sem fama</li>
            <li>Os 5 Critérios de Ouro para escolher a referência certa para IA</li>
            <li>O Dossiê do Concorrente: o que salvar antes de abrir qualquer gerador</li>
            <li>Psicologia do viral: gancho nos 3s, contraste e curva emocional</li>
          </ul>
          <div class="mod-case-tag">★ Caso 01: O “Espertão” Que Copiou Frame a Frame e Tomou Shadowban + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 02</span>
            <h3 class="mod-title">Engenharia Reversa &amp; História Original</h3>
          </div>
          <ul class="mod-list">
            <li>Prompt Modelo 1 (8 blocos): análise frame por frame sem alucinação</li>
            <li>Lendo a tabela de cenas, padrão emocional e saltos de tempo</li>
            <li>A Regra da Economia Brutal: texto 100% aprovado antes de 1 crédito</li>
            <li>Transplante real (Mirtilo → Dois Avôs) &amp; lei das plaquinhas curtas</li>
            <li>Final que faz chorar vs. gancho preguiçoso + Prompt Modelo 2</li>
          </ul>
          <div class="mod-case-tag">★ Caso 02: Torrou 400 Créditos “Testando Cenas” Sem Plano Aprovado + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 03</span>
            <h3 class="mod-title">Personagens Travados &amp; Roteiro Blindado</h3>
          </div>
          <ul class="mod-list">
            <li>Fim do rosto mutante: imagens oficiais em corpo inteiro e fundo limpo</li>
            <li>Ficha Técnica completa (copiável) colada em todo prompt de cena</li>
            <li>Truque dos gêmeos (“mesmo rosto, roupa diferente”) e anti-drift facial</li>
            <li>Arquitetura completa das 21 cenas + 3 cartelas de passagem de tempo</li>
            <li>As 5 Leis do roteiro para IA (pose inicial resolvida) + Prompt Modelo 3</li>
          </ul>
          <div class="mod-case-tag">★ Caso 03: O Neto Que Mudou de Cara na Cena 9 e Virou Outro Moleque + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 04</span>
            <h3 class="mod-title">Engenharia de Prompts, Geração &amp; Plano B</h3>
          </div>
          <ul class="mod-list">
            <li>Anatomia cirúrgica do Prompt 9:16 tela cheia em 3D Pixar + PT-BR</li>
            <li>Dissecação literal da Cena 8 (solidão na mansão) palavra por palavra</li>
            <li>Ritmo profissional: gerar 1 cena por vez (mais barato no final)</li>
            <li>Plano B quando a IA recusa ou trava: trocar enquadramento mantendo a dor</li>
            <li>Por que foto animada com zoom (Ken Burns) mata seu vídeo na hora</li>
          </ul>
          <div class="mod-case-tag">★ Caso 04: A IA Bloqueou o Sofá — e Nasceu a Cena Mais Forte do Filme + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 05</span>
            <h3 class="mod-title">Auditoria Implacável, Montagem &amp; Exportação</h3>
          </div>
          <ul class="mod-list">
            <li>Conferência de 3 Pontos (início/meio/fim) + 7 filtros + corte de 0,8s</li>
            <li>Tolerância zero a erro grave &amp; a mina de ouro dos bastidores filme antigo</li>
            <li>Timeline profissional: cartelas de 2–3s, crossfade 0,5s e respiro final</li>
            <li>Trilha emocional livre de copyright, fade 2s/3s e padrão -14 LUFS</li>
            <li>Exportação 1080×1920 / 4K (H.264 + AAC) sem compressão assassina</li>
          </ul>
          <div class="mod-case-tag">★ Caso 05: Um “R$ 1 BILHÃO” na Testa Errada Que Derrubou a Montagem + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 06</span>
            <h3 class="mod-title">Legenda Magnética, Métricas &amp; Fábrica de Séries</h3>
          </div>
          <ul class="mod-list">
            <li>Template real de legenda linha a linha (ordem, contraste, pergunta, CTA)</li>
            <li>Onde e quando postar (11h–13h / 19h–22h BR), capa 9:16 e combo bônus</li>
            <li>Pós-postagem 1h/4h/24h, comentário fixado e a Regra do Dia 2</li>
            <li>Autópsia sem filtro dos 8 erros que queimam créditos e reputação</li>
            <li>Fábrica de séries &amp; universos recorrentes + Prompt Modelo 4 (10 ideias)</li>
          </ul>
          <div class="mod-case-tag">★ Caso 06: O Vídeo Que Começou Morto nas 4h e Explodiu no Dia 2 + Checklist</div>
        </article>
      </div>

      <div class="appendices-strip">
        <div class="app-card">
          <span class="app-badge">APÊNDICE A</span>
          <div>
            <h4>Guia de Bolso Imprimível: Prompts, 7 Filtros &amp; UTI</h4>
            <p>Os 6 blocos do prompt blindado, os 7 filtros da conferência de 3 pontos, Termômetro Viral vs. UTI, Regra 30/40/30 e specs de exportação (1080×1920, -14 LUFS, 0,5s fade) numa única folha.</p>
          </div>
        </div>
        <div class="app-card">
          <span class="app-badge">APÊNDICE B</span>
          <div>
            <h4>Glossário Sem Enrolação (16 Termos-Chave)</h4>
            <p>Hook, Engenharia Reversa, Character Sheet, Drift Facial, Pose Inicial Resolvida, Frame Sujo 0,8s, Plano B, Crossfade, -14 LUFS, Bloopers e Onda do Dia 2 em português direto.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 4: FILTRO DIRETO ==================== -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-yellow">FILTRO SINCERO ANTES DE COMPRAR</div>
        <h2 class="section-title">Este E-book é Para Você?</h2>
      </div>

      <div class="filter-grid">
        <div class="filter-box yes">
          <h3>✓ SIM, é para você se...</h3>
          <ul class="filter-list">
            <li><span class="f-icon">✓</span><span>Você quer criar vídeos virais em 3D com IA no nível dos que batem milhões — sem aparecer na câmera, sem estúdio e sem depender de sorte.</span></li>
            <li><span class="f-icon">✓</span><span>Está disposto a seguir um passo a passo rigoroso, conferir cena por cena, refazer o que ficar ruim e construir qualidade real.</span></li>
            <li><span class="f-icon">✓</span><span>Quer economizar dezenas de horas e centenas de créditos usando prompts testados em produção real em vez de chutar no escuro.</span></li>
            <li><span class="f-icon">✓</span><span>Prefere um manual direto, irônico, bem-humorado e sem enrolação do que 30 horas de aula morna de guru de palco.</span></li>
          </ul>
        </div>

        <div class="filter-box no">
          <h3>✕ NÃO é para você se...</h3>
          <ul class="filter-list">
            <li><span class="f-icon">✕</span><span>Você está procurando um “prompt mágico de 1 linha” para apertar enter, ir deitar no sofá e acordar viralizado sem esforço.</span></li>
            <li><span class="f-icon">✕</span><span>Tem preguiça de conferir início, meio e fim da cena e acha que “ninguém vai reparar” num personagem com 6 dedos e plaquinha errada.</span></li>
            <li><span class="f-icon">✕</span><span>Se ofende fácil quando ouve verdades duras com bom humor e prefere alguém dizendo que qualquer vídeo meia-boca vai bombar.</span></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 5: OFERTA IRRECUSÁVEL ==================== -->
  <section class="section" id="oferta">
    <div class="container">
      <div class="offer-wrap">
        <div class="offer-crest">
          <img src="imagens/logo-all-solutions-viral.png" alt="Cyber Executive — All Solutions" />
        </div>

        <div class="sec-tag sec-tag-orange">ACESSO VITALÍCIO • ENTREGA AUTOMÁTICA</div>
        <h2 class="offer-title">{BOOK_TITLE}</h2>
        <p class="offer-sub">E-book Editorial A4 (Versão 1.0 • 50 Páginas) • Download imediato em PDF de alta resolução</p>

        <ul class="offer-checklist">
          <li><span class="chk">✓</span><span><strong>50 páginas A4 diagramadas</strong> (celular, PC &amp; impressão)</span></li>
          <li><span class="chk">✓</span><span><strong>6 Módulos &amp; 30 Lições</strong> sem filtro e sem moleza</span></li>
          <li><span class="chk">✓</span><span><strong>4 Prompts-Modelo + Template 9:16</strong> prontos p/ copiar</span></li>
          <li><span class="chk">✓</span><span><strong>Estudo completo das 21 cenas</strong> (“Dois Avôs, Dois Netos”)</span></li>
          <li><span class="chk">✓</span><span><strong>6 Estudos de Caso Reais</strong> + 6 Planos de Ação imprimíveis</span></li>
          <li><span class="chk">✓</span><span><strong>Guia de Bolso + Glossário</strong> com 16 termos técnicos</span></li>
        </ul>

        <div class="pricing-compare">
          <div class="price-option card-opt">
            <div class="po-top">
              <span class="po-label">Cartão de Crédito</span>
            </div>
            <div class="po-price">{PRICE_CARD}</div>
            <div class="po-note">Valor padrão no {GATEWAY_NAME}</div>
          </div>

          <div class="price-option pix-opt">
            <div class="po-top">
              <span class="po-label">⚡ Pagamento no Pix</span>
              <span class="po-discount-pill">{PIX_DISCOUNT_PCT}% DE DESCONTO</span>
            </div>
            <div>
              <span class="po-old">{PRICE_CARD}</span>
              <span class="po-price">{PRICE_PIX}</span>
            </div>
            <div class="po-note">Economia imediata de <strong>{PIX_SAVINGS}</strong> • Liberação em segundos</div>
          </div>
        </div>

        <a href="{CHECKOUT_URL}"{target_attr} class="btn btn-pix btn-xl js-checkout-link">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
          SIM! QUERO O MANUAL POR {PRICE_PIX} NO PIX
        </a>

        <div class="offer-meta-row">
          <span>🔒 Checkout 100% Criptografado</span>
          <span>📩 Receba no E-mail em Segundos</span>
          <span>📱 Celular, Tablet, PC e Impressão A4</span>
        </div>

        <div class="guarantee-strip">
          <div class="g-badge">
            <strong>7</strong>
            DIAS
          </div>
          <p>
            <strong>Garantia Blindada de Risco Zero:</strong> baixe o manual, devore os 6 módulos, rode os 4 prompts-modelo e aplique o processo na sua primeira história original. Se em até 7 dias você não sentir que este guia entrega dezenas de vezes mais do que {PRICE_PIX}, peça reembolso integral pela plataforma — sem letras miúdas e sem drama.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 6: FAQ ==================== -->
  <section class="section section-alt" id="faq">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-yellow">RESPOSTAS SEM ENROLAÇÃO</div>
        <h2 class="section-title">Perguntas Frequentes</h2>
      </div>

      <div class="faq-list">
        <div class="faq-item active">
          <button class="faq-q" type="button">
            <span>Como garanto os {PIX_DISCOUNT_PCT}% de desconto no Pix ({PRICE_PIX})?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              É automático: clique no botão da oferta para abrir o {GATEWAY_NAME}. Ao selecionar a opção <strong>Pix</strong>, o desconto de {PIX_DISCOUNT_PCT}% é aplicado sobre o valor padrão de {PRICE_CARD}, fechando em <strong>{PRICE_PIX}</strong> (economia exata de {PIX_SAVINGS}) com liberação em segundos.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Preciso aparecer nos vídeos, ter câmera profissional ou PC de cinema?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              Nada disso. Você não precisa aparecer, gravar voz (se não quiser — exceto nos bastidores opcionais!) nem comprar câmera ou luz de estúdio. Todo o processo roda em ferramentas de IA na nuvem + um editor de vídeo simples. O que você realmente precisa é disciplina para seguir o método sem pular etapas.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>O método funciona em quais ferramentas de Inteligência Artificial?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              O método foi desenhado para ser <strong>independente de plataforma</strong>: a engenharia reversa funciona em IAs multimodais de análise de vídeo (como Gemini) e a anatomia de prompts 9:16 + travamento de personagens com imagem de referência funciona nos principais geradores de imagem e vídeo 3D atuais (Veo, Kling, Sora, Runway e sucessores). Ferramentas mudam todo mês; método sólido fica.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Se eu seguir o e-book, meus vídeos vão ficar no nível dos que viralizam?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              <strong>Sim — se você seguir à risca, sem preguiça.</strong> As técnicas de gancho, contraste emocional, travamento de personagens, pose inicial resolvida, conferência de 3 pontos, crossfade de 0,5s e legenda magnética são exatamente as mesmas usadas nos vídeos de milhões de views. Mas não há mágica: exige capricho, revisão honesta e constância.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Este produto é um curso em vídeo ou um e-book editorial em PDF?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              É um <strong>E-book Editorial completo em PDF A4 (50 páginas)</strong> — pensado para você ir direto ao ponto, copiar os prompts em segundos, marcar os checklists e imprimir o Guia de Bolso para deixar ao lado do monitor, sem perder horas assistindo enrolação.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>A compra é segura? E se eu achar o tom direto demais?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              100% segura com pagamento criptografado e entrega digital automática. E você ainda tem <strong>7 dias de garantia incondicional</strong>: se concluir que prefere continuar tentando adivinhar prompt no chute, basta solicitar reembolso total dentro do prazo sem burocracia.
            </div>
          </div>
        </div>
      </div>

      <div style="text-align: center; margin-top: 38px;">
        <a href="#oferta" class="btn btn-pix btn-lg">
          Ver Oferta Especial no Pix — {PRICE_PIX} ↑
        </a>
      </div>
    </div>
  </section>

  <!-- ==================== FOOTER ==================== -->
  <footer class="site-footer">
    <div class="container">
      <div class="footer-brand">
        <div class="brand-crest-ring" style="width:40px; height:40px;">
          <img src="imagens/logo-all-solutions-viral.png" alt="Cyber Executive All Solutions" />
        </div>
        <div class="brand-text" style="text-align:left;">
          <span class="brand-main">CYBER <span>EXECUTIVE</span></span>
          <span class="brand-sub">All Solutions • Vídeos Virais com IA</span>
        </div>
      </div>
      <p class="footer-copy">
        © Cyber Executive — All Solutions • Todos os direitos reservados • E-book Versão 1.0
      </p>
      <p class="footer-disclaimer">
        <strong>Aviso Legal:</strong> Este produto possui caráter estritamente educacional e técnico. Os resultados de visualizações, engajamento e crescimento em redes sociais variam de pessoa para pessoa e dependem diretamente da dedicação, qualidade de execução, consistência e respeito às diretrizes de cada plataforma. Não prometemos ganhos garantidos nem fórmulas mágicas sem trabalho.
      </p>
    </div>
  </footer>

  <!-- BARRA STICKY MOBILE -->
  <div class="mobile-sticky-cta" aria-label="Oferta rápida no Pix">
    <div class="msc-price">
      <small>{PIX_DISCOUNT_PCT}% OFF no Pix</small>
      <strong>{PRICE_PIX}</strong>
    </div>
    <a href="#oferta" class="btn btn-pix btn-sm" style="flex:1;">
      Ver Oferta Pix →
    </a>
  </div>

  <!-- LIGHTBOX DE AMPLIAÇÃO DAS PRÉVIAS -->
  <div class="lightbox" id="preview-lightbox" role="dialog" aria-modal="true" aria-label="Prévia ampliada do e-book">
    <div class="lightbox-inner">
      <button type="button" class="lightbox-close" id="lightbox-close" aria-label="Fechar">×</button>
      <img id="lightbox-img" src="" alt="Prévia ampliada" />
      <div class="lightbox-cap" id="lightbox-cap"></div>
    </div>
  </div>

  <script>
  document.addEventListener('DOMContentLoaded', () => {{
    // 1. FAQ Accordion
    const items = document.querySelectorAll('.faq-item');
    items.forEach((item) => {{
      const btn = item.querySelector('.faq-q');
      const ans = item.querySelector('.faq-a');
      if (item.classList.contains('active') && ans) {{
        ans.style.maxHeight = ans.scrollHeight + 'px';
      }}
      btn.addEventListener('click', () => {{
        const open = item.classList.contains('active');
        items.forEach((other) => {{
          other.classList.remove('active');
          const oa = other.querySelector('.faq-a');
          if (oa) oa.style.maxHeight = null;
        }});
        if (!open) {{
          item.classList.add('active');
          ans.style.maxHeight = ans.scrollHeight + 'px';
        }}
      }});
    }});

    // 2. Lightbox de prévia das páginas do e-book
    const lb = document.getElementById('preview-lightbox');
    const lbImg = document.getElementById('lightbox-img');
    const lbCap = document.getElementById('lightbox-cap');
    const lbClose = document.getElementById('lightbox-close');

    document.querySelectorAll('.js-preview').forEach((card) => {{
      card.addEventListener('click', () => {{
        lbImg.src = card.dataset.src;
        lbCap.textContent = card.dataset.caption || '';
        lb.classList.add('open');
      }});
    }});

    const closeLb = () => lb.classList.remove('open');
    lbClose.addEventListener('click', closeLb);
    lb.addEventListener('click', (e) => {{ if (e.target === lb) closeLb(); }});
    document.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') closeLb(); }});

    // 3. Propagação automática de parâmetros UTM / tracking para links externos de checkout
    const qs = window.location.search;
    if (qs && qs.length > 1) {{
      document.querySelectorAll('.js-checkout-link').forEach((a) => {{
        const rawHref = a.getAttribute('href') || '';
        if (rawHref.startsWith('http')) {{
          const sep = a.href.includes('?') ? '&' : '?';
          a.href = a.href + sep + qs.substring(1);
        }}
      }});
    }}
  }});
  </script>
</body>
</html>
'''
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Landing page gerada com sucesso: {OUT_HTML} ({len(html):,} bytes)")


if __name__ == "__main__":
    build_landing_html()
