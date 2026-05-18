## 2024-05-24 - Preact Signals Performance Anti-Pattern

**Learning:** In projects using Preact and `@preact/signals`, components that
use signals directly in text nodes automatically update the DOM without parent
re-renders. Extracting inline event handlers or adding `useCallback` in these
components is an anti-pattern. It adds unnecessary memory overhead without
providing any actual performance benefits. **Action:** When working with Preact
signals, avoid premature optimization like extracting inline event handlers into
separate functions or using `useCallback` just to avoid "creating new functions
on every render". Rely on the signal's granular updates instead.
