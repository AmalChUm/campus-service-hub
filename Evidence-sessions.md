## Fork
https://github.com/Msettlerak/campus-service-hub

## Git Remotes
```text
git remote -v
origin  https://github.com/Msettlerak/campus-service-hub (fetch)
origin  https://github.com/Msettlerak/campus-service-hub (push)
upstream  https://github.com/AmalChUm/campus-service-hub.git (fetch)
upstream  https://github.com/AmalChUm/campus-service-hub.git (push)
```

## Branch Name
feature/APP-02-service-hours

## Task ID
APP-02 — Service-hours endpoint

## Commit Hash
b70da6a

## Push Screenshot
![Feature branch push confirmation](image-1.png)

## Pull Request
https://github.com/AmalChUm/campus-service-hub/pull/40

## Tests Before the Change
```text
python -m pytest -q
....... [100%]
7 passed in 0.67s
```

## Tests After the Change
```text
python -m pytest -q
.......... [100%]
10 passed in 0.10s
```
## Session 2 — Update Command Output

```text
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> git fetch upstream
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> git pull --rebase upstream main
From https://github.com/AmalChUm/campus-service-hub
 * branch            main       -> FETCH_HEAD
Already up to date.
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> git switch feature/APP-2-service-hours
fatal: invalid reference: feature/APP-2-service-hours
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> git switch feature/APP-02-service-hours
Switched to branch 'feature/APP-02-service-hours'
Your branch is up to date with 'origin/feature/APP-02-service-hours'.
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> git rebase main
Current branch feature/APP-02-service-hours is up to date.
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub> python -m pytest -q
..........                                                       [100%]
10 passed in 0.11s
(.venv) PS C:\Users\msett\Workspace\Sft-Con\Final-Project\campus-service-hub>
```


### Initial Workflow Approval-Pending Status
![Initial workflow approval-pending status](image-2.png)
![Workflow aproval](image-3.png)

# Session 2 Evidence

## Pull Request
https://github.com/AmalChUm/campus-service-hub/pull/40

## Branch Update and History
Branch: feature/APP-02-service-hours

- Updated local main from upstream: Already up to date.
- Rebased the feature branch onto main: No changes required.
- Implementation commit: b70da6a
- No conflicts occurred and no force push was needed.

## Branch History Screenshot
![Updated branch history](image-5.png)

## Git Command Comparison
- Clone: Creates a new local copy of a remote repository and its history.
- Fetch: Downloads remote updates without integrating them into
  the current branch.
- Pull: Fetches remote updates and integrates them into the current
  branch using merge or rebase.
- Push: Sends local commits to a remote repository.

## Passing GitHub Checks
The PR reports “All checks have passed” with two successful checks.

![Pull Request checks](image-3.png)

- Workflow name: `Campus Service CI`
- Job names: `Run application tests`; `Build and run Docker image`
- Trigger event: `pull_request`
- Test command: `python -m pytest -q`
- Result: Two successful checks

### Application-Test Output
```text
.......... [100%]
10 passed in 0.19s
```

## Local Verification
```text
python -m pytest -q
.......... [100%]
10 passed in 0.11s
```

## Step 12 — Maizey Workflow Interpretation
- Prompt:   Explain my GitHub Actions workflow results. The workflow is
  "Campus Service CI" and has two jobs: "Run application tests"
  and "Build and run Docker image." The test log shows
  `python -m pytest -q` with 10 passed in 0.19s. The Docker
  services check returned JSON containing five services.
  The PR reports two successful checks. Explain what these
  results verify and what they do not verify.

- Response: Maizey directed me where I needed to go to find information, and confirmed the correct information. 

- Accepted/rejected suggestions: I initially viewed another PR’s log showing 9 passing tests. I excluded that result and checked PR #40’s application-test log, which showed 10 passed in 0.19s.

