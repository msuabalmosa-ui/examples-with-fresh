## 2024-05-20 - Preact Signals Performance Insight

**Learning:** Components using signals directly in text nodes automatically
update the DOM without parent re-renders. Extracting inline event handlers or
adding useCallback in these components is an anti-pattern that adds unnecessary
memory overhead without performance benefits. **Action:** Do not extract inline
handlers or add useCallback for simple signal updates in components.
