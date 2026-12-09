# Learning Notes — 9 December 2026

## Project: STUDIO Website

### What I worked on
- Continued building and testing the STUDIO photography and print shop website.
- Worked on the shopping cart layout and corrected product image sizing.
- Tested the cart and mobile checkout experience.
- Tested paid and pending order retrieval.
- Tested rejection of invalid order references.
- Verified that the payment notification endpoint was reached and that an order could be stored as paid.

### Technical areas practised
- Astro project structure: pages, layouts, components and styles.
- Frontend CSS Grid layouts and responsive design.
- JavaScript API endpoints for order and payment workflows.
- Cloudflare Workers and D1 database operations.
- Reading application state and verifying stored order data.
- Testing application behaviour using real project endpoints.

### Testing and limitations
- Paid and pending order retrieval worked in testing.
- Invalid order references were rejected.
- The payment notification endpoint was reached during testing.
- A fully signed live payment notification replay was not completed.
- Cloudflare D1 rejected the attempted `PRAGMA integrity_check` because of a permission limitation.
- The security review identified areas requiring further attention, including application rate limiting, security headers, order lookup access and production/sandbox configuration.

### Remaining STUDIO launch work
- Run the Aikido security scan.
- Complete performance and SEO checks.
- Complete final production checks.
- Prepare the client handover.
- Document the maintenance plan.

## Git and GitHub lessons

### Working with a parent repository
- `git add -A` stages changes throughout the current repository, subject to ignore rules.
- A folder containing its own `.git` directory is a separate Git repository.
- Adding that folder to another repository can create an embedded-repository reference instead of adding its actual files.
- A nested repository reference does not automatically include the nested repository's source files when someone clones the parent repository.
- `git rm --cached` removes a staged reference from the index without deleting the working files.
- Preserve nested repository metadata before removing it when its history may still be needed.
- After preserving the nested `.git` directory outside the parent repository, the actual project files can be staged in the parent repository.

### Safe staging habits
- Inspect `git status` before committing.
- Inspect `git diff --cached --stat` and `git diff --cached --name-only`.
- Run `git diff --cached --check` before committing.
- Never commit secrets such as `.dev.vars`, `.env` files or private keys.
- Keep generated folders such as `node_modules`, `dist` and `.wrangler` out of Git.
- Use `.gitignore` rules to prevent accidental staging.

### Git workflow
1. Check the repository root, branch and remote.
2. Inspect changed files.
3. Check ignore rules and nested repositories.
4. Stage the intended files.
5. Review the staged changes.
6. Commit with a descriptive message.
7. Push to the correct remote branch.
8. Verify the repository status afterwards.

## Key lesson

A successful local build or test is not the same as a production-ready release. Evidence, security checks, deployment configuration and client handover all matter.
