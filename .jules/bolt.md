## 2024-05-24 - Default formatting modifies generated files
**Learning:** Running `deno fmt` and `deno task check` will format auto-generated files like `deno.lock` and standard files like `README.md`.
**Action:** Always check `git status` after formatting/linting and use `git restore` to revert changes in any files unrelated to the optimization before committing.

## 2024-05-24 - Artifacts left in working directory
**Learning:** Shell commands that download files (e.g. `install.sh` for Deno) will be included in the git commit if left in the directory.
**Action:** Remove temporary scripts or artifacts explicitly, or perform temporary actions outside the source directory to maintain clean git status.
