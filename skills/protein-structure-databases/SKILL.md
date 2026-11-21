---
name: protein-structure-databases
description: "How to call ProteinStructureAgent's tools to read structure and sequence records."
---

# Calling ProteinStructureAgent

This skill says how to call the ProteinStructureAgent extension's tools. For the method itself, use the BAAM skill `structural-biology`.

## Tools

- `proteinstructure_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `proteinstructure_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `rcsb` | `https://data.rcsb.org/rest/v1` | none | GET `/**` | none |
| `rcsb_search` | `https://search.rcsb.org/rcsbsearch/v2` | none | GET `/query`, POST `/query` | none |
| `alphafold` | `https://alphafold.ebi.ac.uk/api` | none | GET `/**` | none |
| `uniprot` | `https://rest.uniprot.org` | none | GET `/**` | none |

## Rules

- Call `proteinstructure_status` first. It shows which targets are configured and which
  settings are missing, without showing any value.
- Pass `path` relative to the target's base URL, for example `/core/entry/4HHB`. Put
  query values in `query`, not in the path.
- A full URL is accepted only on the target's own host. The extension refuses any
  other host, so do not try to reach other services through it.
- Never put a credential in a tool argument. The extension attaches it.
- This extension is read only: it has no write tool.
