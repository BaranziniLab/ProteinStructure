# Protein Structures

A Biorouter extension for RCSB PDB, AlphaFold DB and UniProt.

Read protein structure and sequence resources from RCSB PDB, AlphaFold DB and UniProt. Read only, no key needed.

Current version: **0.2.2**

This is a Biorouter extension (a `.brxt` bundle) built on the BRXT adapter kit
1.1.0. Install it from BAAM in Biorouter, or from a file:

```bash
biorouter extension install dist/proteinstructureagent.brxt
```

Releases: https://github.com/BaranziniLab/biorouter-protein-structure/releases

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

## Settings

| Variable | Required | Secret | Purpose |
| --- | --- | --- | --- |
| `PROTEIN_STRUCTURE_LOG_LEVEL` | no | no | Logging level |

## How it protects your credentials

- Each credential is attached only to requests for its own target's host. A full URL
  that names another host, a path starting with `//`, plain `http` and a redirect to
  another host are all refused, so a prompt that names a URL cannot move a key off
  the service it belongs to.
- Reads use `GET`, or `POST` on the routes declared as reads. Writes go through a
  separate tool that Biorouter asks you to approve every time, and only to declared
  routes.
- The extension never runs a local command. Use Biorouter's Developer shell for that.
- Credential values never appear in tool results, error messages or logs.

## Develop and release

```bash
uv sync
uv run python -m unittest discover -s tests -v   # contract tests and leak suite
uv run python scripts/build_brxt.py               # writes dist/proteinstructureagent.brxt and SHA256SUMS
uv run python scripts/version.py X.Y.Z            # moves every version string together
```

Push a tag `vX.Y.Z` equal to the manifest version to publish a release. The release
workflow refuses any other tag. Do not edit `src/proteinstructureagent/_kit/` or `tests/kit_testing/`:
they are vendored from the kit in the Biorouter repository
(`scripts/brxt-adapter-kit/`, documented in `docs/extensions/brxt-adapter-kit.md`).

## Provenance and credits

<!-- Generated from provenance.json by the Biorouter BRXT adapter kit. Do not edit by hand: scripts/build_brxt.py refuses a section that differs (PV17). -->

Made by the Baranzini Lab (Wanjun Gu, UCSF).

Original work of the Baranzini Lab.

### Sources

| Source | Version or commit | Licence | Credit and people | Use and what |
| --- | --- | --- | --- | --- |
| [FastMCP](https://github.com/PrefectHQ/fastmcp) | version 4.2.3 | Apache-2.0 | Prefect | installed as a dependency: Python dependency: the MCP server framework the adapter runs on |
| [HTTPX](https://github.com/encode/httpx) | version 0.28.1 | BSD-3-Clause | Encode OSS Ltd | installed as a dependency: Python dependency: the HTTP client the kit's safe_http sends every request with |
| [Pydantic](https://github.com/pydantic/pydantic) | version 2.13.4 | MIT | Pydantic Services Inc. and individual contributors | installed as a dependency: Python dependency: the schemas of the tools' arguments |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | version 2.3.0 | MIT | Anthropic, PBC | installed as a dependency: Python dependency: the MCP types (mcp.types) the kit's tools return and annotate; FastMCP installs it |

### Data and services

| Data or service | Kind | Provider | Terms | How it is used | Citation |
| --- | --- | --- | --- | --- | --- |
| [RCSB PDB Data API (data.rcsb.org/rest/v1)](https://data.rcsb.org/rest/v1) | service | RCSB Protein Data Bank | The wwPDB makes the data files in the PDB archive available under the CC0 1.0 Universal Public Domain Dedication, and RCSB PDB's programmatic APIs serve their data under the same licence unless it comes from an integrated external resource, whose provider's terms then apply; RCSB PDB encourages users to attribute the original authors of the structure data (https://www.rcsb.org/pages/policies and https://www.rcsb.org/pages/usage-policy, read 2026-11-29) | read at run time | H.M. Berman, J. Westbrook, Z. Feng, G. Gilliland, T.N. Bhat, H. Weissig, I.N. Shindyalov, P.E. Bourne. The Protein Data Bank. Nucleic Acids Research 28: 235-242 (2000). doi:10.1093/nar/28.1.235, with the URL RCSB.org (RCSB PDB's citation policy, https://www.rcsb.org/pages/policies, read 2026-11-29) |
| [RCSB Search API (search.rcsb.org/rcsbsearch/v2)](https://search.rcsb.org/rcsbsearch/v2) | service | RCSB Protein Data Bank | The wwPDB makes the data files in the PDB archive available under the CC0 1.0 Universal Public Domain Dedication, and RCSB PDB's programmatic APIs serve their data under the same licence unless it comes from an integrated external resource, whose provider's terms then apply; RCSB PDB encourages users to attribute the original authors of the structure data (https://www.rcsb.org/pages/policies and https://www.rcsb.org/pages/usage-policy, read 2026-11-29) | read at run time | H.M. Berman, J. Westbrook, Z. Feng, G. Gilliland, T.N. Bhat, H. Weissig, I.N. Shindyalov, P.E. Bourne. The Protein Data Bank. Nucleic Acids Research 28: 235-242 (2000). doi:10.1093/nar/28.1.235, with the URL RCSB.org (RCSB PDB's citation policy, https://www.rcsb.org/pages/policies, read 2026-11-29) |
| [AlphaFold DB API (alphafold.ebi.ac.uk/api)](https://alphafold.ebi.ac.uk/api) | service | EMBL-EBI and Google DeepMind | AlphaFold DB structural predictions are published for broad open use; terms: https://alphafold.ebi.ac.uk/faq (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [UniProt REST (rest.uniprot.org)](https://rest.uniprot.org) | service | UniProt Consortium | UniProt applies the Creative Commons Attribution 4.0 International (CC BY 4.0) licence to all copyrightable parts of its databases, makes no warranties about the data and notes that some of it may be covered by patents or other rights (https://www.uniprot.org/help/license, read 2026-11-29) | read at run time | The UniProt Consortium. UniProt: the Universal Protein Knowledgebase in 2025. Nucleic Acids Res. 53:D609–D617 (2025). doi:10.1093/nar/gkae1010 (UniProt's How to cite us, https://www.uniprot.org/help/publications, read 2026-11-29) |

### Contributors

- Wanjun Gu, Baranzini Lab, UCSF: author

The copyright lines and licences of the components above are in `NOTICE`.

Curated and organized by Wanjun Gu, Baranzini Lab, UCSF.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
