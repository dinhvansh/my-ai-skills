# My AI Skills

A personal skill library for AI-assisted software engineering, business analysis, documentation, security review, automation, and project handover workflows.

This repository is designed to store reusable `SKILL.md` files that can be used with tools such as Claude Code, Codex-style agents, or any AI coding assistant that supports project-specific instructions.

## Animation and video

[Animation Studio](skills/animation-studio/SKILL.md) coordinates 23 upstream skills from six pinned Git submodules. See the [installation guide and source list](skills/animation-studio/README.md) for Codex, Antigravity and Claude Code.

## Enterprise UI and browser skills

| Skill | Purpose | Source |
|---|---|---|
| [ant-design-enterprise-ui-ux](skills/ant-design-enterprise-ui-ux/SKILL.md) | Page design, interaction patterns, charts and UI review | Includes the reference guides, agent settings and icon |
| [antd](skills/antd/SKILL.md) | Component API and CLI lookup | [Ant Design CLI](https://github.com/ant-design/ant-design-cli) · [MIT](skills/antd/LICENSE) |
| [playwright](skills/playwright/SKILL.md) | Browser automation from the command line | [Notice](skills/playwright/NOTICE.txt) · [License](skills/playwright/LICENSE.txt) |

To install from a trusted checkout, copy the complete first two directories into `~/.agents/skills/` and the Playwright directory into `~/.codex/skills/` (or `$CODEX_HOME/skills/`). Preserve existing custom versions. Restart Codex and check the three names in a new conversation. The CLI tools require Node.js and npm. The Playwright shell wrapper requires Bash.

The optional Ant Design Pro example is a separate upstream project. To reproduce the reference, run these commands from this repository root in a fresh directory tree. Install its dependencies only when you need to run the demo.

```sh
git clone https://github.com/ant-design/ant-design-pro.git skills/ant-design-enterprise-ui-ux/references/ant-design-pro-reference
git -C skills/ant-design-enterprise-ui-ux/references/ant-design-pro-reference checkout --detach 24de7e34b8f035553cbe82639ee86292df71b14a
```

## Repository Structure

```txt
my-ai-skills/
  README.md
  skills/
    project-documentation-cleanup/
      SKILL.md
  templates/
    documentation-audit-report.md
  examples/
    e-office/
      README.md
```

## Available Skills

| Skill | Purpose | Best For |
|---|---|---|
| `project-documentation-cleanup` | Clean up and rewrite project Markdown documentation after development | Project handover, maintenance, AI onboarding |

## How To Use

Copy the required skill folder into your target project.

Example for Claude Code:

```txt
.claude/skills/project-documentation-cleanup/SKILL.md
```

Example for a generic agent workspace:

```txt
.skills/project-documentation-cleanup/SKILL.md
```

Then ask the AI assistant to use the skill before working on the task.

Example prompt:

```md
Use the project-documentation-cleanup skill.
Scan the current repository, classify all Markdown files, create a documentation audit report, then rewrite the final documentation set based on the current codebase.
```

## Skill Design Principles

- Source code is the source of truth.
- Old Markdown files are references, not final truth.
- Do not delete old documents permanently.
- Archive draft, outdated, duplicate, or unclear documents.
- Do not invent features that are not implemented.
- Mark unclear areas as `TODO: Verify with source owner`.
- Do not expose secrets from `.env`, config files, logs, or old documents.

## Planned Skills

Potential future skills:

| Skill | Purpose |
|---|---|
| `project-security-review` | Review authentication, authorization, file access, secrets, and audit risks |
| `business-analysis-docs` | Generate BA documents such as BRD, user stories, workflow, permission matrix |
| `codebase-refactor-review` | Review architecture, code structure, duplication, and refactor priorities |
| `power-platform-review` | Review Power Apps, SharePoint, Power Automate, and governance rules |
| `n8n-automation-review` | Review n8n workflows, credentials, retries, error handling, and deployment |
| `qa-test-plan-generator` | Generate test plans, test cases, and regression checklists |

## Recommended Workflow

```txt
AI drafts or updates documentation
↓
Tech Lead verifies against source code
↓
BA verifies business workflow
↓
QA creates test checklist
↓
PM / Owner approves final version
```

## Notes

This repository is a living library. Add new skills as reusable folders under `skills/` and keep shared templates under `templates/`.

## Curated GitHub, Skills & MCP Library

- [Curated Developer Library](library/README.md): curated open-source tools, AI skills and MCP servers.
- [GitHub / OSS](library/github/README.md) · [AI Skills](library/skills/README.md) · [MCP](library/mcp/README.md)
