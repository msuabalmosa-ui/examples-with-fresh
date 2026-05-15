## 2024-06-25 - LCP and Above-the-fold Image Optimization
**Learning:** Adding `loading="lazy"` to hero or above-the-fold images is a performance anti-pattern that delays Largest Contentful Paint (LCP). `fetchpriority="high"` should be used instead.
**Action:** Do not use `loading="lazy"` on above-the-fold images; use `fetchpriority="high"` along with `decoding="async"`.

## 2024-06-25 - Clean up Benchmark and Log Files
**Learning:** Generating benchmark testing binaries (like `bombardier`), setup scripts (`install.sh`), and massive server log files during testing will pollute the repository and fail code reviews.
**Action:** Always clean up non-source files generated during local performance testing before requesting a review or submitting a PR.
