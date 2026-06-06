## 2024-05-18 - Prioritize LCP image loading

**Learning:** For images immediately visible above the fold, prioritize Largest
Contentful Paint (LCP) elements by adding `fetchPriority="high"`. Adding
`loading="lazy"` to such elements is a performance anti-pattern. **Action:**
When adding or auditing above-the-fold images, prefer `fetchPriority="high"`
over `loading="lazy"`.
