## 2024-05-24 - LCP Image Optimization
**Learning:** The application's main logo is immediately visible above the fold and serves as the Largest Contentful Paint (LCP) element. We can use the `fetchPriority="high"` attribute to tell the browser to prioritize fetching this asset earlier in the page load cycle.
**Action:** Add `fetchPriority="high"` to images that are critical for LCP (like prominent logos) to improve load performance, but avoid doing so for images below the fold.