- Verification:   I compared the explanation with `.github/workflows/ci.yml`
  and the Checks logs for PR #40. The configuration defines
  the two jobs and uses `python -m pytest -q`. The application
  test log reports 10 passed in 0.19s. The Docker services
  step returned five service records, and the PR reports
  two successful checks.
  
  Actual trigger event: 'pull_request'
  
  Workflow-run URL:
   (https://github.com/AmalChUm/campus-service-hub/actions/runs/47260284178/workflow)

- Interaction-log submission: 12/4/2026 interaction 01

## Workflow Troubleshooting
The PR initially showed “1 workflow awaiting approval.”
After maintainer approval, the workflow ran and both checks passed.
No code change was needed to address the approval requirement.

No separate Maizey-assisted workflow troubleshooting was completed.

## Step 14 — Maizey Feedback Review
- Prompt: Submitted pull request results after approval.
- Response: The workflow was approved to run, and both checks passed. No reviewer comments or      approving code review were shown. No additional code changes were indicated by the available results.
- Decision: No additional code changes were needed based on the
  passing checks and absence of reviewer comments.
- Verification: The PR showed two passing checks, no conflicts,
  and no reviews. Local tests passed.
- Interaction-log submission: 12/4/2026 interaction 01

## Final Pull-Request Reply
Both automated checks passed, and GitHub reports no conflicts with the base branch. All 10 tests also passed locally using python -m pytest -q. No reviewer changes have been requested; awaiting maintainer review.


# Session 3 — Docker Validation Evidence


## Step 15 — Dockerfile Inspection

| Instruction | Purpose |
|---|---|
| `FROM python:3.12-slim` | Uses a small official Python 3.12 base image. |
| `ENV PYTHONDONTWRITEBYTECODE=1` | Prevents Python from writing bytecode cache files. |
| `ENV PYTHONUNBUFFERED=1` | Makes Python output appear promptly in container logs. |
| `WORKDIR /app` | Sets `/app` as the directory for subsequent instructions and the startup command. |
| `COPY requirements.txt .` | Copies dependency metadata into `/app`. |
| `RUN pip install --no-cache-dir -r requirements.txt` | Installs dependencies without retaining pip’s download cache. |
| `COPY app.py services.json ./` | Includes the application and its service data. |
| `EXPOSE 5000` | Documents the container’s application port; it does not publish the port to the host computer. |
| `CMD ["python", "app.py"]` | Starts the application with `python app.py`. |

Dependencies are copied and installed before application code, allowing
Docker to reuse the dependency layer when only application code changes.

**Inspection decision:** No Dockerfile changes were needed for APP-02.

## Step 16 — .dockerignore Inspection

The existing `.dockerignore` excludes:

- `.git` — Git repository history and metadata.
- `.github` — GitHub configuration and workflows.
- `.pytest_cache` and `__pycache__` — pytest and Python caches.
- `.venv` — the local virtual environment.
- `*.pyc`, `*.pyo`, and `*.pyd` — compiled Python files.
- `.env` and `secrets/` — listed local environment and secret files.

These exclusions keep unnecessary files and listed local secrets out
of the Docker build context.

**Inspection decision:** No missing exclusion requiring a change was
identified for APP-02.

## Docker smoke-test evidence

### Build and Container Startup
![Docker build, image listing, and container startup](image-6.png)

### Endpoint Checks and Cleanup
![Endpoint responses, container logs, and cleanup](image-7.png)

## Docker Build, Run, and Cleanup Summary

- Image: `campus-service-hub:local`
- Image ID: `39062f02ea4e`
- Build: Completed successfully.
- Port mapping: `-p 5000:5000` maps host port 5000
  to container port 5000.
- `/health`: Returned `{"status":"ok"}`.
- `/services`: Returned five service records.
- `/services/library/hours`: Returned the library's
  `id`, `name`, and `hours`.
- Container logs: Recorded HTTP 200 for all three requests.
- Cleanup: `docker stop campus-service` succeeded.
  The container was automatically removed because it used `--rm`.
- Initial troubleshooting: Docker's Linux engine was initially
  unavailable. Once the engine was reachable, the build succeeded.

## Inspected Configuration Files
- [Dockerfile](Dockerfile)
- [.dockerignore](.dockerignore)

Both files were inspected and left unchanged because APP-02
did not require Docker configuration changes.

## Session 4 CI/CD

## Step 21 — CI Workflow Inspection

Configuration: [ci.yml](.github/workflows/ci.yml)

- Workflow: `Campus Service CI`
- Events: Pushes to all branches, pull requests targeting `main`,
  and manual dispatch.
- Jobs: `Run application tests` and `Build and run Docker image`.
- Runners: Both jobs use `ubuntu-latest`.
- Steps: Individual actions or shell commands within each job.
- `uses`: Executes reusable actions, such as `actions/checkout@v4`.
- `run`: Executes shell commands, such as `python -m pytest -q`.

No CI configuration change was required for APP-02.

## Step 22 — CI Verification

PR: https://github.com/AmalChUm/campus-service-hub/pull/40

Both application-test and Docker smoke-test checks passed.
Application tests: 10 passed in 0.19s.

See the passing-check evidence in Session 2.

## Step 23 — CD Workflow Inspection

Configuration: [cd.yml](.github/workflows/cd.yml)

- Workflow: `Campus Service CD`
- Triggers: Pushes to `main` and manual dispatch.
- Job: `Publish Docker image to GHCR`, running on `ubuntu-latest`.
- Authentication: Uses `github.actor` and `secrets.GITHUB_TOKEN`
  to log in to `ghcr.io`.
- Permissions: `contents: read` and `packages: write`.
- Lowercase naming: `${GITHUB_REPOSITORY_OWNER,,}` converts the
  owner to lowercase.
- Tags: Publishes `latest` and the triggering commit SHA.

The normal publication path is a push after approved changes are
merged into main. The workflow itself does not enforce review
approval or passing CI.

The required instructor-image verification path was used.
No student-owned image publication is claimed.

## Step 24 — Published Image Verification

### Published Image Pull and Health Evidence

```text
Status: Downloaded newer image for ghcr.io/amalchum/campus-service-hub:latest
```

```text
curl.exe --fail http://localhost:5000/health
{"status":"ok"}
```
### Published Image Startup and Health Check
![Published image startup and successful health check](image-11.png)

- Published image: `ghcr.io/amalchum/campus-service-hub:latest`
- Pull result: Downloaded successfully.
- Run command:
  `docker run --rm --name campus-release -p 5000:5000 ghcr.io/amalchum/campus-service-hub:latest`
- Port mapping: Host port 5000 → container port 5000.
- Health verification: Container logs recorded HTTP 200 for `/health`.
- Publication source: Instructor-owned GHCR image.

The published image can run without cloning the source repository
because it contains the application files and installed dependencies.
The receiving computer needs a compatible container runtime, such
as Docker, rather than a separate local Python project setup.

This verifies the instructor's published release; it does not establish
that my unmerged APP-02 contribution is included in that image.


## Step 25 — Controlled Failure and Repair

- Failure phase: Container startup/runtime, not image build.

### Failure

- Branch: `practice/ci-failure-repair`
- Failure commit: `d0144db`
- Trigger: `workflow_dispatch`
- Failed job: `Build and run Docker image`
- Failed step: `Wait for service`
- Temporary change: Replaced `CMD ["python", "app.py"]`
  with `CMD ["python", "missing.py"]`.

The image build did not execute CMD. The incorrect startup command
prevented the application from serving requests, and the health
check could not connect.

Recorded health-check error:

```text
curl: (7) Failed to connect to localhost port 5000 after 0 ms:
Could not connect to server
```

Failed job:
https://github.com/Msettlerak/campus-service-hub/actions/runs/47464683274/job/145498446250

![Failed Docker smoke-test run](image-8.png)

### Repair

- Restored `CMD ["python", "app.py"]`.
- Repair commit: `80f41e8`
- Local verification: `python -m pytest -q` — 10 passed in 0.63s.
- CI verification: Both jobs passed on the repaired run.

Repaired job:
https://github.com/Msettlerak/campus-service-hub/actions/runs/47467170146/job/145510612619

![Repaired CI run](image-9.png)
![Local tests after repair](image-10.png)

The broken change was not merged into the instructor repository.