# Patchwork

> **Fictional story and code.** Patchwork is the practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/). The company is real, the
> hackathon, the team and this code are invented. Some problems in this repository are deliberate:
> the course teaches how to set MegaLinter up to find them.

Patchwork gathers the open pull requests of all your repositories in one place and suggests who
should review each of them. It won the internal 48-hour hackathon.

## What is inside

- `api/`: the Python service that reads the pull requests and scores the reviewers
- `web/`: the TypeScript page that lists them
- `scripts/`: deployment and backup helpers
- `db/`: the database schema
- `config/`: the settings and the list of reviewers

### Run it

```bash
cd api && python -m patchwork.app octo/demo
```

The API will receive the repository name and return the suggested reviewers.

### Configuration

The secrets are read from environment variables. Never write them in a file of the repository.

- `PATCHWORK_API_KEY`: the key of the code host API, required to read the open pull requests
- `PATCHWORK_WEBHOOK_URL`: the webhook URL of the daily digest, with its credentials, set by the deployment

### Check your code before you commit

MegaLinter can check your code on your machine, in seconds and without Docker, each time you commit and push. CI runs the same checks, so you find the errors before it does.

You need [Node.js](https://nodejs.org/) and [uv](https://docs.astral.sh/uv/), plus Git Bash on Windows. To check the prerequisites:

```bash
npx mega-linter-runner@beta --doctor
```

Install the hooks once, from the root of the repository:

```bash
npx mega-linter-runner@beta --install-hooks pre-commit pre-push
```

- On `git commit`, the hook checks the files you commit.
- On `git push`, the hook checks the whole repository.
- The hooks **fix the files they can fix** (formatting, imports...) and **block the commit or the push** when an error is left. Read what changed, add it, and commit again.
- To skip a hook for one command, use `git commit --no-verify` or `git push --no-verify`. CI checks the pull request anyway.
- To remove the hooks: `npx mega-linter-runner@beta --uninstall-hooks`.

Some linters can run code of the repository (their configuration files, `PRE_COMMANDS`). The hooks skip them until you approve the repository. Read the files that the command lists, then approve in your own terminal:

```bash
npx mega-linter-runner@beta --approve-repo
```

The approval is asked again when one of those files changes. Approve only a repository whose contributors you trust.

The design notes are in the [hackathon wiki](https://github.com/oxsecurity/patchwork-hackathon-notes/wiki).
