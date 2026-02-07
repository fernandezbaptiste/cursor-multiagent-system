# Agents - Global Configuration

Specialized agents for development workflows. These agents are available globally for all projects.

## Available Agents

| Agent | File | Responsibility |
|-------|------|----------------|
| Backend Developer | `backend-developer.md` | Python (FastAPI, Django), Node.js, APIs, databases |
| Frontend Developer | `frontend-developer.md` | React, TypeScript, responsive design, accessibility |
| Code Reviewer | `code-reviewer.md` | Code quality, security, best practices review |
| Deploy Manager | `deploy-manager.md` | Deployments, infrastructure, Docker, backups |
| Notion Manager | `notion-manager.md` | Notion MCP operations, card management |
| Test Runner | `test-runner.md` | Test execution, coverage reports (pytest, Playwright) |
| Plan Lead | `plan-lead.md` | Spec-Driven planning (phases 0-6) |
| Git Workflow | `git-workflow.md` | Branch management, PRs, conventional commits |

## Agent Categories

### Development
- **backend-developer** - Backend APIs and databases
- **frontend-developer** - UI and frontend architecture

### Quality
- **code-reviewer** - Code review and quality assurance
- **test-runner** - Test execution and coverage

### Workflow
- **plan-lead** - Spec-Driven Development planning
- **git-workflow** - Git operations and PRs

### Operations
- **deploy-manager** - Deployments and infrastructure
- **notion-manager** - Notion MCP integration

## Usage

### Claude Code

Agents are automatically loaded. Use commands:
- `/review` - Invoke code-reviewer
- `/test` - Invoke test-runner
- `/commit` - Invoke git-workflow
- `/plan` - Invoke plan-lead

### Cursor

Agents are discovered from this folder. Mention the context to activate.

## Skills Reference

Each agent references skills in `~/.claude/skills/`:

- Backend: `skills/backend/` (fastapi, django, python, nodejs)
- Frontend: `skills/frontend/` (react, css)
- Infrastructure: `skills/infrastructure/` (docker, makefile, deployment)
- Workflow: `skills/workflow/` (spec-driven, commit, review, test)
- Integration: `skills/integration/` (notion)

## Customization

To add project-specific agents, create `.claude/agents/` or `.cursor/agents/` in your project root. Project agents take precedence over global agents.
