# Install UIUX Studio

Download **[skill.zip](https://github.com/shivanjayb/uiux-studio/releases/latest/download/skill.zip)** from the latest release. It contains one `uiux-studio/` directory with `SKILL.md`, scripts, knowledge, templates and tests. Keep the folder intact: uploading only SKILL.md loses most of the knowledge and all executable helpers.

Python 3.10 or newer runs the helpers without pip packages, API keys or network requests. An AI host additionally needs access to the project and relevant execution/browser/agent tools for those activities. No installer can give a model tools its host doesn't support.

## Claude Code

From a cloned repository, run:

```bash
python3 tools/install_skill.py --host claude
```

This installs the folder at `~/.claude/skills/uiux-studio`. To limit installation to an existing project:

```bash
python3 tools/install_skill.py --host claude --scope project --project /path/to/app
```

That uses `/path/to/app/.claude/skills/uiux-studio`. You can instead copy the full skill folder there manually. Open/restart the appropriate Claude Code session and invoke:

```text
/uiux-studio test
/uiux-studio test accessibility usability
/uiux-studio research
/uiux-studio develop
/uiux-studio update Improve form error recovery
```

Give a real project path and a new output path outside it. These invocations use Claude Code's skill command; `/test uiux-studio` is only a natural-language convention in hosts that don't register it. Personal local skills don't automatically appear in unrelated cloud/Cowork sessions. [Official Claude Code instructions](https://code.claude.com/docs/en/skills).

## Claude's custom Skills interface

Where the account/workspace enables custom Skills:

1. Enable code execution/file creation as required by the workspace.
2. Open **Customize → Skills**, choose the custom-skill creation/upload action and upload the release `skill.zip`.
3. Enable the skill and supply the project files or environment it can actually access.
4. Ask: “Use UIUX Studio in test mode. Review accessibility and usability; record what you can verify and what you cannot.”

The ZIP itself doesn't give a hosted conversation access to your computer's app. For local files/browser work, use a suitable local host or provide accessible project files. Interfaces and organization policy can vary; consult [Anthropic's custom-Skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Codex

The current documented local locations use `.agents/skills`:

```bash
python3 tools/install_skill.py --host codex
```

This installs at `~/.agents/skills/uiux-studio`. For a project-local skill:

```bash
python3 tools/install_skill.py --host codex --scope project --project /path/to/app
```

This uses `/path/to/app/.agents/skills/uiux-studio`. In a session that loads that location:

```text
$uiux-studio test
$uiux-studio test accessibility usability
$uiux-studio update Improve the booking dialog
```

Use the host's skill selector/discovery, and start a fresh session if the new skill isn't listed. Legacy/custom setups may use a different configured location; use `--destination` with the exact folder only when your host expects it. [Official OpenAI skill documentation](https://learn.chatgpt.com/docs/build-skills).

## ChatGPT, a custom GPT, or another hosted assistant

Use the product's supported skill import/install interface when present. Standalone skills and plugin-distributed skills have different availability; this repository is a **portable skill folder**, not a published store plugin or a custom GPT automatically connected to your computer. [OpenAI's documentation](https://learn.chatgpt.com/docs/build-skills) distinguishes these surfaces.

If that interface isn't available, attach the complete release package and the relevant project files where attachments/code execution are supported. Give this instruction:

```text
Read uiux-studio/SKILL.md and the references required for test mode.
Review the supplied project's accessibility and usability.
Run the Python helper only if your environment can execute it.
Use actual subagents/browser tools only if available; otherwise do labeled sequential
source-review passes and record the missing evidence. Do not change project source.
```

A custom GPT's knowledge files can help retrieve guidance, but aren't equivalent to a local skill runtime or executable integration. A model API that receives only text can use the guidance; the application developer must provide tool/file execution for the CLI and orchestrated work. No provider-specific API integration is included.

## Other coding agents

Use the host's documented skill directory or explicitly provide the folder and the path to SKILL.md. A broadly portable prompt is:

```text
Use the UIUX Studio skill in /absolute/path/to/uiux-studio/SKILL.md.
The local app is /absolute/path/to/app. Use test mode, focusing on accessibility
and usability, and save results in /absolute/path/to/new-review outside the app.
Read the selected book procedures and distinguish static hypotheses from observed
runtime issues. Use supported agents/tools without inventing test results.
```

For broader local improvement, select full/update/develop explicitly and describe the intended goal. Preserve relevant project instructions and normal authorization boundaries. Don't configure unrelated services or deploy simply to install the skill.

## Installer behavior and custom locations

The installer copies only the skill folder. It never downloads/runs remote scripts, edits host config, installs dependencies, overwrites an existing installation or modifies an app's source. Preview first if useful:

```bash
python3 tools/install_skill.py --host claude --dry-run
python3 tools/install_skill.py --destination /path/to/skills/uiux-studio --dry-run
```

`--destination` is the **exact new skill directory**, not its parent. Don't combine it with `--host`/`--scope`/`--project`. If an installation already exists, review it, rename/move it as a backup, then rerun; automatic destructive updates are intentionally absent. Source symlinks and symlink destination paths are rejected. The installer doesn't migrate preferences or other host state.

Windows examples:

```powershell
py -3 tools/install_skill.py --host claude
py -3 tools/install_skill.py --host codex --scope project --project "C:\projects\app"
```

Using a ZIP rather than a clone? Extract it, then manually copy the `uiux-studio` folder into the host directory. The repository's installer is a convenience; it isn't required to run the skill's Python CLI.

## Check that it works

From the extracted folder's parent (or the cloned repository):

```bash
python3 uiux-studio/scripts/uiux.py --version
python3 uiux-studio/scripts/studio.py test /path/to/app --out /path/to/new-review
```

Expect JSON/Markdown source reports, checklists, selected book-method cards and specialist briefs. Helper success means preparation completed. The AI host must continue the workflow to perform supported reviews and update pending statuses. No participant or screen-reader outcomes should appear unless those checks actually happened.

For a source-only review, missing runtime evidence is an honest partial result. Full access to a running app, appropriate input/assistive methods and real participants is required for the corresponding claims. See the [full manual](../uiux-studio/README.md).

## Troubleshooting

| Symptom | What to check |
|---|---|
| Skill not listed | Correct host directory, complete folder, workspace policy and session discovery/restart |
| ZIP upload fails | Use release `skill.zip`, not GitHub's repository source ZIP; check host skill/code-execution support |
| Python command missing | Install Python 3.10+ using your normal setup; use `python3`, `python` or `py -3` as appropriate |
| Output folder rejected | Choose a new path outside the app and not its ancestor; don't reuse a previous output folder |
| No source files scanned | Supported extensions and exclusions; an empty directory is useful for development planning but not a completed audit |
| Agents/browser checks remain pending | The helper prepares assignments; host capabilities and actual execution are required |
| Instructor/book content unavailable | Consult the source/edition register; no access bypass or claimed complete book reading is provided |

Platform documentation links above were checked on 29 November 2026. Product UI, account policy and custom host locations can change.
