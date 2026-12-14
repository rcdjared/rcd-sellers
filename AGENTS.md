## Source of truth
- Blueprint: docs/blueprint/RCD_Sellers_Portal_Architecture_and_Requirements_Blueprint_v0.3.md
  (Draft v0.3). Follow its IDs (BR, FR, AC, DEC, T, R).
- Where the blueprint says PENDING, SAMPLE or CONFIG, do not invent policy.
  Make it a setting and record the assumption in docs/assumptions.md.
- Stack (ADR-001, proposed): Python, Django modular monolith, PostgreSQL,
  server-rendered templates with HTMX, Alpine.js for UI state only, Leaflet,
  installable PWA. No React, Vue or native app. Follow blueprint 3.3.2.
- Do not change the stack, hosting or any DEC decision without a new ADR
  and my explicit approval.