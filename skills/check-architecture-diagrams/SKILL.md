---
name: check-architecture-diagrams
description: Check or revise architecture diagrams against a proposed design or implementation when responsibilities, call direction or data ownership are unclear.
---

# Check architecture diagrams

1. Identify which state the reader needs. For a target design, derive the diagram from the agreed responsibilities. Keep legacy names and migration steps out unless requested. For current behavior, trace a real entry point through its calls and cite the relevant symbols. Mark unresolved edges.
2. Follow one concrete request. For each runtime arrow, identify who calls whom, what crosses the boundary and what comes back. Label boxes with what they do. Separate runtime calls from imports, generated bindings and shared type definitions using distinct views or a labeled legend.
3. Test every box against the example. A type definition can describe a result without storing it. A generated client can encode a request and make a remote call without owning business decisions. Draw a storage edge only when a component actually reads or writes data.
4. For each proposed layer, identify the decision, invariant or reuse it owns. If an adapter already performs a simple mapping, explain what a separate mapper would add before recommending one. Preserve agreed design choices and flag open decisions.
5. Cross-check diagrams, example payloads, directory trees and prose for stale names, contradictory arrows and missing responsibilities. Render the edited diagrams in the intended viewer when available. Check labels and arrow endpoints at reading size. State which checks were possible.
