---
name: protein-structure-databases
description: Use ProteinStructureAgent when working with protein structure resources data, APIs, local tools, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# ProteinStructureAgent Skill

Use this extension to retrieve structure metadata, verify identifiers, plan structure comparisons, and run local structure tools only with explicit approval.

## Operating rules

- Start with `get_proteinstructureagent_status` to confirm configured API targets, optional credentials, and command availability.
- Use `list_proteinstructureagent_api_targets` before constructing API paths.
- Prefer read-only `GET` API calls while exploring.
- Do not use mutation-capable API methods unless the user explicitly approves the exact platform, resource, and expected side effect.
- Use `plan_proteinstructureagent_command` before local or remote execution.
- Do not run `run_proteinstructureagent_command` unless the user has approved the exact command, arguments, working directory, and side effects.
- Preserve accession IDs, DOIs, PMIDs, PMCID, versions, timestamps, file paths, command lines, and URLs in final reports.
- Never print API tokens, passwords, bearer headers, cookies, SSH keys, or session secrets.
