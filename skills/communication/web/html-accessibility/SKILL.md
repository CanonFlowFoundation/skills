---
name: html-accessibility
description: "Author or review HTML semantics, forms, keyboard interaction, and accessibility evidence for web interfaces."
---

# HTML semantics and accessibility

Identify the document/application purpose, interaction states, supported browsers and accessibility target. Use semantic HTML controls, headings, landmarks and labels before adding ARIA. ARIA does not supply keyboard interaction or behavior by itself.

Give inputs persistent accessible names and connect instructions/errors to the relevant control. Preserve entered data and move focus intentionally after validation or modal interactions. Specify loading, empty, success and failure states; visual color alone must not carry status.

Check keyboard operation, visible focus, order, zoom/reflow, reduced motion, contrast and meaningful text alternatives. A disabled control and an unavailable operation need a usable explanation. Avoid announcing every background update through a live region.

Keep HTML/CSS input inert during static review. Do not execute supplied scripts or fetch embedded URLs merely to inspect markup. For browser testing use the requested application's trusted development context and actual authorization.

HTML5Assay provides bounded static observations over supplied HTML/CSS. `cantTell`, `untested` and Inconclusive are useful results, not missing green checkmarks. A passing static receipt does not establish complete WCAG conformance, screen-reader usability or server-header behavior.

Deliver the concrete change, static observations and relevant keyboard/browser/assistive-technology evidence separately. Use the project's design system; do not import CanonFlow branding or policy when the user asked for a general webpage. References: [WAI tutorials](https://www.w3.org/WAI/tutorials/), [ARIA authoring practices](https://www.w3.org/WAI/ARIA/apg/).
