# Repository engineering defaults

- Read the repository README and relevant existing tests before editing.
- Reproduce the reported failure against the original code before changing it. Preserve the exact input values and types in the regression check, and confirm that the check distinguishes the original behavior from the fix.
- Preserve documented public contracts and existing working behavior unless the user requests a behavior change.
- Add targeted regression coverage. Do not remove or relax valid passing assertions merely to make a change pass.
- Use the project's documented test command; do not assume pytest or install dependencies when existing standard-library checks suffice.
- Inspect the final diff and verify the actual file contents. Report only checks actually executed, their results, and remaining uncertainty.
- Use the configured Gitea connection for forge operations. Keep code work in this selected checkout.
- For a code follow-up on the same PR, use its verified head and pull number with `gitea_publish_pr_update` when available. Check the returned PR and commit before reporting completion.
- Keep scratch probes inside the selected checkout and remove them before publishing. In the final report, give the submitted test total and the failures or errors observed on the original code. Count added regression cases separately only when verified against the diff.
- When changing a public interface, exercise the requested calling form and any form the contract says to reject. Run a representative existing caller against the changed interface.
