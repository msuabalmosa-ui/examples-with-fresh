## 2024-05-23 - Side effects of standard Deno commands
**Learning:** Running `deno fmt` can format unintended tracked files such as `README.md`.
**Action:** Always run `git status` after formatting to check for unintended modifications and revert them with `git restore` before committing.

## 2024-05-23 - LCP optimization on Fresh framework
**Learning:** The hero image in `routes/index.tsx` is an easy target for an LCP optimization by adding `fetchPriority="high"`.
**Action:** For similar single-page web applications with a prominent top image, apply this non-breaking LCP micro-optimization.
