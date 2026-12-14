# Blindagem de Repositório, Proteção do E-book Pago & Deploy GitHub Pages

Todo projeto de e-book publicado no GitHub Pages DEVE seguir esta blindagem desde o **primeiro commit** — nunca exponha o PDF pago, o HTML completo do miolo, os scripts geradores nem a assinatura manuscrita em repositório público.

---

## 1. `.gitignore` Obrigatório (Criar Antes do 1º `git add`)

```gitignore
# Arquivos de sistema e temporários
Thumbs.db
ehthumbs.db
Desktop.ini
$RECYCLE.BIN/
.DS_Store

# Logs, backups, arquivos compactados e segredos
*.log
*.bak
*.zip
*.rar
*.7z
.env
.env.*
*.key
*.pem

# Python / Jekyll build cache
__pycache__/
*.pyc
_site/
.jekyll-cache/

# =============================================================================
# BLINDAGEM DO E-BOOK PAGO & ATIVOS PRIVADOS (NUNCA PUBLICAR NO GITHUB)
# =============================================================================
ebook/
*.pdf
*.epub
*.mobi
*.docx
scripts/
imagens/assinatura-ceo.png
```

---

## 2. Hook Local Anti-Vazamento (`.git/hooks/pre-commit`)

Instalar imediatamente após `git init -b main` (usa `--diff-filter=ACMR` para bloquear adições/modificações mas permitir `git rm --cached`):

```sh
#!/bin/sh
# Blindagem local anti-vazamento: impede commit acidental do e-book pago ou ativos privados
BLOCKED=$(git diff --cached --name-only --diff-filter=ACMR | grep -iE '(^ebook/|\.pdf$|\.epub$|\.mobi$|\.docx$|^scripts/|assinatura-ceo\.png$|\.env)' || true)
if [ -n "$BLOCKED" ]; then
  echo "================================================================="
  echo "BLOQUEADO PELO PRE-COMMIT HOOK: ARQUIVO PROTEGIDO DETECTADO!"
  echo "$BLOCKED"
  echo "Nunca envie o PDF do e-book, scripts internos ou assinatura ao GitHub."
  echo "================================================================="
  exit 1
fi
exit 0
```

---

## 3. Exclusões do Jekyll (`_config.yml`)

Garante que o GitHub Pages publique **somente** a landing page, CSS, sitemap e imagens públicas:

```yaml
title: "<BOOK_TITLE>"
lang: pt-BR

exclude:
  - README.md
  - .gitignore
  - .github/
  - scripts/
  - ebook/
  - "*.pdf"
  - "*.py"
  - "*.md"
  - imagens/assinatura-ceo.png
```

---

## 4. Proteção de Propriedade (`.github/CODEOWNERS`)

```text
# Exige aprovação explícita do proprietário em qualquer Pull Request
* @cyberexecutive
```

---

## 5. Entrada Raiz (`index.html`) + Propagação de UTMs

- Sempre criar `index.html` com as mesmas meta tags Open Graph/Twitter da `ebook.html`, `<link rel="canonical" href="https://cyberexecutive.github.io/<repo>/ebook.html" />` e redirecionamento imediato preservando UTMs:
  ```html
  <meta http-equiv="refresh" content="0; url=ebook.html" />
  <script>
    window.location.replace('ebook.html' + window.location.search + window.location.hash);
  </script>
  ```
- Na `ebook.html`, o script JS propaga `window.location.search` para todos os links `.js-checkout-link` que comecem com `http`.
- Quando `CHECKOUT_URL` for externo (`https://pay.cakto.com.br/...`), aplicar `target="_blank" rel="noopener"`.

---

## 6. Auditoria Pré-Push Obrigatória

Antes de executar qualquer `git push`:
1. Rodar `git status --short --untracked-files=all` e conferir que nenhum arquivo em `ebook/`, `*.pdf`, `scripts/` ou `assinatura-ceo.png` aparece.
2. Após commit, validar `git ls-tree -r --name-only HEAD` — a árvore pública deve conter **exclusivamente** landing page, CSS, `index.html`, `sitemap.xml`, `README.md` público, `_config.yml`, `.gitignore`, `.github/` e imagens públicas (selo, 4 prévias, OG e criativos 1:1).
3. Se o remoto já tiver commits do GitHub Actions (ex.: `jekyll-gh-pages.yml`), usar `git pull --rebase origin main` antes do push.
4. Lembrar o usuário na primeira publicação de ativar no painel do GitHub:
   - *Settings → Rules → New branch ruleset* (`Default branch`: **Restrict deletions** + **Block force pushes**).
   - *Settings → Collaborators*: confirmar zero terceiros com *Write/Admin*.
   - *Settings → Features*: desmarcar Wikis/Issues/Discussions se não utilizados.

