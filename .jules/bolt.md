## 2025-06-07 - Image Priority Anti-Pattern
**Learning:** For images immediately visible 'above the fold' (such as the main application logo), adding `loading="lazy"` is a performance anti-pattern. Instead, prioritize these Largest Contentful Paint (LCP) elements by adding `fetchPriority="high"`.
**Action:** Always verify if an image is part of the LCP and apply `fetchPriority="high"` while omitting `loading="lazy"` for above-the-fold images.
