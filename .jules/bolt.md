## 2024-05-10 - Preact Signals in Deno Fresh

**Learning:** In Deno Fresh and Preact, components using signals directly in
text nodes (e.g. `<p>{props.count}</p>`) do not actually re-render the entire
component when the signal value changes. Only the specific text node is updated
in the DOM. Trying to add `memo()` or wrapping inline functions with
`useCallback` to prevent re-renders when a signal changes is an optimization
that surprisingly ISN'T needed, and doing so only adds unnecessary overhead.
**Action:** Trust Preact signals to perform targeted DOM updates. Do not
prematurely optimize island components with memoization techniques unless there
are expensive calculations completely unrelated to signal state changes.
