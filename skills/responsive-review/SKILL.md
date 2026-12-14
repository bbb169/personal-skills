---
name: responsive-review
description: Independently check a rendered UI for responsiveness and alignment with a Figma frame or approved design. Use for responsive review, 响应式审查, or 响应式验收.
---

# Responsive review

When delegation is available, start an independent reviewer. Give it the render or preview entry point, relevant source, design reference, and supported widths. Ask it to gather its own evidence and return a verdict. If delegation is unavailable, run the checks directly and report that limitation.

## Inspect the render

- Use the product's normal renderer. Compare the same UI state and logical scale at the design width, a narrower supported width, and a wider width. Probe either side of a relevant breakpoint. Record the actual component width when the host adds padding or caps the layout.
- Measure related edges from a common origin. Check padding, spacing, alignment, and control placement. Exercise representative long content, selections, and key interactions. Check intended horizontal scrolling separately from page overflow.
- For claims about an installed app, exercise the relevant interaction in that app and record the version and entry point. Report browser-rendered checks with the runtime they actually covered.

## Trace and report

- Trace material discrepancies through the rendered layout and authored components. Check alignment rules, shrink behavior, width caps, and offsets. Confirm whether positioning serves an intentional overlay or is forcing ordinary content into place.
- Report tested widths, reproducible issues, measured differences, and any runtime or state you could not inspect. After fixes, retest the affected states at the widths that exposed the problem. Record any check that uncovered a condition the first pass missed.
