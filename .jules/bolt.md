## 2024-07-08 - LCP Optimization Anti-Pattern
**Learning:** For images immediately visible 'above the fold' (such as the main application logo), adding `loading="lazy"` is a performance anti-pattern. Instead, prioritize these Largest Contentful Paint (LCP) elements by adding `fetchPriority="high"`.
**Action:** Add `fetchPriority="high"` to the LCP element and ensure inline JSX comments are used to document the performance optimization to prevent regressions.
