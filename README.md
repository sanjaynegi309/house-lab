# House Lab
A FastAPI app serving plain HTML, CSS and JavaScript. The prices are fictional.

## First run
Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and open a terminal
in the extracted house-lab directory. Use uv 0.13.13 to match the classroom examples.
The first setup needs network access to download Python if missing and resolve packages.

```sh
uv python install 3.12
uv sync
uv run --locked uvicorn backend.main:app --reload
```

Open http://localhost:8000 and click Estimate price. For 1,000 square feet and two bedrooms
expect ₹54,00,000. Visit /health and /docs. Press Ctrl+C to stop the server.
The browser uses Clerk for sign-in and the API requires a valid Clerk session for
`POST /predict`. Set the Clerk publishable key and frontend URL in
`frontend/index.html`; set `CLERK_SECRET_KEY` and `APP_ORIGIN` in the server
environment. Keep the secret key out of Git and Docker images.

## What to commit
The first sync creates uv.lock and .venv. Commit pyproject.toml, .python-version
and uv.lock with the source. Leave .venv and .env out of Git.
On a new clone that already has uv.lock, use `uv sync --locked`.
There is no activation step. Run commands through `uv run --locked`.
Use `uv add PACKAGE` or `uv remove PACKAGE` to change dependencies and commit
the updated manifest and lockfile together.

## AWS sandbox deployment

Labs 18–21 target an authorized, disposable AWS sandbox in `ap-south-1`.
Terraform in `infra/` creates only the immutable ECR repository; it does not
create ECS, networking, HTTPS, IAM roles, or Clerk secrets. Keep the local
Terraform state available until cleanup. Never apply or destroy it against a
shared or production account.

After applying Terraform, add these **repository Actions variables** under
Settings → Secrets and variables → Actions → Variables:

| Variable | Value |
| --- | --- |
| `ECR_URI` | Terraform `repository_url` output, with no tag |
| `PUBLISH_ROLE` | ARN of the IAM role trusted for this repository's `main` branch and allowed to push to this ECR repository |
| `DEPLOY_ROLE` | ARN of a separate role trusted for this repository's `main` branch and allowed to describe the task definition, register a revision, update the dedicated service, and pass only its task and execution roles |
| `ECS_CLUSTER` | Existing dedicated Fargate cluster name |
| `ECS_SERVICE` | Existing service name |
| `TASK_FAMILY` | Existing task definition family |

Configure GitHub's OIDC provider (`token.actions.githubusercontent.com`,
audience `sts.amazonaws.com`) in IAM. Both role trust policies must restrict
the subject to `repo:sanjaynegi309/house-lab:ref:refs/heads/main`. Keep the
publisher and deployer permissions separate. The service must use rolling ECS
deployments, a container named `house`, port 8000, a working `/health` check,
and a reachable HTTPS endpoint. Put `CLERK_SECRET_KEY` in Secrets Manager and
reference it through the ECS task definition's secrets field; set `APP_ORIGIN`
to the exact hosted HTTPS origin. Do not put credentials in repository
variables, task-definition JSON, or source files.

On pull requests, CI validates and smoke-tests the image without AWS access.
On a push to `main`, image publication runs only after `PUBLISH_ROLE` and
`ECR_URI` are configured. Automatic rollout also requires all ECS variables and
`DEPLOY_ROLE`. Before enabling it, verify the IAM trust and permissions against
the dedicated sandbox. `Release house` can deploy a full published main commit
SHA by manual dispatch; it resolves the immutable ECR digest and updates the
service without rebuilding.

## Terraform commands

Run from the repository root, after confirming the AWS account:

```sh
aws sts get-caller-identity
terraform -chdir=infra init
terraform -chdir=infra fmt
terraform -chdir=infra validate
terraform -chdir=infra plan
```

Review the account, region, and one-repository plan before applying. Keep state
and saved plans private. For teardown, first disable publishing and rollout,
then inspect `terraform -chdir=infra plan -destroy` and remove only the
dedicated lab repository when no rollback image is needed.
