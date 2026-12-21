# UIUX Studio

UIUX Studio is a portable skill for researching, reviewing and improving interfaces with a coding agent. It helps teams turn loosely defined design concerns into scoped review tasks, evidence and actionable findings.

**[Get the latest release](https://github.com/shivanjayb/uiux-studio/releases/latest)** · **[Installation guide](docs/INSTALLATION.md)** · **[Full manual](uiux-studio/README.md)**

## How it works

Choose a workflow mode and point it at the app to review. Local Python helpers prepare static audit reports, research materials and specialist briefs. The agent or reviewer uses those materials alongside source review, browser evidence and user research, depending on the task. The package supports review without an API key through its standalone helpers.

## What you get

- Five modes: **full**, **test**, **research**, **develop**, **update**.
- Seven specialist review areas: accessibility, usability, visual consistency, interaction, performance, visualization and research.
- **120 mapped syllabus topics**, **61 detailed book-informed procedures**, and a **39-record source/access register**.
- A Python auditor with **15 static source rules**, JSON/Markdown reports and explicit confidence/coverage limits.
- Four survey types in JSON, Markdown and local HTML, plus interview/task guides and lifecycle checklists.
- A narrow, reviewed HTML fix with source hashes, path guards and rollback.
- Python 3.10+, standard library only; no API key or account required for the helpers.

## Choose your AI host

| Host | Install/use | Capability boundary |
|---|---|---|
| Claude Code | Install the folder in `.claude/skills` and run `/uiux-studio test` | Actual tools/permissions determine browser and multi-agent work. |
| Claude with custom Skills | Upload the release **skill.zip** through its Skills interface | Code execution must be enabled; provide the project files available to that session. |
| Codex | Install in `.agents/skills` and mention `$uiux-studio` | Source/browser/agent access depends on the environment. |
| ChatGPT / a custom GPT | Use its supported skill mechanism if available, or attach the package/project and ask it to read `SKILL.md` | An instruction or knowledge upload alone doesn't grant local files, shell, browser or subagents. |
| Other AI agents | Give the complete folder and instruct the agent to follow `SKILL.md` | Without tools, it provides guidance; run the Python tools yourself for executable outputs. |
| No AI agent | Run the CLI directly | Produces source reports, research materials and review assignments; it doesn't run an LLM. |

See [installation](docs/INSTALLATION.md) for platform-specific steps, PowerShell examples and current official documentation links. We don't claim every AI product exposes the same skill or command interface.

## Quick start with a coding agent

Clone this repository, then install for one host:

```bash
git clone https://github.com/shivanjayb/uiux-studio.git
cd uiux-studio

# Choose one. Existing installations are never overwritten.
python3 tools/install_skill.py --host claude
python3 tools/install_skill.py --host codex
```

Start a new host session if needed. Open the app project and give its path, output path and goal:

```text
Claude Code: /uiux-studio test accessibility usability
Codex:       $uiux-studio test accessibility usability
Other agent: Read uiux-studio/SKILL.md and run test mode on this project.
```

A bare skill invocation selects the full workflow. Test mode preserves source. Full/develop/update modes guide scoped local changes and verification. The [manual](uiux-studio/README.md) explains modes, source guards and outputs.

## Run without an AI

From this repository root, replace the paths with real local paths. Use a new output folder outside the project:

```bash
python3 uiux-studio/scripts/studio.py test /path/to/app --out /path/to/new-review
python3 uiux-studio/scripts/studio.py full /path/to/app --out /path/to/new-full-review
python3 uiux-studio/scripts/uiux.py surveys --out /path/to/new-surveys
```

On Windows, use `py -3` (or your Python 3 command) and quote paths, for example:

```powershell
py -3 uiux-studio/scripts/studio.py test "C:\projects\my-app" --out "C:\reviews\my-app-01"
```

**The helpers prepare work; the host AI executes the broader workflow.** Generated specialist briefs and method cards start pending. They do not pretend to have launched agents, tested a browser or interviewed participants. Actual usability studies require real people; accessibility/performance results require the corresponding tools and evidence.

## Knowledge and honest limits

The knowledge covers human cognition, design principles, consistency, research methods, psychological laws, task/dialogue models, controls, timing, evaluation, visualization and professional practice. Read the [topic matrix](uiux-studio/references/syllabus-coverage.md), [procedure library](uiux-studio/references/reading-procedures/index.md), and [source/edition register](uiux-studio/references/book-research-sources.md).

Public author/publisher material was reviewed for all seven reading entries. Complete prescribed book texts were not fully available; later-edition supplements and restricted resources are labeled. The package contains original applied guidance, not book PDFs or an exhaustive reproduction of seven books.

A static scan cannot guarantee accessibility, usability, legal conformance or universal fixes. The automatic Python fix only adds `noopener` to eligible literal HTML links after preview/review and validation. General UI changes require contextual agent/engineering work and retesting. Survey HTML files are previews with optional controls, not a hosted submission/storage service.

## Verify your download

Download `skill.zip` and `SHA256SUMS.txt` from the same [release](https://github.com/shivanjayb/uiux-studio/releases/latest). Verify the hash, then extract into a new directory:

```bash
sha256sum -c SHA256SUMS.txt
# macOS alternative: shasum -a 256 -c SHA256SUMS.txt
python3 uiux-studio/scripts/validate_package.py uiux-studio --zip /path/to/skill.zip
```

PowerShell: `Get-FileHash .\skill.zip -Algorithm SHA256`, then compare with `SHA256SUMS.txt`. GitHub's automatic “Source code” ZIP contains the repository, including installation tools; **use the release asset `skill.zip` for skill uploads**.

## Development and checks

```bash
python3 -m unittest discover -s uiux-studio/tests -v
python3 -m unittest discover -s tests -v
python3 uiux-studio/scripts/validate_package.py uiux-studio
python3 tools/build_release.py --out ../uiux-studio-release
```

The workflow checks Python 3.10 and 3.14 on Linux/macOS and runs Windows distribution-tool checks. Actual live AI-host/browser/assistive-technology integration is capability-dependent, not asserted by these unit tests. See [contributing](CONTRIBUTING.md) for scope and evidence expectations.

## License

Original code and original guidance are MIT-licensed. Third-party names, linked materials and supplied curriculum material retain their own rights; no book content or endorsement is licensed by this project. See [LICENSE](LICENSE) and [NOTICE](NOTICE.md).
