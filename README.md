# Campus Service Hub — SWE 325 Individual Starter

This public repository is the official starter code for the SWE 325 Campus Service Hub project. Every student completes the work individually in a fork. The repository includes a working baseline application, Docker configuration, and GitHub Actions examples so students can inspect, test, and extend a real delivery workflow.

## Assignment and links

- [Complete assignment document](SWE325-Campus-Service-Hub-Git-Docker-CICD-Project-Individual.docx)
- [Individual task catalog](TASK-CATALOG.md)
- [GitHub Actions](https://github.com/AmalChUm/campus-service-hub/actions)
- [CI workflow](.github/workflows/ci.yml)
- [CD workflow](.github/workflows/cd.yml)
- [Dockerfile](Dockerfile)
- [Docker ignore rules](.dockerignore)
- [Application](app.py)
- [Tests](tests/test_services.py)

The repository’s Issues tab is optional. Do not wait for a shared issue or claim work from another student. Record the task ID from `TASK-CATALOG.md` in an issue in your own fork, or in your report if Issues are disabled.

## Prerequisites

- A GitHub account with permission to fork repositories, create branches, and run GitHub Actions.
- Git installed and available in a terminal.
- Python 3.12 or a compatible recent Python version.
- Docker installed. On Windows, start Docker Desktop and wait until the engine reports that it is running before using `docker build` or `docker run`.
- Access to the Maizey workspace required by the assignment.

## Run locally

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python app.py
```

Then visit `http://localhost:5000/health` and `http://localhost:5000/services`.

## Run with Docker

```bash
docker build -t campus-service-hub:local .
docker run --rm --name campus-service -p 5000:5000 campus-service-hub:local
```

In another terminal:

```bash
curl --fail http://localhost:5000/health
curl --fail http://localhost:5000/services
```

If Windows reports an error such as `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`, open Docker Desktop, wait for the engine to finish starting, and retry. The host port is the first `5000`; the container port is the second `5000`.

## Baseline delivery configuration

The starter already contains a root-level `Dockerfile`, `.dockerignore`, and working `.github/workflows/ci.yml` and `.github/workflows/cd.yml` files. Students should inspect and explain these files. Do not recreate them merely to manufacture a commit. Select `CI-01`, `DOC-01`, or another task from the catalog if you need a delivery-focused contribution.

The CI workflow runs Python tests and a Docker smoke test on pushes, pull requests into `main`, and manual dispatches. The CD workflow publishes approved `main` images to GitHub Container Registry. Image names must be lowercase; the workflow derives the lowercase repository owner automatically.

The required instructor-image verification is:

```bash
docker pull ghcr.io/amalchum/campus-service-hub:latest
docker run --rm -p 5000:5000 ghcr.io/amalchum/campus-service-hub:latest
```

Student-owned GHCR publication is optional unless explicitly enabled by the course environment. A fork does not automatically have permission to publish to the instructor’s package namespace.

## Individual contribution workflow

1. Fork this repository into your own GitHub account.
2. Clone your fork and configure `origin` and `upstream`.
3. Choose one verified task from [`TASK-CATALOG.md`](TASK-CATALOG.md), or propose an equivalent task with explicit acceptance criteria.
4. Record the task ID in an issue in your own fork if Issues are enabled; otherwise record it in your report. No shared issue claiming is required.
5. Create a branch: `feature/<task-id>-<short-description>`.
6. Run the baseline tests before changing files.
7. Make one focused change and add or update tests or a reproducible verification checklist.
8. Bring the branch current before pushing:

```bash
git switch main
git fetch upstream
git pull --rebase upstream main
git switch feature/<task-id>-<short-description>
git rebase main
git push --force-with-lease -u origin HEAD
```

Use `--force-with-lease` only when a rebase changed the branch history. If you have not rebased after the previous push, a normal `git push` is sufficient.

9. Before opening a PR, run:

```bash
git status
git diff --stat main...HEAD
pytest -q
```

The diff must be non-empty and must implement the selected task. A branch with no commits or no changes cannot produce a comparison pull request; GitHub will report “There isn’t anything to compare.”

10. Open a pull request from your fork’s feature branch to the instructor repository’s `main` branch, explain the task and acceptance criteria, list tests/evidence, and do not merge your own PR.
11. Inspect the PR Checks tab. Use Maizey only with redacted, non-sensitive workflow information, and record the interaction in the experiment log.
12. Use Maizey to summarize any review feedback, decide what to accept, verify changes locally, update the same branch when appropriate, and post a concise verified response.

# Campus Service Hub – Project Evidence Checklist

Use this checklist to keep track of the evidence you collect throughout the Campus Service Hub project. Save screenshots, command outputs, test results, and explanations as you complete each session. Click a category below to jump to its detailed checklist.

## Master Evidence Checklist

| Category | Required Evidence |
|---|---|
| [1. Git & Repository Collaboration](#1-git--repository-collaboration) | Fork, clone, remotes, branches, commits, and pull requests |
| [2. Application Development & Testing](#2-application-development--testing) | Selected task, code changes, baseline tests, and final results |
| [3. Pull Request & Collaboration](#3-pull-request--collaboration) | PR checks, review feedback, branch updates, and merge-conflict practice |
| [4. Docker Configuration & Testing](#4-docker-configuration--testing) | Dockerfile, .dockerignore, image build, and container testing |
| [5. Continuous Integration (CI)](#5-continuous-integration-ci) | Workflow configuration, successful checks, and failure-and-repair evidence |
| [6. Continuous Delivery (CD)](#6-continuous-delivery-cd) | GHCR publication, image pulling, and container verification |
| [7. Maizey, Surveys & Final Report](#7-maizey-surveys--final-report) | AI interaction logs, surveys, project reflections, and final report |

---

## 1. Git & Repository Collaboration

Document how you created your personal repository, managed your branches, and submitted your individual contribution.

- [ ] Official starter repository URL.
- [ ] Personal fork URL.
- [ ] Successful repository clone.
- [ ] `git remote -v` output showing origin and upstream.
- [ ] Selected individual task ID and acceptance criteria.
- [ ] Feature branch name.
- [ ] Commit hash and commit message.
- [ ] Evidence of pushing your branch to your fork.
- [ ] Pull-request URL.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)

---

## 2. Application Development & Testing

Show what task you completed, what you changed in the application, and how you verified that your changes work correctly.

- [ ] Selected task and its acceptance criteria.
- [ ] Description of the changes you made.
- [ ] List of modified files.
- [ ] Baseline test command and results before making changes.
- [ ] Final test command and actual results.
- [ ] Tests showing that the new functionality works correctly.
- [ ] Application startup command.
- [ ] Successful application endpoint verification.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)

---

## 3. Pull Request & Collaboration

Document how you updated your pull request, reviewed automated checks, responded to feedback, and practiced resolving merge conflicts.

- [ ] Explanation of fork vs. clone, pull vs. fetch, and push vs. pull request.
- [ ] Explanation of local vs. remote branches and origin vs. upstream.
- [ ] Git commands used to update and synchronize your branch.
- [ ] Pull-request Checks tab evidence.
- [ ] Workflow names, job names, triggering events, and check results.
- [ ] Maizey-assisted review or troubleshooting interaction.
- [ ] Pull-request feedback and changes made in response.
- [ ] Updated branch history and passing checks.
- [ ] Merge-conflict practice and resolution evidence.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)

---

## 4. Docker Configuration & Testing

Show how you inspected the Docker configuration, built your image, ran your container, and tested the application endpoints.

- [ ] Dockerfile inspection, including FROM, WORKDIR, dependency installation, COPY, EXPOSE, and CMD.
- [ ] `.dockerignore` inspection and excluded files.
- [ ] Docker image build command and successful output.
- [ ] Image name and tag.
- [ ] Docker image listing.
- [ ] Container run command and port mapping.
- [ ] Successful `/health` response.
- [ ] Successful `/services` response.
- [ ] Container logs and stop evidence.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)

---

## 5. Continuous Integration (CI)

Explain how GitHub Actions automatically tests your application and Docker image, including an example of a failure and how you fixed it.

- [ ] `.github/workflows/ci.yml` inspection.
- [ ] Explanation of workflow triggers, jobs, runners, and steps.
- [ ] Successful application test job.
- [ ] Successful Docker build and smoke-test job.
- [ ] Evidence of a failed workflow.
- [ ] Failed job, step, and error message.
- [ ] Explanation of how the failure was diagnosed and repaired.
- [ ] Evidence of the successful workflow rerun.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)

---

## 6. Continuous Delivery (CD)

Document how the application image is published to GitHub Container Registry (GHCR) and how you verified that the published image runs successfully.

- [ ] `.github/workflows/cd.yml` inspection.
- [ ] Explanation of the approved-main publication process.
- [ ] Explanation of `GITHUB_TOKEN` authentication and `packages: write` permission.
- [ ] Published GHCR image name or instructor image used for verification.
- [ ] Successful Docker pull command.
- [ ] Successful execution of the published image.
- [ ] Successful `/health` response from the published image.
- [ ] Explanation of how a published image can run without cloning the source repository.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)

---

## 7. Maizey, Surveys & Final Report

Keep track of your AI interactions, required surveys, project reflections, and final submission materials.

### Maizey AI Interactions

- [ ] Maizey workspace URL and interaction dates.
- [ ] Prompts and useful AI responses.
- [ ] Suggestions accepted or rejected and reasons.
- [ ] Independent verification of AI suggestions.
- [ ] Maizey Interaction Log submissions.

### Required Surveys

- [ ] Pre-Task Survey completed before starting the project.
- [ ] Post-Task Survey completed after finishing the project.
- [ ] All required Interaction Logs submitted.

### Final Report & Reflection

- [ ] Repository and collaboration information.
- [ ] Application contribution and testing results.
- [ ] Docker configuration and verification evidence.
- [ ] CI and CD workflow evidence.
- [ ] Failure diagnosis and repair explanation.
- [ ] Answers to all required project reflection questions.
- [ ] AI-use statement.
- [ ] Required screenshots and supporting evidence.

[⬆ Back to Master Evidence Checklist](#master-evidence-checklist)
Do not commit secrets, access tokens, private keys, or private personal data.

## Maizey experiment forms

Complete the forms using the same participant code throughout the experiment:

- [Pre-Task Survey](https://docs.google.com/forms/d/e/1FAIpQLSdWZImoDXORRwDT-dKlMaPAKnalw7vpyxzE-E6gk6fK0LzEVg/viewform) — complete before starting the task.
- [Maizey Interaction Log](https://docs.google.com/forms/d/e/1FAIpQLSdHC2RZ9aZVcVenQJxNK8N-3euyvl9_cJYb7dP0P4ktlT_qOg/viewform) — submit one entry after each meaningful Maizey interaction; multiple submissions are expected.
- [Post-Task Survey](https://docs.google.com/forms/d/e/1FAIpQLSc3Ii1uSbJlYU-8Qqxf2FvwHPakrL0X6U5ylPeY-VjbIVaNkg/viewform) — complete after finishing the task and evidence.
