# Learning Notes — 9 December 2026
## Project: STUDIO Website

### Work completed
- Continued developing the STUDIO photography and print shop website.
- Fixed product image sizing and shopping cart layout.
- Tested cart functionality and mobile checkout.
- Tested paid and pending order retrieval.
- Confirmed invalid order references are rejected.
- Verified that the payment notification endpoint was reached and an order could be stored as paid.

### Technical skills practised
- Astro pages, layouts, components and CSS.
- Responsive CSS Grid layouts.
- JavaScript API endpoints.
- Cloudflare Workers and D1.
- Payment and order workflow testing.
- Git repository management.

### Testing limitations
- A fully signed live payment notification replay remains outstanding.
- D1 rejected the attempted PRAGMA integrity_check because of a permission limitation.
- Security review identified further work around rate limiting, security headers, order lookup access and production/sandbox configuration.

### Remaining launch checklist
- Aikido security scan.
- Performance and SEO checks.
- Final production checks.
- Client handover.
- Maintenance plan.

## Git and GitHub lessons

### Nested repositories
- A folder containing its own .git directory is a separate Git repository.
- Adding it to a parent repository can stage a repository reference instead of its actual files.
- `git rm --cached` removes a staged reference without deleting the working files.
- Preserve nested repository history before removing its .git metadata.
- After resolving the nested repository, stage and review the actual project files.

### Safe Git workflow
1. Check the repository root, branch and remote.
2. Inspect changed files.
3. Check ignore rules and nested repositories.
4. Stage intended files.
5. Review staged files and the change summary.
6. Run `git diff --cached --check`.
7. Commit with a descriptive message.
8. Push to the correct remote branch.
9. Verify the final repository status.

### Security habits
- Never commit `.dev.vars`, `.env` files, credentials or private keys.
- Exclude generated folders such as `node_modules`, `dist` and `.wrangler`.
- Use `.gitignore` and inspect staged filenames before committing.

## Key lesson
A working website is not automatically production-ready. Testing evidence, security, deployment configuration and client handover are all part of delivering software.
