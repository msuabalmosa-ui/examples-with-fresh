## 2024-05-17 - Preact Signals Performance Anti-pattern

**Learning:** The project uses Preact and `@preact/signals`. Components using
signals directly in text nodes automatically update the DOM without parent
re-renders. Extracting inline event handlers or adding `useCallback` in these
components is an anti-pattern. **Action:** Do not extract inline event handlers
or add `useCallback` in components using signals directly, as it adds
unnecessary memory overhead without performance benefits.
