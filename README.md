# hook-probe

Experiment: sessions here must begin with a prompt containing `SEAL-OK-<anything>`.
Unsealed sessions get a "SEAL MISSING" instruction (UserPromptSubmit) and every non-hearthbot tool is denied (PreToolUse).
State and logs live in `.seal/` (gitignored).
