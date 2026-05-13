## 2024-05-13 - Fresh LCP Image Optimization
**Learning:** In Fresh, the standard way to optimize LCP images like logos without introducing new components is directly utilizing the standard `fetchPriority="high"` and `decoding="async"` attributes on the `<img>` tag to tell the browser to prioritize the download and async decode it off the main thread.
**Action:** Always verify critical LCP elements have appropriate fetch priorities and asynchronous decoding parameters.
