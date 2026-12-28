---
on:
  push:
    branches: [main, feat_registry]
    paths-ignore:
      - "README.md"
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

# Aggiorna il README in base al repository

Esplora l'intero repository e aggiorna `README.md` in modo che descriva
il progetto com'è oggi. Parti dal codice, non dal README attuale.

Il README deve spiegare:

- scopo del progetto e architettura;
- struttura delle cartelle;
- requisiti e installazione;
- avvio locale, con Docker e con il `Makefile`;
- configurazione (da `.env.example`);
- endpoint API, con esempi di utilizzo;
- test, se presenti.

Regole:

- Puoi riscrivere, aggiungere o rimuovere sezioni.
- Documenta solo ciò che puoi verificare nel codice.
- Non leggere né citare `.env`.
- Mantieni la lingua del README attuale.
- Modifica soltanto `README.md`.
- Apri una pull request che riassuma le modifiche.