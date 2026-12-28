---
on:
  push:
    branches: [main, feat_registry]
    paths:
      - "app/**"
      - "docker/**"
      - "Makefile"
      - "pyproject.toml"
      - ".env.example"
  workflow_dispatch:

permissions:
  contents: read

engine: copilot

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

Confronta `README.md` con lo stato attuale del repository e correggi solo
ciò che è obsoleto o mancante.

Controlla in particolare:

- avvio con Docker e target del `Makefile`;
- file compose in `docker/`;
- variabili d'ambiente in `.env.example` (non leggere né citare `.env`);
- endpoint API in `app/`;
- requisiti in `pyproject.toml`.

Regole:

- Documenta solo ciò che puoi verificare nel codice.
- Mantieni lingua, stile e struttura del README attuale.
- Modifica soltanto `README.md`.
- Se ci sono differenze, apri una pull request spiegando cosa è cambiato.
- Se il README è già aggiornato, non aprire nessuna pull request.