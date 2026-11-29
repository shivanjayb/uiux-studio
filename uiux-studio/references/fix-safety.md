# Guarded automatic fixing

Only **BLANK_REL on eligible `.html/.htm` links** is implemented. It appends `noopener` to existing rel tokens or adds rel="noopener". It does not add noreferrer (which changes referrer behavior), rewrite link destinations, invent labels/alt text, alter styles, remove features or change framework components. This hardening can change intentional opener-based integration; review links that communicate with their opening window.

## Workflow

1. `fix PROJECT --out NEW_PLAN_DIR` is a dry run. It writes `fix-plan.json` and `fix.diff`; project source remains untouched.
2. Read the complete diff and inspect opener-dependent behavior. Confirm the project/root and exact files. Approval to run an audit alone is not permission to edit. Apply within the user's existing authorized change scope; ask only if that scope is missing.
3. `fix PROJECT --apply NEW_PLAN_DIR/fix-plan.json --out NEW_APPLY_DIR` reads the reviewed plan, recomputes the allowed transformation and validates original/replacement hashes and paths before project writes. Plans cannot authorize arbitrary replacement content.
4. The CLI saves `rollback.json` before editing and applies atomic replacement per file. If a runtime write fails it attempts to restore already-written files. This is not a database transaction: a process/power failure can interrupt a multi-file run. Keep version control/backups and avoid concurrent editors.
5. Re-audit and verify navigation and opener-dependent behavior, then run the project's relevant checks through the normal authorized workflow.
6. `restore PROJECT NEW_APPLY_DIR/rollback.json --out NEW_RESTORE_DIR` verifies project binding, paths, before/after hashes and the permitted transformation before restoring original bytes. If a changed file has been edited since the fix, the restore is refused; merge manually from version control or the saved source.

## Guards and boundaries

- Only unambiguous literal HTML start tags whose attributes have quoted static values are eligible. Duplicate attributes, entities, template syntax, boolean/unquoted attributes and self-closing links are declined. Existing rel tokens are preserved; rerunning the fixer adds nothing.
- Source parser offsets avoid editing apparent tags inside script blocks or HTML comments. This is a conservative parser, not a full browser HTML implementation. Malformed markup should be reviewed/repaired separately.
- Project-relative paths must remain inside the bound root. Symlink mutation paths, traversals, unsupported suffixes, duplicate paths, stale contents and altered replacement plans are rejected.
- All changes are validated before the first project write. Output directories must be new and outside the project (and not its ancestor); existing paths and symlink output paths are rejected to avoid overwriting source or reports.
- Saved rollback source has mode 0600. Reports and plans can contain source and paths; keep their parent directories private when necessary. The CLI makes no network calls and does not submit surveys.
- Concurrent hostile changes can race any local tool. This is not isolation against an attacker with simultaneous filesystem write access; run on a trusted, quiet checkout.
- Empty plans are valid and apply zero changes. Failures can leave an output directory containing diagnostic/rollback files; choose a new output directory for retries. Never repeatedly apply a stale plan.
