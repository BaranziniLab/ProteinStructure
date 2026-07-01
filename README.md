# ProteinStructureAgent

MCP access to RCSB PDB, AlphaFold DB, UniProt, Foldseek-style metadata, and guarded local structure-analysis commands.

This repository is a BioRouter `.brxt` extension following the same root-manifest, Python-package, and bundled-skill convention used by `SPOKEAgent` and `UCSFOMOPAgent`.

## Tools

- `get_proteinstructureagent_status`: show configured environment, API targets, and local command availability without revealing secrets.
- `list_proteinstructureagent_api_targets`: list named external API bases.
- `call_proteinstructureagent_api`: call a guarded API endpoint; write-capable HTTP methods require `allow_mutation=true`.
- `plan_proteinstructureagent_command`: inspect whether a local command is allowlisted and what approval is needed.
- `run_proteinstructureagent_command`: run an allowlisted command without shell expansion after explicit `allow_execute=true` approval.
- `summarize_proteinstructureagent_resource`: summarize a JSON payload or export while preserving provenance fields.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `PROTEIN_STRUCTURE_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/proteinstructureagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/proteinstructureagent.brxt
```

## License

Apache-2.0. See `LICENSE`.
