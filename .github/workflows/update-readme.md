---
on:
  workflow_dispatch:

permissions:
  contents: read

engine:
  id: copilot
  model: claude-haiku-5.5

timeout-minutes: 8

tools:
  edit:
  bash: ["ls", "cat", "grep", "find", "git log", "git diff"]

safe-outputs:
  create-pull-request:
    title-prefix: "[docs] "
    draft: true
    allowed-files:
      - README.md
    protected-files: allowed
---

# Aggiorna il README

Aggiorna `README.md` in modo che rispecchi il repository attuale.

Leggi solo, con un unico comando se possibile: `README.md`, `Makefile`,
`pyproject.toml`, `.env.example`, i file in `docker/` e in `app/`.

Regole:

- Modifica solo le sezioni obsolete o mancanti, non riscrivere il resto.
- Non eseguire il codice, i test o altri comandi non consentiti.
- Non leggere né citare `.env`.
- Mantieni lingua e stile attuali.
- Apri una pull request con un riassunto breve.