## 2024-05-16 - Preact Signals Render Optimization

**Learning:** Components using signals directly in text nodes (e.g.,
`<p>{count}</p>`) or attributes automatically update the DOM without causing the
parent component to re-render. This means attempting to "optimize" components
with signals by extracting inline event handlers or adding `useCallback` is an
anti-pattern. It adds memory overhead and code complexity without any actual
performance benefit since the component wasn't re-rendering anyway. **Action:**
Do not use `useCallback` or extract inline event handlers in Fresh/Preact
components when the state is managed via `@preact/signals`. Rely on signals'
granular DOM updates instead.
