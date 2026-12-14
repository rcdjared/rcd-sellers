# RCD Sellers Portal: Architecture and Requirements Blueprint

Draft v0.3 · 13 December 2026 · Completed edition of the planning baseline for management review. Nothing in this document is approved policy.

This is one working reference for management, architects, developers and IT. It builds on the consolidated documentation (BRN-DEC-002, v0.2), the current-state documentation (BIS, Reservation Application and NOAH UAT, v0.2), the Seller QR and buyer exclusivity brief, and the architecture discussions so far. Existing decision IDs (DEC, W, Q, C, R) are kept; new decisions start at DEC-30.

Version 0.2 completes the document. It adds the figures v0.1 promised, the modules that were missing from Part 4, decision packs, a data migration and cutover plan, a training and change plan, a risk register, requirements traceability, a glossary and a cross-check against the wireframe PDF. It also corrects inconsistencies found on review (Appendix B). Version 0.3 proposes the technology stack: Django, PostgreSQL, HTMX, Alpine.js and Leaflet, delivered as an installable PWA with no native apps (3.3 and ADR-001).

**Reading guide**

| Reader | Start with |
| --- | --- |
| Management and Sponsor | Parts 1, 2, 12 (summary), 14, 18, 20 |
| Sales Admin and Finance | Parts 2, 4, 5 (especially 5.11), 14, 16, 17 |
| Architects and developers | Parts 3 to 9, 19 |
| IT, security and DPO | Parts 3, 6, 7, 10, 15, 16, 18 |
| Designers | Parts 4, 11 and Appendix A |
| QA | Parts 4, 5, 13, 19 |

**Status labels used throughout**

| Label | Meaning |
| --- | --- |
| CONFIRMED | Stated by management in the Charter (DEC-01 to DEC-06) |
| REQUESTED | Asked for by the project lead, not yet approved by the Sponsor |
| PROPOSED | Recommended here, awaiting approval |
| CONFIG | A value that an administrator can change without a code release. Values marked SAMPLE are placeholders, not RCD policy |
| PENDING | Business decision needed from Management, Finance, Legal, Sales Admin, IT or the NOAH team |
| TECH | Needs architecture or developer validation, settled through an Architecture Decision Record (ADR) |

**Document map**

| Part | Content |
| --- | --- |
| 1 | Review of existing documentation: conflicts and gaps |
| 2 | Project overview, scope, business requirements, success measures, assumptions |
| 3 | System architecture, failure modes and API overview |
| 4 | Functional requirements by module (M1 to M15) |
| 5 | Seller attribution and exclusivity specification |
| 6 | NOAH ERP integration specification |
| 7 | Database design, data dictionary and retention skeleton |
| 8 | System workflows |
| 9 | Roles, permission matrix and separation of duties |
| 10 | Security, governance, compliance plan and threat register |
| 11 | UI/UX module and screen inventory, checked against the wireframe PDF |
| 12 | Software development roadmap, release gates and capacity check |
| 13 | Testing and quality assurance plan |
| 14 | Configuration, decision register and open-question carry-over |
| 15 | Deployment, operations and maintenance plan |
| 16 | Data migration and cutover plan |
| 17 | Training, adoption and change management |
| 18 | Risk register |
| 19 | Requirements traceability |
| 20 | Approvals and next steps |
| Appendices | A Glossary. B Review log (what v0.2 changed). C Revision history |

## Part 1. Review of existing documentation

### 1.1 What was reviewed

- Consolidated Sellers Portal documentation: Charter, decision register (DEC-01 to DEC-29), ownership rules, status model, user flows, screen specifications and wireframe inventory.
- Current-state documentation v0.2: the printed Buyer's Information Sheet, the Reservation Application, Brooky's five-step buyer email, the NOAH B0301 customer record (UAT) and the system landscape (Brooky and QuickBooks or SAP B1 live, NOAH in UAT).
- The new brief: seller QR codes, referral links, buyer attribution and exclusivity, buyer registration and OTP, payments, e-signatures and a full blueprint request.
- Industry benchmark answers to the open questions (generic, not RCD policy).

### 1.2 Conflicts between the new brief and the baseline

The baseline is kept unless there is a clear reason to change it. Each row shows how this blueprint handles the conflict. All handling is PROPOSED.

| ID | Conflict | Baseline | New brief | Proposed handling | Approval |
| --- | --- | --- | --- | --- | --- |
| N-01 | Buyer identity | DEC-05 (CONFIRMED): secure expiring link, no account. W-01 (OTP, status page) is TBD | Buyer registration, phone OTP login, buyer profile, document access | Keep DEC-05. Add a verified prospect (OTP-verified phone, no password) and optional OTP step-up on links. Full buyer accounts and a status page stay deferred | Sponsor, Sales Admin, DPO |
| N-02 | Entry point | Seller starts the reservation (S-09), email link goes to buyer | Buyer starts through a seller QR code or URL | Add a second entry: referral intake creates a prospect and an attribution; the seller then starts the reservation. Needs a Charter amendment, as C-03a did | Sponsor |
| N-03 | Who picks the unit | Sellers browse the read-only Inventory Map; buyers never choose units | Buyer browses projects and selects lots | Phase 1: buyers may view approved project information; the seller selects the unit. Buyer self-selection is a later enhancement | Sales Admin |
| N-04 | Seller view of buyers | Sellers must not see buyer personal details (Section 4.1, 8.6) | Referral dashboard and buyer progress tracking | Seller sees a limited, configurable set: masked name, stage, dates. No contact, ID or income details | DPO, Sales Admin |
| N-05 | Real-time inventory | C-03: real-time without double reservation cannot be guaranteed with CSV exchange; never label data Live | Real-time inventory updates | Near-real-time for portal-originated changes; NOAH-owned values show an as-of time | NOAH team |
| N-06 | Payments | C-06, DEC-22, W-03, W-16: payment ownership open, no payment status on reservation badges | GCash or other payment integrations, payment verification | Gateway integration is a later phase behind a payment adapter. Payment stays a separate track | Finance |
| N-07 | NOAH integration | DEC-16: Phase 1 CSV or Excel, direct integration evaluated in Phase 3. NOAH is in UAT | NOAH API preferred, import and export fallback | Build the adapter (DEC-17) for both. Ship the file exchange first. Use the API only after capability, contract and security are confirmed | NOAH team, IT |
| N-08 | Infrastructure and stack | DEC-06: undecided before a documented evaluation | Same | Preferred stack proposed in ADR-001 (3.3.3): Django, PostgreSQL, HTMX, Alpine.js, Leaflet. Hosting stays open (3.4). Nothing is locked until the ADRs are approved | IT, Sponsor |
| N-09 | PWA | DEC-04: PWA is evaluation only | Responsive web app | An installable PWA is the proposed delivery model, agreed in principle by the project lead. No native apps are planned. Sponsor to confirm by amending DEC-04 | Sponsor |
| N-10 | Customer master and duplicates | DEC-23: NOAH proposed owner, duplicate rule open | Portal-side duplicate detection and identity matching | Portal keeps prospect and draft records, warns on matches and never merges silently. Imports the NOAH customer ID once known | NOAH team, Sales Admin |
| N-11 | Attribution ownership | Not in the Section 6 ownership table. Commission data ownership is open | Buyer to seller attribution with history | Add Buyer attribution as a portal-owned operational entity. Whether it feeds commissions is PENDING | Finance, Sales Admin |
| N-12 | Lead screens | G-01: leads are in scope (DEC-20) but have no screens | QR intake creates referred buyers | The QR intake populates leads. G-01 moves into the MVP | Product Owner |
| N-13 | Signing | Current practice: print, wet-ink sign, upload. Legal view open | Electronic signatures on BIS, Termsheet and Reservation Agreement | Signing is configurable: e-signature with audit trail or wet-ink fallback. Needs Legal approval | Legal |
| N-14 | BIS form | B-03 treats the BIS as an uploaded document | Online BIS | eBIS is a structured, staged form that generates a PDF. See current-state document | Sales Admin |
| N-15 | Ownership model and reuse | Role of RCD LAND is internal and company-controlled (Section 2.2). BR-01: RCD owns the platform, data and source code | Ownership is leaning toward a hybrid arrangement that is still to be negotiated, and the platform may later be offered to other real estate developers. Neither is approved | Release 1 is built for RCD LAND only and keeps BR-01 as written. No multi-tenant build. Keep RCD-specific values (names, domains, policies, templates) in configuration, not code, so reuse stays possible. Settle code ownership, licensing and data ownership before any external use (DEC-47) | Sponsor, Legal |

### 1.3 Information still missing

- NOAH: API availability and contract, import templates, the unseen B0301 tabs, code tables, configured hold and expiry values (B08, B14), freeze date, go-live date.
- Brooky: export rights and contract end (Q-05, Q-13), configured approval workflow (Q-14), exportable referral or seller data.
- Volumes (Q-08): sellers, projects, lots, reservations per month, peak concurrency, document sizes.
- Retention periods (Q-10) and the DPO's view on prospect data collected through QR codes.
- Seller relationship: are sellers employees or independent agents or brokers? This affects privacy, dispute handling and commission links.
- Any existing informal rule on who owns a buyer today, and how disputes are settled.
- Map assets: source files, resolution, lot lists and who verifies boundaries (W-14).
- Team size and skills, budget, dates, and the Sponsor, Project Owner and Technical Lead (all TBD in the Charter).
- Hosting facility details: power backup, internet lines, public IP availability, who administers the servers.
- SMS and email providers, sender ID registration, and the approved payment channels.
- Which of QuickBooks and SAP B1 holds which records (customers, receipts, ledgers) until NOAH go-live, and who owns them (current-state question 15).

## Part 2. Project overview, scope and business requirements

### 2.1 Objectives

| ID | Objective | Status |
| --- | --- | --- |
| OBJ-01 | Eliminate dependency on Brooky | CONFIRMED |
| OBJ-02 | One integrated seller experience on mobile and desktop | CONFIRMED |
| OBJ-03 | Buyers complete reservations without an account | CONFIRMED |
| OBJ-04 | Controlled review and approval workflow with full history | CONFIRMED |
| OBJ-05 | NOAH ERP stays the single source of truth | CONFIRMED |
| OBJ-06 | Protect personal data under the Data Privacy Act (RA 10173) | CONFIRMED |
| OBJ-07 | Scalable, maintainable, cost-efficient platform | CONFIRMED |
| OBJ-08 | Fair, auditable seller attribution through QR codes and referral links | REQUESTED |

### 2.2 Baseline decisions

| Component | Direction | Status |
| --- | --- | --- |
| NOAH ERP | System of record (DEC-01) | CONFIRMED |
| Seller Portal | Replace (DEC-02) | CONFIRMED |
| Scope | Integrated platform (DEC-03) | CONFIRMED |
| Infrastructure and stack | Undecided until evaluated (DEC-06) | CONFIRMED as undecided |
| Role of RCD LAND | Internal, company-controlled | CONFIRMED |
| Approach | Phased implementation | CONFIRMED |
| Integration | NOAH API preferred, controlled import and export fallback | CONFIRMED as direction. No API access or customization is assumed |

### 2.3 Existing, proposed and future

| Layer | Contents |
| --- | --- |
| Existing system (live) | Brooky reservation and seller tools; printed BIS, signed and uploaded; QuickBooks and SAP B1 for accounting; cash paid on site. NOAH Seller Portal is unfinished. NOAH ERP is in UAT, not live |
| Proposed replacement | The portal: seller, buyer link flow and admin experiences, Inventory Map, eBIS, documents, review workflow, referral and attribution, CSV or Excel exchange, audit |
| Future enhancements | Direct NOAH API, online payments, e-signature if Legal approves, buyer status page or accounts, buyer self-service lot selection, assistant (W-11), GIS-grade maps, native wrapper, waiting list, Brooky ledger migration |

### 2.4 MVP and later releases (PROPOSED)

| Capability | MVP (Release 1) | Release 2 | Later |
| --- | --- | --- | --- |
| Login, roles, audit log, configuration console | Yes |  |  |
| Project, unit import and Inventory Map (image overlay) | Yes |  | GIS |
| Seller portal: projects, lots, computation viewer, reservations list | Yes |  |  |
| Seller QR, referral URL, prospect capture, attribution with one active owner | Yes |  |  |
| Exclusivity expiry job and admin extend, transfer, release | Yes |  |  |
| Dispute workflow and full attribution reports | Basic list | Full |  |
| Reservation workflow and secure buyer link | Yes |  |  |
| eBIS (staged), document upload and review | Yes |  |  |
| Admin queue, approve, return, reject, conflict check | Yes |  |  |
| CSV or Excel export and import with reconciliation | Yes |  |  |
| Computation engine | Viewer with approved template (DEC-24) | Versioned engine |  |
| E-signature | Only if Legal approves | Yes |  |
| Payment gateway (GCash and others) |  | Yes, if DEC-22 allows |  |
| Direct NOAH API |  |  | Phase 3 (DEC-16) |
| Buyer status page or accounts |  | Decide (W-01) |  |
| Brooky data migration | In-flight records, scope per DEC-28 |  | Historical |

### 2.5 Business requirements

| ID | Requirement |
| --- | --- |
| BR-01 | RCD owns and controls the platform, data and source code |
| BR-02 | A unit is never reserved twice by the portal; conflicts with other channels are detected before approval |
| BR-03 | Every buyer has a clear, auditable seller attribution that other sellers cannot overwrite during the exclusivity period |
| BR-04 | Every status change, approval, override and data export is recorded with who, when and why |
| BR-05 | Personal data is collected, stored and retained in line with the Data Privacy Act |
| BR-06 | Sellers and buyers can work fully on a mobile phone |
| BR-07 | Printing and rescanning of the BIS is no longer required |
| BR-08 | Approved reservations reach NOAH without retyping |
| BR-09 | Business policies (periods, fees, required fields and documents) are changed by administrators, not developers |
| BR-10 | Management can see seller performance and referral outcomes |
| BR-11 | Running cost stays modest and predictable |
| BR-12 | Brooky data that the business still needs is migrated or archived read-only, according to DEC-28, before Brooky is decommissioned |
| BR-13 | Buyers and sellers can still complete their core tasks, with clear messages, when NOAH, SMS or email is temporarily unavailable |

### 2.6 Benefits to present to management

Company-controlled data and process; no vendor dependency; one platform for seller, buyer and admin; less paper and retyping; fair seller attribution with an evidence trail; faster review through structured data; audit-ready history; policies that can change without redevelopment.

### 2.7 Success measures

Targets are SAMPLE placeholders. Baselines are measured from Brooky and current practice during Phase 0, because a target without a baseline cannot be judged.

| Measure | Linked to | SAMPLE target | Baseline source |
| --- | --- | --- | --- |
| Time from a seller starting a reservation to an admin decision | OBJ-04 | Median \[2 business days\] | Brooky history, Q-14 |
| Share of submissions returned for correction | OBJ-04 | Below \[20%\] | Brooky history |
| Approved reservations retyped into NOAH | BR-08 | Zero | Observation of current practice |
| Double reservations created by the portal | BR-02 | Zero | Not applicable |
| Reservations with a valid credited seller | BR-03 | 100% | Not applicable |
| Attribution disputes per 100 referred buyers | OBJ-08 | Tracked; target set after the pilot | None yet |
| Active sellers who log in each month, three months after go-live | R-10 | \[80%\] | Brooky seller activity |
| Printed BIS forms per month | BR-07 | Near zero | Sales Admin estimate |
| Availability in business hours | OBJ-07 | Per 3.7 | Not applicable |

### 2.8 Assumptions and constraints

**Assumptions** (each must be validated; if one is false the plan changes)

| ID | Assumption |
| --- | --- |
| AS-01 | NOAH stays the system of record, and its UAT structure is representative until the configuration freeze |
| AS-02 | Brooky stays available until decommissioning. Export rights are not yet confirmed (Q-05, Q-13) |
| AS-03 | Sellers have a smartphone with a camera and mobile data |
| AS-04 | Buyers have a mobile number that can receive SMS, and most have an email address |
| AS-05 | Finance supplies computation rules and test cases before Phase 6 |
| AS-06 | The in-house IT team, plus any added developers, can staff the plan. Staffing is not yet confirmed (DEC-51) |
| AS-07 | RCD can produce and distribute printed QR material to sellers |

**Constraints**

| ID | Constraint |
| --- | --- |
| CN-01 | The Data Privacy Act (RA 10173) and National Privacy Commission rules apply |
| CN-02 | No NOAH API access or customization is assumed to be approved |
| CN-03 | Charter decisions DEC-01 to DEC-06 stand unless the Sponsor amends them |
| CN-04 | Budget, dates and team are TBD in the Charter |
| CN-05 | No payment gateway, e-signature or buyer accounts in Release 1 unless the related decisions are made |
| CN-06 | Inventory is never labelled Live (C-03) |

### 2.9 Out of scope for Release 1

Online payment gateway; buyer accounts and status page; buyer self-selection of lots; GIS-grade mapping; direct NOAH API (unless approved under DEC-16); migration of Brooky equity, amortization and ledger history beyond what DEC-28 decides; commission calculation (DEC-33); waiting list (C-09); native mobile apps; assistant (unless DEC-27 says otherwise); multi-tenant or SaaS capability (3.8); integration with QuickBooks or SAP B1.
## Part 3. System architecture

This part is a TECH proposal for the ADR process (DEC-06). The stack decision is written up as ADR-001 in 3.3.3. Figure 1 shows the overall architecture. Figure 2 (attribution states) is in Part 5, Figure 3 (attribution data model) in Part 7, and Figures 4 to 6 (referral to reservation, reservation lifecycle, NOAH exchange) in Part 8.

### 3.1 Overall architecture

**Figure 1. Overall architecture (TECH proposal, ADR-001)**

```mermaid
flowchart TB
  subgraph Users
    SEL[Seller<br/>phone or desktop]
    BUY[Buyer<br/>secure link, no account]
    PRO[Prospect<br/>QR or referral URL]
    ADM[Admin, Finance, Auditor]
  end
  subgraph Browser[Browser: installable PWA]
    UI[Server-rendered pages<br/>HTMX for partial updates<br/>Alpine.js for small UI state<br/>Leaflet map<br/>service worker: static files only]
  end
  subgraph Edge
    RP[Reverse proxy, TLS, WAF or CDN]
  end
  subgraph Portal[Portal: Django modular monolith]
    WEB[Web layer<br/>HTML pages and fragments<br/>JSON for map and integration<br/>SSE status stream]
    MOD[Modules: identity, sellers and attribution,<br/>projects and inventory, map, reservations,<br/>buyers and BIS, documents, computation,<br/>notifications, integration, reporting,<br/>configuration, audit]
    JOB[Workers and scheduler<br/>expiry, outbox, imports, exports]
  end
  subgraph Data
    DB[(PostgreSQL<br/>portal data, audit log, job queue)]
    FS[(Encrypted private document storage<br/>S3-compatible interface)]
  end
  subgraph External
    NOAH[NOAH ERP<br/>system of record]
    SMS[SMS provider]
    MAIL[Email provider]
    PAY[Payment gateway<br/>later phase]
  end
  SEL --> UI
  BUY --> UI
  PRO --> UI
  ADM --> UI
  UI --> RP
  RP --> WEB
  WEB --> MOD
  MOD --> DB
  MOD --> FS
  JOB --> DB
  JOB --> FS
  JOB -- "file exchange now, API later" --> NOAH
  JOB --> SMS
  JOB --> MAIL
  JOB -. "adapter, Release 2" .-> PAY
  WEB -. "SSE: status events" .-> UI
```

The table lists each layer and the preferred approach.

| Layer | Responsibility | Preferred approach |
| --- | --- | --- |
| Frontend | Mobile-first, server-rendered pages for three experiences (seller, buyer link flow, admin) and the map. HTMX swaps partial pages, Alpine.js holds small interface state, Leaflet draws the map | Installable PWA: manifest plus a service worker that caches static files only. Not native. Offline use restricted for critical records (R-11) |
| Backend | Business logic, validation, workflows, HTML views, and a small JSON surface | Django modular monolith with clear module boundaries |
| Database | Single system of record for portal data | PostgreSQL |
| Authentication and authorization | Staff and sellers: password plus MFA; buyers: signed link token plus optional OTP | Role-based access control plus project scoping. Server-side sessions in HTTP-only cookies |
| API | Page interactions return HTML. A small, versioned JSON surface serves the map, the event stream and the NOAH integration endpoints | JSON under /api/v1 for those only, OpenAPI documented, idempotency keys, rate limiting. No separate frontend API |
| File and document storage | IDs, BIS PDFs, signed documents, project files | S3-compatible storage abstraction, encrypted, antivirus scan on upload, short-lived signed download links, never public |
| Notifications | Email and SMS, in-app | Outbox table processed by workers; templates managed in the configuration console; delivery log |
| Background jobs and scheduled tasks | Reservation and hold expiry, attribution expiry and reminders, imports and exports, report generation, retries | Queue with scheduler. A Postgres-backed queue avoids an extra service at launch |
| Real-time updates | Map status, queue counts, seller dashboards | Server-Sent Events carry small JSON events. The map restyles polygons from them and panels refresh through HTMX. Polling fallback and an as-of time (C-03). Served through an ASGI worker (3.3.2, rule 9) |
| Logging and monitoring | Operations visibility | Structured logs, metrics, health checks, alerts. A separate append-only audit log for business events |
| Integration layer | NOAH exchange | Adapter interface (DEC-17) with file exchange first and API later; outbox, idempotency, reconciliation |
| Deployment and infrastructure | Hosting, delivery pipeline, backups | Containers (web, worker, database) behind a reverse proxy with TLS. Proxy serves static files only. Documents never come from a public path. CI/CD, separate environments, tested off-site backups |

### 3.2 Application structure: modular monolith recommended

| Criterion | Modular monolith | Microservices | Hybrid |
| --- | --- | --- | --- |
| Development cost | Lowest | Highest | Medium |
| Operational complexity | Low: one deployable | High: many services, networking, tracing | Medium |
| Transactional safety (reservations, attribution) | Simple: one database transaction | Hard: distributed consistency | Mixed |
| Scalability | Scale app nodes horizontally; enough for the expected load | Fine-grained | Targeted |
| Fit for a small team | Strong | Weak | Fair |

**Recommendation (PROPOSED):** start as a modular monolith. Modules: identity and access, sellers and attribution, projects and inventory, map, reservations, buyers and BIS, documents, computation, payments, notifications, integration, reporting, configuration, audit.

**Boundary rules.** A module reaches another module's data only through its public interface. Cross-module reactions use internal events written through an outbox. This keeps a later split possible.

**Criteria for extracting a service.** A module needs independent scaling, a separate team or release cadence, or fault isolation. Likely first candidates: document processing, notification delivery, the NOAH integration worker.

### 3.3 Technology stack and options (TECH, proposed in ADR-001)

Evaluation criteria for the ADR matrix (weights TBD): team skills and hiring pool, security record, cost, maintainability, community and long-term support, fit with hosting choice, licence terms.

| Area | Preferred | Alternatives | Trade-offs and reasons |
| --- | --- | --- | --- |
| Frontend | Django templates with HTMX. Alpine.js for small interface state. Installable PWA | React or Vue single-page app on a Django API; Next.js. Anvil was reviewed and is not recommended as the main platform | The portal is forms, tables, drawers and status pages around one map. Server rendering gives one codebase, native Django sessions and CSRF protection, validation written once, and one deployable. The cost is a server round trip per interaction, so it must be tested on real phones and networks (R-28) |
| Backend | Python with Django | NestJS; Spring Boot; .NET; Laravel | Matches the in-house Python skills. Mature ORM, migrations, auth, forms and security defaults. Conditional unique constraints express one-active-attribution and one-active-reservation. The built-in Django admin is not the staff console (3.3.2, rule 2) |
| Database | PostgreSQL | MySQL or MariaDB; SQL Server | Partial unique indexes and transactional guarantees support one-active-attribution and one-active-reservation rules. JSONB suits configuration. PostGIS is available if GIS comes later |
| Authentication | Framework-native auth with TOTP MFA; signed link tokens and OTP for buyers | Keycloak; Auth0 or Cognito | Keycloak adds SSO and federation but another service to run. Per-user cloud pricing grows with buyers |
| File storage | S3-compatible interface over encrypted local storage at launch | SeaweedFS or Garage self-hosted; cloud object storage | Reports in 2026 say MinIO's free community edition was archived (verify current status), so avoid starting new work on it. The interface lets the store change without code changes |
| Hosting | See 3.4 |  |  |
| Maps and geospatial | Leaflet with an image overlay (simple pixel coordinate system) and lot polygons stored as GeoJSON. A Leaflet drawing plugin for the geometry editor (A-10) | OpenLayers; MapLibre; canvas libraries | Leaflet is light and well known and works the same with or without a frontend framework. OpenLayers and MapLibre are stronger if vector or GIS maps arrive. Check the licence and upkeep of the drawing plugin at the ADR |
| Notifications | Transactional email provider or company SMTP relay; SMS through a Philippine-capable aggregator behind an interface | Several providers (to evaluate, confirm sender ID rules and fees) | Provider is replaceable. OTP delivery reliability must be tested on local networks |
| E-signatures | Built-in audit-trailed signing (drawn signature, OTP consent, document hash, timestamp, IP) | Third-party e-signature service; wet-ink with upload | Built-in is cheaper and integrated. A third party may carry more legal comfort. Legal decides (DEC-37) |
| Background processing | Postgres-backed queue with scheduled jobs. Candidates: Procrastinate, or django-tasks with a database backend (verify maturity at the ADR) | Celery with Redis or Valkey; RabbitMQ | Fewer moving parts at launch. Move to Celery with Redis or Valkey when volume or features demand it |
| ERP integration | Adapter with CSV or Excel templates first; API client later | SFTP or shared folder drop; direct database access (not recommended) | Direct database access bypasses NOAH rules and is fragile during migration |
| Observability | Structured logs, metrics and alerts with open-source tools | Hosted monitoring | Keep audit logs inside the portal database regardless of tooling |

#### 3.3.1 PWA design

An installable web app, not a native app. The aim is a home-screen icon, a fast shell and a clear offline message, not offline work.

| Item | Design |
| --- | --- |
| Manifest | Name, icons, colours, standalone display. Start URL is the seller home |
| Service worker | Pre-caches static files (CSS, JavaScript, fonts, icons, the offline page) and the map image tiles. HTML pages and HTMX fragments are network-first and are never cached by the worker |
| Offline behaviour | Show a clear offline notice and keep drafts only where the server has already saved them. No offline submission, approval or attribution change (R-11) |
| Updates | New versions take effect on the next launch, with a visible refresh prompt. A schema or API change never depends on every phone updating at once |
| Privacy | No personal data, buyer pages or documents in any browser cache. Sensitive pages are served with no-store |
| Platforms | Test installed and in-browser on Android Chrome and iOS Safari, because their behaviour differs. Web push is optional and not needed for Release 1, since SMS and email already carry notices |
| HTTPS | Required for service workers |

#### 3.3.2 Rules for the HTMX, Alpine.js and Leaflet stack

These rules keep the simple stack safe and are tested in Part 13.

1. **One permission check for pages and fragments.** Every fragment endpoint (for example the unit drawer) uses the same project-scoping and role check as the full page, through a shared mixin or decorator with default deny. A missing check lets a user change an ID in the URL and read someone else's data (T-14).
2. **Build the staff console as normal views.** Django's built-in admin is not exposed to sellers or used as the admin console. If it is enabled at all, it is for technical staff only, behind a network limit and MFA.
3. **The server is the single source of truth.** Computation, status, permissions and eligibility are calculated on the server. An amortization preview calls the server with a short debounce. Alpine.js holds interface state only, such as menus, layer toggles and image previews.
4. **Keep the map out of swapped regions.** The Leaflet container is never inside an HTMX swap target. Only drawers and panels are swapped, and boosted navigation is not used on map pages. A tap on a lot calls HTMX to load the drawer.
5. **One template per piece.** A fragment returns the same partial that the full page includes, so the two cannot drift.
6. **CSRF on every request.** HTMX sends the CSRF token in a header on every non-GET request. Idempotency keys cover submissions, uploads and exports.
7. **Errors and expired sessions.** Configure HTMX so that error responses show a visible message rather than failing silently. An expired session returns a redirect to sign-in for the whole page, never a sign-in form inside a drawer.
8. **Browser history and sensitive pages.** HTMX can store page snapshots in the browser for the back button. Turn this off on buyer, document and personal-data pages.
9. **Event stream.** Server-Sent Events hold a connection open. Serve them through an ASGI worker or a small separate process, set connection limits, and feed events from the outbox or Postgres notifications. Do not push HTML into the map. Send small JSON events and let the map restyle its polygons.
10. **Security headers.** Use a content security policy without inline scripts. Alpine.js has a build for this. Serve HTMX, Alpine.js and Leaflet from the portal's own domain, pinned to exact versions, with integrity checks (T-13).
11. **Accessibility after a swap.** Swapped regions announce changes to screen readers and keep keyboard focus in a sensible place (13.4).
12. **Performance budget.** SAMPLE: first seller page under 300 KB transferred and fragments under 50 KB, tested on a mid-range Android phone over a weak mobile connection.

#### 3.3.3 ADR-001: Application stack

| Field | Content |
| --- | --- |
| Status | PROPOSED. Agreed in principle by the project lead on 13 December 2026. Approval by the Sponsor and IT lead pending |
| Context | In-house Python team, one main interactive element (the map), many forms and tables, strict security and audit needs, small team, modest cost target (BR-11), no native app planned |
| Decision | Django modular monolith, PostgreSQL, server-rendered pages with HTMX and Alpine.js, Leaflet for the map, installable PWA, Postgres-backed job queue, S3-compatible private document storage |
| Options considered | React or Vue SPA with a Django API; Next.js; NestJS or Spring Boot back ends; Laravel |
| Consequences (positive) | One codebase and language. Native sessions and CSRF. Validation written once. One deployable. Faster to learn and maintain for a small team. Less duplicated code between server and browser |
| Consequences (negative) | A server round trip for each interaction. Fewer ready-made front-end components. Rich editing (the geometry editor) leans on Leaflet plugins. The team must follow the rules in 3.3.2 |
| Revisit if | A native app or heavy offline capture becomes a requirement. The mobile spike fails the performance budget. A screen needs rich client-side editing that plugins cannot meet. The team cannot support the stack |
| Fallback | Keep the service layer separate from the views so a JSON API (DRF or Django Ninja) can be added later for a new client or the NOAH API (DEC-16) without a rewrite |

### 3.4 Infrastructure and hosting options (PENDING, DEC-06)

| Option | Description | Strengths | Risks |
| --- | --- | --- | --- |
| A. On-prem VMs | App and database on RCD VMs, public access through A-records and a reverse proxy | Full control, lowest recurring cost | Power and internet reliability, patching and backup burden, public exposure |
| B. Hybrid (preferred if the facility qualifies) | App and database on-prem; CDN and firewall, off-site backups, email and SMS in the cloud | Control with resilience, small monthly cost | Needs a qualified server room and a second internet line |
| C. Cloud | App and managed database in a cloud region | Resilient, less operations work | Recurring cost, cross-border transfer paperwork. A managed PostgreSQL node is roughly US$47 to 68 a month in third-party estimates; verify current pricing |

Do not run the app on-prem and the database in the cloud: every query would cross the internet. Cross-border transfer is not prohibited by the Data Privacy Act but RCD stays accountable, so the DPO should cover it in the Privacy Impact Assessment.

### 3.5 Real-time inventory without false promises

- Three kinds of status change reach a unit: portal-originated (instant), NOAH-imported (as of the import), admin-set (instant, audited).
- Portal changes are pushed to open screens through Server-Sent Events. NOAH values display an as-of time. The label Live is never used (C-03).
- Double reservation inside the portal is prevented by the database: a unique partial index allows only one active reservation per unit, and approval runs in a single transaction with a re-check.
- Conflicts with other channels are caught by the admin conflict check and at import (Option B, DEC-21).

### 3.6 Interactive map design

| Concern | Design |
| --- | --- |
| Source | PNG images are treated as flat rasters with no GIS layers (W-14). Each upload becomes a versioned map asset with width, height and checksum |
| Lot geometry | An administrator tool draws a polygon over each lot on the image. Polygons are stored in image pixel coordinates as GeoJSON, linked to the unit, versioned and approved by a named verifier |
| Rendering | Leaflet image overlay with vector polygons, labels shown only at higher zoom, status colours with text and icon patterns. Large images are cut into tiles |
| Interaction | Pan, pinch zoom, fit, reset, fullscreen, search by block and lot, filter by status, select a lot to open details, computation and downloads |
| Status source | Unit status from inventory with an as-of time. Polygons carry no status |
| Extensibility | Optional calibration with three or more control points maps pixels to real coordinates, so polygons can later move to PostGIS. Map assets can be raster, GeoJSON or vector |
| Disclaimer | Lot shapes show as illustrative until the verifier signs them off |

### 3.7 Non-functional targets (CONFIG, SAMPLE values)

| Area | SAMPLE target |
| --- | --- |
| Availability | 99.5% monthly during business hours |
| Page response (95th percentile) | Under 2 seconds on a mid-range phone over 4G |
| Map first render | Under 3 seconds for a project with about 500 lots |
| Recovery point and time (RPO, RTO) | 15 minutes and 4 hours |
| Concurrent users | To be set from Q-08 volumes |
| Upload size | 10 MB per file; JPG, PNG, PDF |
| Browser support | Current and previous major versions of Chrome, Safari, Edge, Firefox; Android and iOS |
| Payload and latency | Per rule 12 in 3.3.2: first seller page and fragment size budgets, tested on a mid-range phone over a weak connection (SAMPLE, set after the mobile spike) |
| Accessibility | Target WCAG 2.2 level AA for buyer and seller screens (PROPOSED, DEC-48). Status is never shown by colour alone. Keyboard and screen-reader support on admin screens |
| Language | English in Release 1. Text lives in translation files so Filipino can be added without code changes (DEC-48) |
| Time and currency | Times stored in UTC and shown in Asia/Manila. Amounts in Philippine pesos, decimal with two places |
| Data volume | Sizing placeholders until Q-08 is answered: sellers, projects, lots, reservations per month, peak concurrent users, documents per reservation, average document size |
| Log retention | Application logs for \[SAMPLE 90 days\]. Audit log follows the retention schedule (DEC-43) and is never shorter than the longest related business record |

### 3.8 Ownership, licensing and reuse readiness

Ownership is leaning toward a hybrid arrangement that is still to be negotiated, and reuse by other developers is only a possibility (N-15). Release 1 stays a single-organisation system. These choices keep the door open without building for it:

| Item | Release 1 position | Reason |
| --- | --- | --- |
| Tenancy | One organisation, one database. No tenant column and no tenant routing | Multi-tenancy adds cost and security risk that Release 1 does not need |
| Organisation-specific values | Names, logos, colours, domains, policies, templates, project settings and code tables live in configuration (Part 14) | Reuse then means new configuration, not a fork of the code |
| Data model | Nothing RCD-specific in table or column names | A later arrangement should not force a redesign |
| Licences | Record the licence of every dependency (software bill of materials) | Any later licence or sale terms can be checked against what is inside |
| Source ownership | Contracts with contractors and vendors assign the code to RCD (Legal) | Needed under every ownership model |
| Decision | Ownership, licensing and data ownership terms are settled before any external use (DEC-47) | Not approved, and not needed for Release 1 |

### 3.9 Failure modes and degraded operation

| Failure | Effect | Designed behaviour | Detection |
| --- | --- | --- | --- |
| NOAH unavailable or files late | NOAH-owned values get stale | Portal keeps working. Stale banner after \[24 hours\]. Exports wait in the queue | Job alert and banner |
| SMS provider down | OTP and links not delivered | Links fall back to email. OTP requests retried and the buyer sees a clear message. Optional second provider | OTP delivery-rate alert |
| Email provider down | Links and notices not delivered | Fall back to SMS. Admin and seller can resend | Outbox failure alert |
| Document storage unavailable | Uploads fail | Uploads retry and resume. Submission is blocked until required files are stored. Drafts are kept | Health check |
| Database failure or restore | Outage | Recover within the RTO. Read-only maintenance page while restoring | Health check, monitoring |
| Scheduler or worker stopped | Expiries and reminders not applied | Expiry is judged from stored timestamps at read time, not only by the job. A late job therefore never extends exclusivity or a hold. Jobs catch up on restart | Missed-heartbeat alert |
| Internet line down (on-prem) | Portal unreachable | Second line, or a hosted status page in the hybrid option (3.4). Manual fallback in Part 15 | Uptime check from outside |
| Server clock drift | Wrong expiry times | Time synchronisation on all servers. All timestamps set on the server | Monitoring |
| Duplicate NOAH file uploaded | Double import | File hash warning, preview, rollback on failure | Import log |

### 3.10 Routes, fragments and JSON endpoints

Most interactions return HTML: full pages for navigation and fragments for HTMX requests. Only a small JSON surface exists. The list is indicative. The route and OpenAPI definitions are produced in the design phase. Every write that can be retried takes an idempotency key. Every public route is rate limited and every route checks object-level permission.

| Group | Examples | Audience | Notes |
| --- | --- | --- | --- |
| Public pages | Referral landing, registration, OTP, resume registration | Prospect | HTML. No session. Strict rate limits. Neutral responses for invalid codes |
| Buyer link flow | Access check, eBIS stages, document upload, signing, submit | Buyer (token) | The token in the link is exchanged for a short session. HTML pages and fragments. Generic errors. Browser history snapshots off |
| Seller pages and fragments | Dashboard, lots, unit drawer, referral list, reservation steps | Seller | Fragments use the same permission mixin as full pages. Project scoping on every call |
| Admin pages and fragments | Queue, review, attribution, buyers, sellers, configuration, reports, audit | Staff roles | Reasons and approvers enforced on the server. Separate from Django's built-in admin |
| Map JSON | Lot polygons and statuses, map assets (/api/v1/map) | Seller, staff | GeoJSON or JSON, cached. Status is read separately and carries its as-of time |
| Event stream | Status changes (/api/v1/events, Server-Sent Events) | Signed-in users | Scoped to what the user may see. Served through ASGI |
| Integration | Export batches, import results, reconciliation (/api/v1/integration) | Integration service | Machine account, allow-listed network, idempotency keys, OpenAPI documented |
| Health | Liveness and readiness (/health) | Monitoring | No personal data |

## Part 4. Functional requirements by module

Each module lists its purpose, roles, requirements, inputs, outputs, rules, data, status changes, permissions, dependencies, validation, error handling and acceptance criteria. Values in brackets are CONFIG. Requirement IDs are provisional until the baseline is approved. M1 to M7 are the core user-facing modules. M8 to M15 cover leads and customers, the document library, reports, configuration, audit and privacy, NOAH data management, migration and the optional assistant. Requirement ID prefixes are listed in 19.1. Modules M8 to M15 list only the attributes that apply.

### M1. Buyer reservation portal (secure link, eBIS, documents, signing)

| Attribute | Specification |
| --- | --- |
| Purpose | Let a buyer finish reservation requirements from a secure expiring link, with no account (DEC-05) |
| User roles | Buyer (link-scoped), Seller (status only), Reservation Admin (review) |
| Functional requirements | FR-B1 Validate the link token and show project, unit and seller name. FR-B2 Optional OTP step-up before personal data is shown (PROPOSED). FR-B3 Staged eBIS: stage 1 reservation minimum, stage 2 full profile (PENDING). FR-B4 Conditional sections: co-buyer, spouse, attorney-in-fact, business details for self-employed. FR-B5 Save and resume, including on another device after re-verification. FR-B6 Upload documents with a status per document. FR-B7 Review and submit. FR-B8 Sign the BIS, Termsheet and Reservation Agreement by e-signature or wet-ink upload, as configured. FR-B9 Generate a read-only BIS PDF that mirrors the current paper layout. FR-B10 Show payment instructions; no gateway in the MVP. FR-B11 Send a confirmation with a reference number by email and SMS. FR-B12 While the link is valid, let the buyer view their own submitted items read-only |
| Required inputs | BIS fields from the current form (identity, contact, residence, employment, income, co-buyer or spouse, attorney-in-fact), plus the NOAH-required fields the team marks mandatory; documents \[Valid ID 1, Valid ID 2, others per project\]; consent; signature; OTP |
| Expected outputs | Submitted package (structured BIS data, generated PDF, files, signatures), confirmation, audit events |
| Business rules | One active link per reservation; resending revokes the old link; link expiry \[SAMPLE 72 hours\]; submitted package is read-only unless returned; buyer must be of legal age; spouse section appears for married civil status; privacy notice and consent are recorded before data is collected; each BIS is stored against a versioned form template |
| Data entities | buyer\_link, reservation, buyer, bis\_record, bis\_template\_version, buyer\_document, signature, consent\_record, notification |
| Status transitions | Link: Issued, Used, Expired, Revoked. Reservation: Awaiting buyer to Submitted; Returned for correction to Submitted. Document: Not uploaded, Uploaded, Accepted, Returned |
| Permissions | Buyer: only the reservation tied to the link. Seller: progress only. Admin: full review |
| Dependencies | DEC-31 verification method, DEC-37 signature, DEC-34 seller visibility, BIS field list and NOAH mandatory fields, storage, SMS and email providers |
| Validation | Required fields by stage; phone in international format; email format; date and age checks; TIN normalised to one format; file type, size and malware scan; co-buyer completeness; duplicate warning |
| Error handling | Expired, used or unknown link shows a generic page and a Contact seller action with no reservation details; upload failure retries and resumes; session timeout keeps the draft; OTP lockout after repeated failures; unexpected errors show a reference code |
| Acceptance criteria | AC-B1 A buyer completes the flow on a 390 px phone without horizontal scrolling. AC-B2 Resuming on a second device after OTP restores all entered data. AC-B3 Invalid, expired and used links reveal no reservation data. AC-B4 A submitted package cannot be edited by the buyer. AC-B5 The generated PDF contains every captured BIS field. AC-B6 Every submission, upload and signature creates an audit record |

### M2. Seller portal

| Attribute | Specification |
| --- | --- |
| Purpose | Let sellers browse permitted projects and lots, share their QR code and link, start and track reservations, and see referral outcomes |
| User roles | Seller; Reservation Admin (support) |
| Functional requirements | FR-S1 Login with MFA as configured. FR-S2 Dashboard: counters (definitions per C-02), needs-attention list, New reservation, referral summary. FR-S3 Profile: NOAH-sourced identity read-only, contact details editable. FR-S4 My QR code and referral link: view, copy, download as PNG, SVG or poster PDF. FR-S5 Referral tracking: referred buyers with masked name, stage, dates and attribution status. FR-S6 Projects, Inventory Map and lot details. FR-S7 View and download computation where authorised. FR-S8 Project documents and resources. FR-S9 Start a reservation for an available lot. FR-S10 Reservation list and detail with timeline, outstanding items, Resend link, Message admin. FR-S11 Own performance report. FR-S12 Notifications. FR-S13 Own activity history |
| Required inputs | Credentials and MFA; customer basics (name, mobile, email, date of birth, individual or company); unit; computation scheme |
| Expected outputs | Reservation draft, buyer link, QR assets, reports |
| Business rules | Sellers see only assigned projects \[CONFIG\]; inventory is read-only; a seller may start a reservation only for a buyer attributed to them or for an unattributed buyer, which creates the attribution; duplicates trigger a warning; an inactive seller loses access but history is kept |
| Data entities | seller, seller\_referral\_code, referral\_touch, buyer, buyer\_attribution, reservation, notification |
| Status transitions | Reservation Draft to Awaiting buyer to Cancelled (seller); all others per DEC-08 |
| Permissions | See Part 9 |
| Dependencies | Seller list import, DEC-34, DEC-24, map and inventory modules |
| Validation | Phone and email format, adult date of birth, duplicate check on save, project access check on every request |
| Error handling | Inaccessible project shows permission denied with no data; stale inventory shows a banner with the last update time; session expiry preserves the draft |
| Acceptance criteria | AC-S1 A seller can open and download their QR code within three taps from the dashboard. AC-S2 A seller can never retrieve another seller's referrals or reservations through the interface or the API. AC-S3 A seller can start a reservation from a lot in no more than the four steps of S-09. AC-S4 A stale-inventory banner appears when data is older than \[SAMPLE 24 hours\] |

### M3. Administrator portal

| Attribute | Specification |
| --- | --- |
| Purpose | Review, decide and govern: reservations, buyers, sellers, attribution, projects, inventory, users, settings and audit |
| User roles | Reservation Admin, Finance Reviewer, System Admin, Auditor or DPO (read-only) |
| Functional requirements | FR-A1 User, role and permission management. FR-A2 Seller management: onboard, suspend, deactivate, regenerate code with approval. FR-A3 Buyer management with duplicate review queue. FR-A4 Project and unit management, map and geometry tools. FR-A5 Reservation queue and review: Approve, Return for correction, Reject with reasons, concurrent-edit warning. FR-A6 Buyer, document and payment verification. FR-A7 Reservation and hold expiry management with authorised extension. FR-A8 Attribution management: view history, extend, transfer, release, correct, resolve disputes. FR-A9 NOAH exchange: export batches, import results, reconciliation. FR-A10 Master data and configuration console. FR-A11 Reports and analytics. FR-A12 Audit log search and export |
| Required inputs | Decisions with mandatory reason codes and text; configuration values; import files |
| Expected outputs | Decisions, notifications, exports, reports, audit entries |
| Business rules | Approval reserves the unit and does not sell it (DEC-11); an approval needs the conflict and eligibility check to pass; transfers and overrides need a reason and, where configured, a second approver; admins cannot edit the audit log; sensitive document access is logged |
| Data entities | All; audit\_log, config\_setting, import\_batch, export\_batch, reconciliation\_item |
| Status transitions | Under review to Approved, Returned or Rejected; Approved to Cancelled or Expired by authorised role; attribution transitions in Part 5 |
| Permissions | See Part 9 |
| Dependencies | DEC-12 to DEC-15, DEC-21, NOAH templates |
| Validation | Mandatory reason on every override; permission check per action; optimistic concurrency on edits |
| Error handling | Concurrent edit warning with refresh and reconcile; failed import rows reported with reasons; unauthorised action shows permission denied and is logged |
| Acceptance criteria | AC-A1 No decision can be saved without a reason where required. AC-A2 Every approval, return, rejection, transfer and extension appears in the audit log with actor, time and reason. AC-A3 Two admins editing one reservation cannot overwrite each other silently. AC-A4 A configuration change takes effect without a release and is versioned. AC-A5 Approving a unit that already has an active reservation is refused, including when two admins approve at the same moment. AC-A6 A unit that NOAH reports as Sold cannot be approved |

### M4. Interactive property map

| Attribute | Specification |
| --- | --- |
| Purpose | Let sellers and authorised users explore a project's lots on an image-based map and open lot information |
| User roles | Seller, Reservation Admin, Finance Reviewer (read), System Admin (geometry tools) |
| Functional requirements | FR-M1 Pan, zoom, fit, reset, fullscreen. FR-M2 Show Available, On-Hold, Reserved, Sold and Unavailable lots, or only Available if DEC-25 says so. FR-M3 Select a lot to open details: project, block, lot, area, status, price reference if authorised, as-of time. FR-M4 Computation view and download where authorised. FR-M5 Download approved maps, computation sheets and models. FR-M6 Search by block and lot. FR-M7 Filter by status. FR-M8 Push portal-originated status changes to open maps. FR-M9 Admin geometry editor with versioning and verifier sign-off |
| Required inputs | Map images, lot list with identifiers, polygons, project files |
| Expected outputs | Interactive map, lot details, downloads |
| Business rules | The map is read-only for sellers; no buyer, payment or reservation details appear on it; statuses use text plus icon or pattern; the word Live is not used; lot shapes show as illustrative until verified |
| Data entities | project, unit, map\_asset, lot\_geometry, project\_file |
| Status transitions | Unit status per DEC-09; geometry draft, verified, retired |
| Dependencies | DEC-25, DEC-26, W-14, inventory import |
| Validation | Every polygon links to exactly one unit; no overlapping polygons within a version; image dimensions recorded |
| Error handling | Map load failure state, file unavailable state, stale data banner, permission denied |
| Acceptance criteria | AC-M1 Selecting any lot opens its correct details. AC-M2 Polygons stay aligned at every zoom level. AC-M3 A status change made in the portal appears on another open map within \[SAMPLE 5 seconds\]. AC-M4 All controls work by touch with targets of at least 44 px |

### M5. Seller referral and buyer attribution

Full specification is in Part 5, with requirement and acceptance IDs in 5.12. It is an MVP module (REQUESTED).

### M6. Computation and payments

| Attribute | Specification |
| --- | --- |
| Purpose | Show, generate and store reservation computations; record and verify payment references |
| User roles | Seller (view), Reservation Admin, Finance Reviewer |
| Functional requirements | FR-C1 Computation viewer from the approved template. FR-C2 Versioned computation templates and rules, managed by Finance (DEC-18, DEC-24). FR-C3 Generate a Reservation Application sheet with the breakdown: contract price, discounts, miscellaneous fees, down payment, reservation fee, net equity, schedule, amount financed, term, interest and estimated amortization. FR-C4 Show the calculation breakdown, never only a total. FR-C5 Payment instructions. FR-C6 Record a payment reference and receipt number entered by Finance, only if DEC-22 allows. FR-C7 Payment gateway through a payment adapter, later phase |
| Business rules | Finance owns formulas and rates; sellers cannot override approved pricing or interest; every computation stores the rule version used; payment is a separate status track and never appears on the reservation badge (W-16); cash is taken only by authorised personnel with an official receipt |
| Data entities | computation\_template, computation\_version, computation\_result, payment, payment\_event |
| Dependencies | DEC-22, DEC-24, DEC-36, Finance sign-off, official receipt process |
| Validation | Amounts are decimal with two places; schedule totals reconcile exactly with a documented rounding rule; rates and percentages come from configuration |
| Error handling | Missing template shows Not available; computation expired variant only where expiry data exists |
| Acceptance criteria | AC-C1 Computed results match Finance's approved test cases to the centavo. AC-C2 Changing a rule creates a new version and does not alter saved computations. AC-C3 A seller cannot edit a computation result |

### M7. Notifications

| Attribute | Specification |
| --- | --- |
| Purpose | Keep buyers, sellers and admins informed by email, SMS and in-app messages |
| Functional requirements | FR-N1 Event-driven messages (link sent, submitted, returned, approved, rejected, expiry warnings, attribution expiry warnings, import results). FR-N2 Templates and channels configurable per event. FR-N3 Delivery log with status. FR-N4 Retry and failure alerts. FR-N5 Quiet hours and rate limits \[CONFIG\] |
| Business rules | OTP and transactional messages are always sent; marketing or reminder messages need a lawful basis and an opt-out; messages never contain ID numbers or full personal details |
| Dependencies | DEC-40 provider choice and sender ID registration |
| Acceptance criteria | AC-N1 95% of OTP messages arrive within \[SAMPLE 30 seconds\] in pilot testing on local carriers. AC-N2 Every message is logged with its template version |


**Notification event catalogue**

| Event | Recipient | Channel | Notes |
| --- | --- | --- | --- |
| OTP code | Prospect or buyer | SMS | Always sent. Never logged in clear |
| Buyer link sent or resent | Buyer | Email and SMS | Link only. Resend revokes the old link |
| Buyer submitted | Seller (status), admin queue | In-app, email | Seller sees status only |
| Returned for correction | Buyer, seller | Email, SMS | Short reason. No personal data in the message |
| Approved or rejected | Buyer, seller | Email, SMS | Reason code summary for rejections |
| Reservation or hold expiry warning | Buyer, seller, admin | Email, SMS, in-app | Warning times \[CONFIG\] |
| Attribution expiry warning | Seller | In-app, email | At \[7 days and 1 day\] |
| Attribution expired, transferred or released | Sellers involved | In-app, email | Whether the other seller is told is \[CONFIG\] |
| Dispute opened or resolved | Admin, sellers involved | In-app, email | |
| Possible duplicate flagged | Admin | In-app | Queue count on the dashboard |
| Import or export result | Admin | In-app, email | Counts and errors |
| Stale inventory, failed job, delivery failure | System Admin | Email, alert channel | Operational alerts |

### M8. Leads, prospects and customer records

| Attribute | Specification |
| --- | --- |
| Purpose | Keep one clean record per person, from first referral to confirmed buyer, and stop duplicates. Covers the lead and customer management scope of DEC-20 and screens S-08 and G-01 |
| User roles | Seller (own prospects, masked), Reservation Admin |
| Functional requirements | FR-L1 Seller list of own prospects with masked fields and stage. FR-L2 When starting a reservation, a seller records the customer: individual or company, basic contact details, duplicate warning (S-08). FR-L3 Admin buyers list and detail with full history. FR-L4 Duplicate review queue with side-by-side comparison, link, keep separate or soft merge. FR-L5 Unassigned leads created by retired or suspended codes. FR-L6 Company buyers with a representative. FR-L7 Link to the NOAH customer ID once imported. FR-L8 Prospect to applicant to confirmed buyer status changes, driven by events |
| Business rules | No silent merges. Sellers never see contact details, ID or income of any buyer. Leads reach NOAH only if DEC-29 allows. A merge keeps both records and can be reversed |
| Data entities | buyer, buyer\_contact, duplicate\_flag, registration\_draft, buyer\_attribution |
| Dependencies | DEC-23, DEC-29, DEC-34, DEC-46 |
| Validation | Normalised phone and email, adult date of birth at submission, duplicate check on every save |
| Acceptance criteria | AC-L1 A seller cannot read any field of a buyer beyond the approved masked set, through the interface or the API. AC-L2 The same person entered with different phone formats is detected as one. AC-L3 A merge can be reversed and restores both records exactly |

### M9. Project content and document library

| Attribute | Specification |
| --- | --- |
| Purpose | Manage the approved files sellers use: location plans, house model images, 3D thumbnails, computation sheets and downloadable maps (M-06, M-07, admin Documents library) |
| User roles | Reservation Admin (manage), Finance Reviewer (computation sheets), Seller (view and download) |
| Functional requirements | FR-D1 Upload a file to a project with type, title, version and approval. FR-D2 Only approved versions are visible to sellers. FR-D3 File cards show state: available, unavailable, expired. FR-D4 Replace or retire a file with history kept. FR-D5 Download log. FR-D6 Visibility by project and by role |
| Business rules | A file is never overwritten, only superseded. Files carry an approver and approval date. Sellers see only assigned projects |
| Data entities | project\_file, document\_versions |
| Dependencies | Document storage, M3 permissions |
| Acceptance criteria | AC-D1 A superseded file disappears from seller view and stays in history. AC-D2 A file unavailable in storage shows the unavailable state, not an error page. AC-D3 Every download is logged |

### M10. Reports and analytics

| Attribute | Specification |
| --- | --- |
| Purpose | Give management, admins and sellers the reports in the table below, and the attribution reports in 5.9 |
| User roles | All staff roles by scope, Seller (own only) |
| Functional requirements | FR-P1 Report catalogue below with filters by period, project and seller. FR-P2 Export to CSV or Excel, logged. FR-P3 Saved filters. FR-P4 Totals that match source data. FR-P5 Dashboard counters use the definitions in C-02 |
| Business rules | Seller reports never include another seller's data or any buyer personal details. Exports of personal data are logged and role limited |
| Data entities | Read models over reservations, units, attributions, exchange batches, notifications |
| Acceptance criteria | AC-P1 Every report total reconciles to the underlying records in a test dataset. AC-P2 A seller cannot obtain another seller's figures by changing a filter or an ID |

| Report | Definition | Visible to |
| --- | --- | --- |
| Reservation pipeline | Count by reservation status, project and seller | Admin, Management |
| Queue ageing | Time in Submitted and Under review, oldest first | Admin |
| Expiring and expired holds | Reservations and holds nearing or past their limits | Admin, seller own |
| Inventory by status | Units by DEC-09 status, with as-of time | Admin, Finance, seller (assigned projects) |
| Documents outstanding | Reservations missing or returned documents | Admin, seller own (status only) |
| Returned and rejected reasons | Reason codes and counts | Admin, Management |
| NOAH exchange status | Batches by exchange status, rejected rows, discrepancies | Admin, System Admin |
| Seller performance | Referrals, reservations, conversion | Admin, seller own |
| Notification delivery | Sent, failed, OTP delivery rate | System Admin |
| Access and export log | Sensitive views and data exports | Auditor, DPO |

### M11. Configuration, master data and policy console

| Attribute | Specification |
| --- | --- |
| Purpose | Let authorised staff change business rules, templates and code tables without a release (BR-09) |
| User roles | Reservation Admin (business settings), Finance (computation), System Admin (technical settings) |
| Functional requirements | FR-K1 Settings editor with effective dates. FR-K2 Version history with a comparison view. FR-K3 Approval step for sensitive settings (second approver \[CONFIG\]). FR-K4 Master data and code tables, synced from NOAH where possible. FR-K5 Templates: notification text and BIS form versions. FR-K6 Policy preview: show what a changed exclusivity policy would do to current records before it is activated. FR-K7 Roll back to a previous version |
| Business rules | A change never alters records already saved with an earlier version. The editor of a sensitive setting cannot be its only approver. Every change is audited |
| Data entities | config\_setting, exclusivity\_policy, bis\_template\_version, master\_data\_value, notification\_template |
| Acceptance criteria | AC-K1 A scheduled change takes effect at its effective time without a release. AC-K2 Existing attributions keep the policy version stored with them. AC-K3 An invalid value is rejected with a clear message |

### M12. Audit, privacy and compliance tools

| Attribute | Specification |
| --- | --- |
| Purpose | Make accountability and Data Privacy Act duties practical to run |
| User roles | Auditor or DPO (read), System Admin (execute technical steps), Reservation Admin (assist) |
| Functional requirements | FR-V1 Audit log search and export. FR-V2 Logging of every view of sensitive records and documents. FR-V3 Consent register with withdrawal. FR-V4 Data subject request tracker (access, correction, deletion, objection) with due dates. FR-V5 Retention job with dry run, report and legal hold. FR-V6 Incident and breach register. FR-V7 Quarterly access review report |
| Business rules | The audit log cannot be edited by any role. Deletion respects legal holds and the retention schedule. A deletion leaves a minimal proof record, not the personal data |
| Data entities | audit\_log, consent\_record, retention\_run, data\_subject\_request, incident |
| Dependencies | DEC-43, DPO procedures |
| Acceptance criteria | AC-V1 A retention dry run lists exactly what would be deleted and why. AC-V2 A deleted prospect no longer appears in any report or export. AC-V3 Viewing an ID image creates an audit event with user, time and record |

### M13. NOAH data management

| Attribute | Specification |
| --- | --- |
| Purpose | The admin screens for the exchange in Part 6: templates, exports, imports, reconciliation |
| User roles | Reservation Admin, System Admin, Finance (read), Integration service |
| Functional requirements | FR-X1 Template and mapping management with versions (field\_mapping, code\_mapping). FR-X2 Export: select eligible records, validate, preview errors, generate file, lock records. FR-X3 Import: upload, preview, validate rows, approve, apply or roll back. FR-X4 Batch history with checksums and counts. FR-X5 Reconciliation list with difference types and resolution notes. FR-X6 As-of times shown on every NOAH-owned value. FR-X7 Exchange status track on each reservation |
| Business rules | See 6.1 to 6.8. Failed batches never apply partially \[CONFIG\]. Re-export needs a deliberate re-issue with a reason |
| Data entities | export\_batch, export\_row, import\_batch, import\_row, reconciliation\_item, field\_mapping, code\_mapping, template\_version |
| Acceptance criteria | AC-X1 A file generated for a test batch passes NOAH UAT validation with invented data. AC-X2 A failed import applies nothing. AC-X3 Every row of every batch has a recorded outcome. AC-X4 A record cannot be exported twice in one batch or re-exported without a reason |

### M14. Brooky migration tooling

| Attribute | Specification |
| --- | --- |
| Purpose | One-time, repeatable tools to move or archive Brooky data under DEC-28. Plan in Part 16 |
| User roles | System Admin, Reservation Admin (review), Finance (reconcile) |
| Functional requirements | FR-G1 Inventory of Brooky data objects and fields. FR-G2 Extract, transform and validate scripts with dry runs. FR-G3 Load in-flight reservations, buyers and documents with the Brooky ID kept as a legacy reference. FR-G4 Reconciliation report by count, key fields and amounts. FR-G5 Optional read-only archive view for historical records. FR-G6 Retire the tooling after acceptance |
| Business rules | Brooky passwords are never migrated. Lower environments receive masked data only. Tools can be re-run without creating duplicates |
| Acceptance criteria | AC-G1 100% of sampled records match on key fields. AC-G2 No document is lost or unreadable. AC-G3 A second run creates no duplicates. AC-G4 The rollback steps are rehearsed |

### M15. Assistant (optional, deferred)

| Attribute | Specification |
| --- | --- |
| Purpose | An optional helper for sellers (M-08) to find lots, files and answers. In the first release only if DEC-27 says so. Proposed: Release 2 |
| User roles | Seller |
| Functional requirements | FR-I1 Answers only from approved project data and files the seller may already see. FR-I2 Read-only: it cannot start, change or approve anything. FR-I3 Never receives buyer personal data. FR-I4 Clear fallback when it cannot answer. FR-I5 Conversations logged for quality and privacy review |
| Business rules | Same permissions as the signed-in seller. It never quotes a price or computation that is not shown on an approved screen |
| Dependencies | DEC-27, provider and privacy review |
| Acceptance criteria | AC-I1 Asked about a project the seller cannot access, it returns nothing. AC-I2 No buyer personal data appears in any reply or log |
## Part 5. Seller attribution and exclusivity specification

Status: REQUESTED by the project lead. Every period, threshold and rule below is CONFIG and every SAMPLE value is a placeholder, not RCD policy. Management decides the policy under DEC-32.

### 5.1 Design principles

- **Attribution is separate from reservation ownership.** Attribution records which seller introduced or is assisting a buyer. Each reservation stores the credited seller at creation, copied from the attribution. Later changes to either are separate, audited events.
- **Server-side records decide ownership.** Cookies or browser storage may help a page remember a visit, but they never decide who owns a buyer.
- **No automatic merges of uncertain identities.** Possible duplicates go to an admin queue.
- **Every change is an event** with actor, reason code, free-text reason and timestamp.
- **Rules live in versioned configuration**, so management can change the period or the rules without a database redesign.

### 5.2 Seller identity

| Item | Specification |
| --- | --- |
| Seller ID | Internal ID, plus the NOAH seller ID once imported |
| Referral code | Unique, random and non-guessable, short enough to type \[SAMPLE 8 to 10 characters, no look-alike characters, with a check character\]. It is not derived from personal data |
| Referral URL | Template \[SAMPLE https://example.com/register/seller/CODE\]; domain and path are CONFIG |
| QR code | Encodes only the referral URL. Downloadable as PNG, SVG or a printable poster. Regenerating the image never changes the code |
| Replacing a code | Admin approval. The old code keeps resolving to the same seller for \[SAMPLE 90 days\] so printed material still works, then shows a retired-code page |
| Landing page | Shows the seller's display name (and photo if configured), project information, privacy notice and the registration form. An invalid, suspended or retired code shows a neutral page and captures nothing |
| History | Every code, QR and policy change is stored as an event |

### 5.3 Referral and registration flow

1. The buyer scans the QR code or opens the URL. The server resolves the code and writes a referral touch: code, seller, time, source, and hashed device and network hints. No personal data is collected yet, so unregistered visitors are supported.
2. The landing page shows the privacy notice and a short registration: name, mobile number, optional email, project of interest, consent.
3. The buyer verifies the mobile number with an OTP. Email verification is optional.
4. The identity check (5.5) classifies the buyer and the outcome decides the next step.
5. A new buyer is created as a prospect with an Active attribution that expires after the configured period.
6. If the buyer is already attributed to another seller, nothing changes. The touch is logged and the registering seller is told only that the buyer is already registered, without naming the other seller. An admin flag is raised.
7. If the earlier attribution has expired or been released, the registering seller receives a new Active attribution.
8. When a seller starts a reservation for the buyer, the attribution becomes Locked to that reservation and the reservation stores the credited seller.

Attribution is created at the first OTP-verified registration, using the referral code present in that registration session. An earlier scan alone creates only a touch. Whether an earlier touch should count (first-touch rule) is PENDING under DEC-32.

### 5.4 Rules by buyer state (CONFIG, SAMPLE values)

| Buyer state | Meaning | SAMPLE rule | At expiry or end |
| --- | --- | --- | --- |
| Prospect | Verified contact, no reservation started | Exclusive for \[30 days\]. Admin may extend \[max 2 times, 15 days each\] | Attribution Expired. Buyer record stays. Buyer becomes eligible for a new attribution. Original seller warned at \[7 days and 1 day\] before expiry |
| Applicant | A reservation is open (Draft to Under review, Returned) | Attribution Locked while the reservation is active. Prospect timer paused | If the reservation ends as Rejected, Cancelled or Expired: restart a window of \[15 days\] or release. PENDING |
| Confirmed buyer | Reservation Approved or Completed | The credited seller on that reservation never changes by timer | A later reservation by the same buyer follows the returning-buyer rule \[SAMPLE same seller if last activity within 180 days, otherwise open\]. PENDING |
| Existing NOAH customer | Imported customer with history | No automatic exclusivity. Flagged for admin review | House-account or commission rule PENDING |

Scope setting \[SAMPLE buyer-wide\]: attribution can apply to the buyer across all projects, or per project. This is a configuration choice.

### 5.5 Identity matching and duplicate detection

**Normalisation before matching:** mobile numbers to international format (09xx, 9xx and +63 9xx become one value); email trimmed and lowercased (aliases are not collapsed unless configured); names case-folded, accents and Ñ handled, extra spaces removed, suffix kept separate; date of birth as a date.

| Tier | Signals | Action |
| --- | --- | --- |
| Certain | Same verified mobile or verified email, or the same NOAH customer ID | Same person. Link, do not create a new record |
| Probable | Same date of birth with a similar name \[similarity threshold CONFIG\]; or same name with an unverified matching mobile; or a matching TIN or ID number once collected | Keep separate, flag Possible duplicate, send to the admin queue, and block attribution changes until reviewed |
| Possible | Similar name only, or a shared household phone | Warn only |
| None | No signal | New prospect |

Outcomes the system distinguishes: new prospective buyer, existing registered buyer, existing customer, duplicate registration, buyer attributed to another seller, buyer with expired exclusivity.

Merges are admin actions that keep both records (soft merge with a pointer), store a before and after snapshot, and can be reversed.

### 5.6 Attribution state machine

| From | To | Trigger | By |
| --- | --- | --- | --- |
| (none) | Active | Verified registration through a referral | System |
| Active | Locked | Seller starts a reservation for the buyer | System |
| Locked | Active | Reservation ended without approval; policy decides timer | System |
| Active | Expired | Expiry time reached | Scheduled job |
| Active | Active (extended) | Extension with reason, within the configured limit | Admin |
| Active or Locked | Disputed | Dispute opened. Timer and transfers frozen | Seller or Admin |
| Disputed | Active, Transferred or Released | Resolution with reason | Admin |
| Active | Transferred | Transfer to another seller. Closes this attribution and opens a new Active one | Admin, with a second approver \[SAMPLE required\] |
| Active | Released | Release, or seller deactivated and policy says release | Admin |
| Expired or Released | Active (new) | New referral registration, or admin assignment | System or Admin |

The database allows only one attribution per buyer in the Active, Locked or Disputed states.

**Figure 2. Attribution state machine**

```mermaid
stateDiagram-v2
  [*] --> Active: verified registration through a referral
  Active --> Locked: seller starts a reservation
  Locked --> Active: reservation ended without approval
  Active --> Expired: expiry reached
  Active --> Active: extended with reason, within limit
  Active --> Disputed: dispute opened
  Locked --> Disputed: dispute opened
  Disputed --> Active: resolved, incumbent kept
  Disputed --> Transferred: resolved, moved to claimant
  Disputed --> Released: resolved, released
  Active --> Transferred: admin transfer, second approver
  Active --> Released: admin release or seller departure
  Expired --> [*]
  Released --> [*]
  Transferred --> [*]
  note right of Locked
    Prospect timer paused while Locked
    credit fixed once approved
  end note
```

### 5.7 Administrator controls

| Action | Who | Rules |
| --- | --- | --- |
| Extend exclusivity | Reservation Admin | Reason code and text; within the configured limit |
| Transfer buyer to another seller | Reservation Admin plus second approver | Reason; both sellers notified \[CONFIG\]; reservations already approved keep their credited seller unless a separate audited correction is made |
| Release buyer | Reservation Admin | Reason |
| Correct mistaken attribution | Reservation Admin plus second approver | Reason; original record preserved |
| Resolve dispute | Reservation Admin | Evidence notes, decision and reason; outcome recorded |
| Merge or split buyers | Reservation Admin | Snapshot kept; reversible |
| Replace seller code | System Admin with approval | Old code keeps resolving for the grace period |

Sellers cannot perform any of these. Every action creates an audit event.

### 5.8 Edge cases

| # | Case | Recommended behaviour | Business rule | Technical implementation |
| --- | --- | --- | --- | --- |
| 1 | Buyer scans Seller A's QR code, later contacts Seller B | A stays the owner. B cannot start a reservation for this buyer | An active attribution is exclusive. A buyer who wants B goes through the admin transfer process | Unique active-attribution constraint; B's attempt is blocked with a message to contact admin and logged; transfer request record |
| 2 | Buyer scans two sellers' QR codes | First OTP-verified registration decides. The second scan is only a touch | Attribution comes from verified registration, not from scans | Touches are append-only; attribution created in one transaction with a lock on the buyer's normalised mobile |
| 3 | Buyer already exists | Classify by tier. Attributed elsewhere: no change. Expired: new attribution. Existing NOAH customer: admin review | Existing records are never duplicated or overwritten | Match on verified contacts and NOAH customer ID first; fuzzy match only flags |
| 4 | Two sellers register the same buyer at nearly the same time | One wins, the other is recorded as a duplicate attempt | First committed registration wins | Advisory lock on the normalised mobile plus the unique constraint; loser flagged for admin if within \[SAMPLE 24 hours\] |
| 5 | Buyer changes mobile or email | Same buyer, new contact. Attribution unaffected | Contacts are attributes of a buyer, not the identity | buyer\_contacts table with history; new contact must pass OTP; duplicate check on the new value; change needs re-authentication or admin approval |
| 6 | Exclusivity expires before reservation | Attribution Expired, buyer kept. Original seller gets a grace window \[SAMPLE 3 days\] to start a reservation before others | Expiry never deletes the buyer | Scheduled job sets Expired and records the event; grace window is a policy field |
| 7 | Buyer reserves a different lot or project | Credited seller stays the same under buyer-wide scope | Scope is configurable | Reservation copies seller from the attribution and stores the policy version used |
| 8 | Admin manually changes attribution | Allowed through Transfer or Correct, with reason and second approval. Both sellers notified | Overrides are never silent | Event with actor, approver, reason; old attribution closed, new one opened; reports show the override |
| 9 | Seller becomes inactive or leaves | Referral code deactivated. Prospect attributions follow the policy \[SAMPLE keep until expiry, then release\]. Locked and confirmed records keep historical credit. Admin can bulk-reassign | Leaving never deletes history | Seller status triggers a review list; code scans show a neutral page and create an unassigned lead for admin |
| 10 | Buyer returns after several months | Expired: eligible again. Previously confirmed: returning-buyer rule. Admin sees full history | History is preserved | Lookup by verified contact; policy evaluated at registration time |
| 11 | Buyer shares a seller's link with someone else | The other person registers as a separate buyer attributed to that seller | The link identifies the seller, not the buyer | Links are not buyer-bound; abuse monitoring flags many registrations from one device or network |
| 12 | Seller registers their own contact details to claim a buyer | Blocked and flagged | Self-referral is not allowed; related-party rules PENDING | Seller contact points stored; every registration is checked against all sellers' contacts; flagged events reach admin |
| 13 | Registration started on one device, finished on another | Resumes after OTP. Attribution date is the verification time | A draft belongs to the verified mobile number, not to a device | Draft registration record keyed to the phone, with expiry \[SAMPLE 7 days\] and the referral code stored in it; unverified drafts never create attribution |

### 5.9 Attribution reports

| Report | Definition | Visible to |
| --- | --- | --- |
| Referred buyers per seller | Verified prospects with a referral attribution, by period | Admin all; seller own |
| New registrations | Verified registrations in the period | Admin, seller own |
| Active exclusive buyers | Attributions in Active or Locked state | Admin, seller own |
| Expiring soon | Active attributions expiring within \[SAMPLE 7 days\] | Admin, seller own |
| Expired exclusivity | Attributions that reached expiry | Admin, seller own |
| Completed reservations | Reservations Approved or Completed with the attributed seller | Admin, seller own |
| Conversion rate | Confirmed buyers divided by verified prospects, for a cohort period \[CONFIG\] | Admin, seller own |
| Reassignment history | Transfers, releases and corrections with reasons | Admin, Auditor |
| Disputed attribution | Open and resolved disputes | Admin, Auditor |
| Seller referral activity | Scans, registrations and scan-to-registration ratio | Admin, seller own |

### 5.10 Safeguards and privacy

- **Abuse controls:** rate limits on landing pages, code lookups and OTP requests; optional bot challenge; a limit on registrations per seller per hour \[CONFIG\]; flags for many registrations from one device or network.
- **QR safety:** the QR contains no personal data; codes are not enumerable; invalid-code lookups are rate-limited.
- **Privacy:** privacy notice and consent captured at registration; data used only for reservation processing and seller attribution; unverified drafts deleted after \[SAMPLE 30 days\]; prospects are never shown to other sellers; sellers see only the masked fields approved under DEC-34. Retention for prospects needs DPO approval (Q-10).
- **Commission:** whether attribution affects commission is PENDING with Finance (DEC-33). The design allows it without rework because each reservation stores its credited seller.

### 5.11 Policy decision pack for management (DEC-32)

The engine in Parts 5 and 7 supports every option below, so these are business choices, not technical ones. The starting points are PROPOSED and SAMPLE. They are there to speed up the workshop, not to settle it.

| # | Decision | Options | Trade-off | Starting point for discussion |
| --- | --- | --- | --- | --- |
| 1 | Exclusivity length for a prospect | 15, 30, 45 or 60 days | Short periods recycle idle buyers quickly but can feel unfair to sellers. Long periods protect sellers but can lock out buyers who never convert | 30 days, reviewed after the pilot |
| 2 | Scope | Buyer-wide or per project | Per project lets different sellers work one buyer on different projects. Buyer-wide is simpler and clearer | Buyer-wide |
| 3 | What creates attribution | First scan, first verified registration, or a seller-started reservation | A scan alone is easy to abuse and collects nothing about the person. Verified registration gives evidence | Verified registration. Whether an earlier touch counts (first-touch) is open |
| 4 | When a reservation fails | Restart a window, release, or keep until the original expiry | Restarting is fair to the seller who invested effort. Releasing returns the buyer to the pool sooner | Restart a \[15 day\] window, once |
| 5 | Returning buyers | Same seller for a period, or open | A window rewards the original seller. Open is simpler | Same seller within \[180 days\] of last activity |
| 6 | Existing NOAH customers | House account, open to all, or admin review | House accounts avoid commission arguments. Admin review is slower but case by case | Admin review until a rule exists |
| 7 | Seller leaves | Keep until expiry, release at once, or reassign to a manager | Reassigning protects the buyer's experience. Releasing is simplest | Keep until expiry, then release. Admin may bulk reassign |
| 8 | Transfers and corrections | One approver or two | Two approvers slow urgent cases and protect against misuse | Two approvers |
| 9 | Disputes | Who decides, time limit to open, what evidence counts | A clear time limit stops old claims. Evidence is the touch log, registration time and buyer statement | Reservation Admin decides. Claims open until expiry or approval |
| 10 | Commission link | Attribution drives commission, or reporting only | This is a Finance decision and affects how hard sellers will contest attribution | Reporting only until Finance decides (DEC-33) |

Questions for the workshop: Are sellers employees, independent agents or brokers (DEC-35)? Is there an informal rule today for who owns a buyer, and how are disputes settled now? Should sellers be told the name of the seller who already holds a buyer, or only that the buyer is already registered (the draft says only that)?

### 5.12 Requirements and acceptance criteria for M5

Part 5 is the specification. These IDs make it testable and traceable (Part 19).

| ID | Requirement |
| --- | --- |
| FR-R1 | Issue one unique, non-guessable referral code to every active seller and generate the QR assets from the referral URL |
| FR-R2 | Resolve a code to a landing page. Invalid, retired or suspended codes show a neutral page and capture nothing |
| FR-R3 | Log a referral touch for every valid scan or visit, with hashed device and network hints and no personal data |
| FR-R4 | Collect privacy notice acknowledgement and registration details, and verify the mobile number by OTP |
| FR-R5 | Classify identity (certain, probable, possible, none) and apply the outcome rules of 5.3 and 5.5 |
| FR-R6 | Create the Active attribution inside one transaction, protected by a lock on the normalised mobile number |
| FR-R7 | Lock the attribution when the seller starts a reservation, and unlock it according to the policy if the reservation ends without approval |
| FR-R8 | Run the expiry job and send warnings. Judge expiry from stored timestamps so a late job never extends exclusivity |
| FR-R9 | Provide admin actions: extend, transfer, release, correct, resolve dispute, merge or split, replace code. Reason mandatory, second approver where configured |
| FR-R10 | Show the seller a masked referral list and their own reports, and never another seller's data |
| FR-R11 | Block and flag self-referral and abuse patterns |
| FR-R12 | Record every change as an append-only attribution event with actor, approver, reason and policy version |

| ID | Acceptance criterion |
| --- | --- |
| AC-R1 | Two sellers registering the same verified mobile at the same moment produce exactly one Active attribution |
| AC-R2 | An unverified registration never creates an attribution |
| AC-R3 | Scanning a second seller's code changes nothing except a logged touch |
| AC-R4 | A seller cannot start a reservation for a buyer attributed to another seller. The attempt is blocked and logged |
| AC-R5 | An attribution expires within one job cycle of its expiry time, and an expiry never deletes the buyer |
| AC-R6 | A Locked attribution is not changed by the expiry job |
| AC-R7 | Every transfer, extension, release and correction has a reason and, where configured, an approver, and produces one audit event |
| AC-R8 | An invalid or retired code response is identical for guessed and never-issued codes, so codes cannot be probed |
| AC-R9 | A seller's own contact details cannot be registered as a referred buyer |
| AC-R10 | Changing the exclusivity policy affects new attributions only |
## Part 6. NOAH ERP integration specification

### 6.1 Principles

- NOAH is the system of record (DEC-01). The portal never overwrites NOAH-owned data; it exports requests and imports confirmations.
- The portal database stays normalised. NOAH's structure is reached through configurable mappings, not copied.
- Integration sits behind an adapter interface (DEC-17). The file implementation ships first; the API implementation is added only when NOAH confirms capability, contract and security.
- NOAH is in UAT, so every field, code and template here is provisional. Tests use invented data against UAT, never real buyer records.
- No API access, customization or permission is assumed to be approved.

### 6.2 Data flows

| Entity | Direction | Phase 1 (files) | Later (API) |
| --- | --- | --- | --- |
| Sellers and IDs | NOAH to portal | Import list | Scheduled sync |
| Projects, units, price references | NOAH to portal | Import with as-of time | Scheduled sync |
| Unit commercial status (Sold) | NOAH to portal | Import | Event or sync |
| Reference code tables | NOAH to portal | Import | Scheduled sync |
| Customer draft | Portal to NOAH | Export; NOAH customer ID imported back | Create or match call |
| Approved reservation | Portal to NOAH | Export; NOAH reference ID imported back | Submit call with status callback |
| Payment status | NOAH to portal | Import, only if DEC-22 allows | Status sync |
| Credited seller on reservation | Portal to NOAH | Field in the reservation export | Field in the submit call |
| Documents | Portal to NOAH | Delivery method PENDING (links or files) | Per NOAH capability |

### 6.3 Approach 1: direct API integration (conditional)

Preconditions: written NOAH approval, a test environment, documented endpoints and limits, security review, support terms.

- Secure authentication per NOAH's scheme, TLS, network allow-listing, secrets held outside the code.
- Field mapping from the configurable mapping tables (6.5).
- Idempotent submissions: every call carries the portal transaction ID so a retry never creates a second record.
- Retries with growing delays, a dead-letter list for failures, and alerts. A circuit breaker pauses calls when NOAH is down.
- Integration log of every request, response status and duration, with personal data masked.
- Scheduled reconciliation that compares portal and NOAH records.

### 6.4 Approach 2: controlled import and export

**Export.** Admin selects eligible records; the system validates required fields, code values, duplicates and status; shows errors before export; produces a CSV (UTF-8) or Excel file in the NOAH template with a batch header (batch ID, creator, time, template version, row count, checksum). Records move to Exported and are locked against re-export unless re-issued deliberately.

**Import.** Admin uploads a NOAH file; the system previews it, validates rows, detects duplicates, shows row-level errors, requires approval, applies accepted rows and writes an import log. NOAH UAT shows Data Check and Load Details actions, which may offer a native loading path (to confirm with the NOAH team).

**Reconciliation.** Compares portal and NOAH records by portal transaction ID and NOAH reference ID. Differences are listed, never silently fixed.

**Exchange status track:** Exported, Uploaded, Accepted, Reconciled, Rejected-by-NOAH, Discrepancy.

### 6.5 Mapping design

| Table | Purpose | Key columns |
| --- | --- | --- |
| field\_mapping | Maps a portal field to a NOAH field with a transform | entity, portal\_field, noah\_field, transform, required, template\_version, effective\_from |
| code\_mapping | Maps portal values to NOAH codes | domain, portal\_value, noah\_code, effective\_from, effective\_to |
| template\_version | Versions each import and export layout | name, version, status, approved\_by |

Known differences to handle (from UAT review): dates written yyyy-mm-dd on the paper BIS and mm/dd/yyyy in NOAH; TIN formats; text values versus coded values (gender, civil status, nationality); the paper BIS combines spouse and co-borrower while NOAH keeps Spouse and Co-Buyer separate; NOAH fields with no BIS source (salutation, occupation, reason for buying, source of awareness, desired property).

### 6.6 Errors and duplicates

- A unique key on batch ID and record ID stops the same record being exported twice in a batch.
- Rejected rows keep NOAH's reason and return to Under review or Returned as the workflow requires.
- Failed batches never partially apply: an import either completes with a clear count or rolls back \[CONFIG\].

### 6.7 Exchange security

Encrypted storage of files, checksum verification, restricted access by role, no personal data in file names, retention \[PENDING\], every export and import in the audit log.

### 6.8 Sequencing with NOAH go-live

The portal does not wait for NOAH to launch. The export target is configurable so it can follow the systems in use at the time. Production integration starts only after master data, mappings, validation, security and reconciliation pass testing and Finance, Sales Admin, IT and the NOAH team sign off (DEC-45).

### 6.9 Proposed exchange layout (pending NOAH templates)

Everything here is a proposal for the NOAH technical discovery session. The real layout is NOAH's. The portal adapts to it through the mapping tables in 6.5.

**Export file (portal to NOAH)**

| Item | Proposal |
| --- | --- |
| Format | UTF-8 CSV or Excel, one header row, one row per record, one record type per file |
| File name | Type, batch ID and date only, for example RES\_EXPORT\_{batchId}\_{yyyymmdd}. No names or other personal data |
| Batch header | Batch ID, creator, created time, template version, row count, checksum |
| Dates and codes | Held in ISO format and portal values internally. Converted to NOAH's date format and NOAH codes through the mappings at export |

| Field group | Contents |
| --- | --- |
| Identifiers | Portal reservation number, portal transaction ID, NOAH unit ID, NOAH customer ID (if known), NOAH seller ID of the credited seller |
| Principal buyer | Name parts, date of birth, civil status, nationality, contact details, TIN and ID details (restricted, per 6.7) |
| Co-buyer, spouse, attorney-in-fact | Separate blocks, as NOAH keeps spouse and co-buyer separate |
| Residence, employment and income | Per the stage 2 eBIS |
| Reservation terms | Scheme, price reference, reservation fee, computation version |
| Documents | Delivery method PENDING: references or files |
| Status and attribution | Portal status, decision date, attribution ID and credited seller |

**Import result file (NOAH to portal)**

| Field | Contents |
| --- | --- |
| Portal transaction ID | Matches the exported row |
| NOAH reference ID | Official record identifier |
| Result | Accepted or rejected |
| NOAH message | Reason for rejection, kept as received |
| NOAH status and as-of time | Status the portal displays with its time |

**Inbound master data** arrives in four files: sellers (with NOAH IDs), projects, units (identity, area, price reference, status, as-of time) and code tables.

### 6.10 Questions for the NOAH technical discovery session

1. Is an API available, under what contract and security terms, and with what limits and test environment?
2. What import template or process do Data Check and Load Details support, and will its layout stay stable until go-live?
3. Which fields are mandatory at reservation and which can be completed later?
4. What are the code tables (gender, civil status, nationality, occupation, source of income and others), and can the portal load them on a schedule?
5. What do the unseen B0301 tabs contain (contact, address, employment, income, spouse, co-buyer, attorney-in-fact)?
6. What hold and expiry values are configured (B08, B14), and do they carry into go-live?
7. When is the configuration freeze, and how are later changes controlled?
8. How does NOAH identify duplicate customers, and which identifiers does it match on?
9. Does NOAH have a field for the credited seller, and how will it use it?
10. How should buyer documents reach NOAH: files, links, or not at all?
11. Which NOAH seller, project and unit IDs are stable enough to use as keys?
12. Who is the NOAH support contact for UAT, and what access will the portal team get?
## Part 7. Database design and data dictionary

This is a preliminary design (TECH). The attribution and identity tables are specified column by column because they carry the new rules. Other tables list their key columns and are expanded into full definitions in the design phase. The attribution part of the entity relationship diagram is Figure 3.

**Figure 3. Attribution data model (key tables and columns only)**

```mermaid
erDiagram
  SELLERS ||--o{ SELLER_REFERRAL_CODES : "has"
  SELLER_REFERRAL_CODES ||--o{ REFERRAL_TOUCHES : "scanned as"
  SELLER_REFERRAL_CODES ||--o{ SELLER_QR_ASSETS : "rendered as"
  BUYERS ||--o{ BUYER_CONTACTS : "reachable by"
  BUYERS ||--o{ REFERRAL_TOUCHES : "linked after OTP"
  BUYERS ||--o{ BUYER_ATTRIBUTIONS : "attributed through"
  SELLERS ||--o{ BUYER_ATTRIBUTIONS : "owns"
  REFERRAL_TOUCHES ||--o| BUYER_ATTRIBUTIONS : "origin of"
  EXCLUSIVITY_POLICIES ||--o{ BUYER_ATTRIBUTIONS : "governs"
  BUYER_ATTRIBUTIONS ||--o{ ATTRIBUTION_EVENTS : "history"
  BUYER_ATTRIBUTIONS ||--o{ ATTRIBUTION_DISPUTES : "may have"
  BUYER_ATTRIBUTIONS ||--o| RESERVATIONS : "locked to"
  BUYERS ||--o{ RESERVATIONS : "applies for"
  SELLERS ||--o{ RESERVATIONS : "credited on"
  UNITS ||--o{ RESERVATIONS : "reserved by"
  BUYERS ||--o{ DUPLICATE_FLAGS : "flagged"
  SELLER_REFERRAL_CODES {
    uuid id PK
    text code UK
    enum status
  }
  BUYER_ATTRIBUTIONS {
    uuid id PK
    uuid buyer_id FK
    uuid seller_id FK
    enum status
    timestamptz expires_at
    int extension_count
  }
  RESERVATIONS {
    uuid id PK
    uuid credited_seller_id FK
    uuid attribution_id FK
    enum status
  }
```

### 7.1 Principles

- Normalised internal model. NOAH's structure is reached through mapping tables, never copied.
- UUID primary keys; created and updated timestamps on every table; a version column for optimistic concurrency on editable records.
- Append-only tables for events (touches, attribution events, status history, audit log).
- Policies and templates are versioned rows, and each record stores the version it used.
- Database constraints, not only application code, enforce the rules that must never break.

**Sensitivity classes:** C1 internal; C2 personal; C3 sensitive personal or restricted (government IDs, TIN, civil status, income, signatures, ID images). The DPO confirms the final classification.

### 7.2 Identity, access and sellers

| Table | Column | Type | Key | Required | Default or validation | Class |
| --- | --- | --- | --- | --- | --- | --- |
| users | id | uuid | PK | Yes | generated | C1 |
| users | email | citext | Unique | Yes | lowercase, valid format | C2 |
| users | password\_hash | text |  | Yes | strong hash | C3 |
| users | mfa\_secret\_enc | text |  | No | encrypted | C3 |
| users | status | enum |  | Yes | active, locked, disabled | C1 |
| roles, permissions, user\_roles, role\_permissions | id, name, code, user\_id, role\_id | uuid, text | PK, FKs | Yes | unique (user\_id, role\_id) | C1 |
| sellers | id | uuid | PK | Yes | generated | C1 |
| sellers | user\_id | uuid | FK users, unique | Yes |  | C1 |
| sellers | noah\_seller\_id | text | Unique | No | set after import | C1 |
| sellers | display\_name | text |  | Yes |  | C2 |
| sellers | mobile\_e164, email\_normalized | text |  | Yes | used for the self-referral check | C2 |
| sellers | status | enum |  | Yes | active, suspended, inactive | C1 |
| sellers | joined\_on, left\_on | date |  | Yes, No | left\_on is not before joined\_on | C1 |
| seller\_project\_access | seller\_id, project\_id | uuid | PK (both), FKs | Yes |  | C1 |

### 7.3 Referral, buyers and attribution

| Table | Column | Type | Key | Required | Default or validation | Class |
| --- | --- | --- | --- | --- | --- | --- |
| seller\_referral\_codes | id | uuid | PK | Yes |  | C1 |
| seller\_referral\_codes | seller\_id | uuid | FK sellers | Yes |  | C1 |
| seller\_referral\_codes | code | text | Unique (case-insensitive) | Yes | format from config, non-guessable | C1 |
| seller\_referral\_codes | status | enum |  | Yes | active, retired, revoked. One active code per seller (partial unique index) | C1 |
| seller\_referral\_codes | retired\_at, retired\_reason | timestamptz, text |  | No | reason required when retired | C1 |
| seller\_qr\_assets | id, referral\_code\_id, format, template\_version, storage\_key | uuid, text | PK, FK | Yes | QR holds the URL only | C1 |
| referral\_touches | id | uuid | PK | Yes | append-only | C1 |
| referral\_touches | referral\_code\_id, seller\_id | uuid | FKs | Yes |  | C1 |
| referral\_touches | buyer\_id | uuid | FK buyers | No | set after verified registration | C2 |
| referral\_touches | session\_hash, ip\_hash, ua\_hash | text |  | No | hashed, not raw | C2 |
| referral\_touches | source, outcome, occurred\_at | enum, enum, timestamptz |  | Yes | source qr or url | C1 |
| buyers | id | uuid | PK | Yes |  | C1 |
| buyers | status | enum |  | Yes | prospect, registered, applicant, confirmed, inactive | C1 |
| buyers | first\_name, middle\_name, last\_name, suffix | text |  | Yes (suffix, middle optional) | trimmed, normalised copy in name\_normalized | C2 |
| buyers | date\_of\_birth | date |  | Stage 2 | adult at submission | C3 |
| buyers | noah\_customer\_id | text | Unique | No | set after NOAH import | C2 |
| buyers | merged\_into\_id | uuid | FK buyers | No | soft merge pointer | C1 |
| buyers | created\_via | enum |  | Yes | referral, seller\_started, admin | C1 |
| buyer\_contacts | id, buyer\_id | uuid | PK, FK | Yes |  | C1 |
| buyer\_contacts | type | enum |  | Yes | mobile, email | C1 |
| buyer\_contacts | value\_normalized | text |  | Yes | E.164 phone or lowercase email | C2 |
| buyer\_contacts | verified\_at | timestamptz |  | No | OTP or email confirmation | C1 |
| buyer\_contacts | status | enum |  | Yes | active, replaced. Unique on (type, value\_normalized) where verified and active | C1 |
| buyer\_attributions | id | uuid | PK | Yes |  | C1 |
| buyer\_attributions | buyer\_id, seller\_id | uuid | FKs | Yes |  | C1 |
| buyer\_attributions | project\_id | uuid | FK | No | used when scope is per project | C1 |
| buyer\_attributions | status | enum |  | Yes | active, locked, disputed, expired, released, transferred. Partial unique index: one of active, locked, disputed per buyer (or per buyer and project) | C1 |
| buyer\_attributions | started\_at, expires\_at | timestamptz |  | Yes | expires\_at after started\_at | C1 |
| buyer\_attributions | origin\_touch\_id | uuid | FK referral\_touches | No |  | C1 |
| buyer\_attributions | locked\_reservation\_id | uuid | FK reservations | No | set when locked | C1 |
| buyer\_attributions | policy\_version\_id | uuid | FK exclusivity\_policies | Yes |  | C1 |
| buyer\_attributions | extension\_count | int |  | Yes | default 0, below the configured limit | C1 |
| attribution\_events | id, attribution\_id | uuid | PK, FK | Yes | append-only | C1 |
| attribution\_events | event\_type | enum |  | Yes | created, extended, locked, unlocked, expired, released, transferred, disputed, resolved, corrected | C1 |
| attribution\_events | from\_seller\_id, to\_seller\_id | uuid | FKs | No |  | C1 |
| attribution\_events | actor\_user\_id, approver\_user\_id | uuid | FKs | Yes, No | approver required when policy demands | C1 |
| attribution\_events | reason\_code, reason\_text | enum, text |  | Yes | reason mandatory for overrides | C2 |
| attribution\_events | occurred\_at, details | timestamptz, jsonb |  | Yes |  | C1 |
| exclusivity\_policies | id, version, effective\_from, effective\_to, rules, status, approved\_by, approved\_at | uuid, int, timestamptz, jsonb | PK | Yes | rules hold periods, grace, scope and per-state behaviour | C1 |
| attribution\_disputes | id, buyer\_id, claimant\_seller\_id, incumbent\_seller\_id, opened\_by, opened\_at, status, resolution, resolved\_by, resolved\_at | uuid, enum, text | PK, FKs | Yes, resolution and resolver on close |  | C2 |
| registration\_drafts | id, mobile\_normalized, referral\_code\_id, payload\_enc, expires\_at, verified\_at | uuid, text | PK, FK | Yes | encrypted payload, auto-deleted at expiry | C2 |
| duplicate\_flags | id, buyer\_id, matched\_buyer\_id, tier, status, reviewed\_by | uuid, enum | PK, FKs | Yes |  | C2 |

### 7.4 Projects, inventory and reservations

| Table | Key columns | Constraints and notes | Class |
| --- | --- | --- | --- |
| projects | id, name, location, status, noah\_project\_id | Unique noah\_project\_id | C1 |
| units | id, project\_id, block, lot, area\_sqm, house\_model, lot\_classification, status, price\_reference, noah\_unit\_id, status\_as\_of | Unique (project\_id, block, lot); status from the DEC-09 list; as-of time required | C1 |
| map\_assets, lot\_geometries | id, project\_id, asset version, width, height, checksum; unit\_id, map\_asset\_id, polygon (GeoJSON), verified\_by, status | One polygon per unit per version | C1 |
| reservations | id, reservation\_no, buyer\_id, credited\_seller\_id, attribution\_id, unit\_id, status, scheme, submitted\_at, decided\_at, noah\_reference\_id, version | Unique reservation\_no and noah\_reference\_id. Partial unique index: one active reservation (Approved or Reserved, plus holds if used) per unit | C2 |
| reservation\_status\_history | id, reservation\_id, from\_status, to\_status, actor, reason, at | Append-only | C1 |
| unit\_status\_history | id, unit\_id, from\_status, to\_status, source, reservation\_id, at | Records Re-Opened events | C1 |
| buyer\_links | id, reservation\_id, token\_hash, status, expires\_at, used\_at, revoked\_at | Token stored only as a hash; one active link per reservation | C2 |

### 7.5 BIS, documents, signing and payments

| Table | Key columns | Constraints and notes | Class |
| --- | --- | --- | --- |
| bis\_template\_versions | id, version, field\_definitions, status, approved\_by | Immutable once published | C1 |
| bis\_records | id, reservation\_id, buyer\_id, template\_version\_id, stage, data (encrypted fields for TIN and IDs), submitted\_at, pdf\_document\_id | One current record per reservation and stage; older versions kept | C3 |
| bis\_parties | id, bis\_record\_id, role (principal, co-buyer, spouse, attorney-in-fact), personal and employment fields | Conditional sections | C3 |
| buyer\_documents | id, reservation\_id, doc\_type, status, current\_version\_id |  | C3 |
| document\_versions | id, document\_id, storage\_key, sha256, size, mime, uploaded\_at, scan\_status | Never overwritten | C3 |
| signatures | id, document\_id, signer\_buyer\_id, method, signature\_image\_key, signed\_at, ip\_hash, otp\_verified, document\_sha256 | Hash binds the signature to the exact file | C3 |
| consent\_records | id, buyer\_id, purpose, notice\_version, given\_at, channel, withdrawn\_at |  | C2 |
| computation\_templates, computation\_versions, computation\_results | id, rules (jsonb), version, status, approved\_by; inputs, outputs, version\_id | Results never change after saving | C1 |
| payments, payment\_events | id, reservation\_id, method, amount, reference, receipt\_no, status, verified\_by | Only if DEC-22 allows | C2 |

### 7.6 Platform, integration and audit

| Table | Key columns | Notes | Class |
| --- | --- | --- | --- |
| audit\_log | id, actor, role, action, entity\_type, entity\_id, before, after, reason, ip\_hash, at | Append-only; no update or delete rights for the application | C2 |
| config\_settings | key, value, scope, version, changed\_by, effective\_from | Versioned; every change is audited | C1 |
| master\_data\_domains, master\_data\_values | domain, code, label, noah\_code, effective dates | Synced from NOAH where possible | C1 |
| notification\_outbox, notification\_log | id, event, channel, template\_version, recipient\_ref, status, attempts | No personal details in message payload logs | C2 |
| export\_batches, export\_rows | id, template\_version, created\_by, checksum, status; batch\_id, record\_id | Unique (batch\_id, record\_id) | C2 |
| import\_batches, import\_rows | id, file\_hash, status, counts; row\_number, result, error | Duplicate file hash warning | C2 |
| reconciliation\_items | id, portal\_ref, noah\_ref, difference\_type, status, resolved\_by |  | C1 |
| field\_mapping, code\_mapping, template\_version | See Part 6 |  | C1 |
| idempotency\_keys | key, scope, request\_hash, response, expires\_at | Stops duplicate submissions | C1 |

### 7.7 Constraints that prevent duplicates and conflicts

- One Active, Locked or Disputed attribution per buyer.
- One verified, active contact value per type across all buyers.
- One active reservation per unit; approval re-checks inside the same transaction.
- Unique reservation number, NOAH reference, and export batch record.
- Allowed status values enforced by database checks; transitions made through one controlled function.
- Optimistic concurrency (version column) on reservations, attributions and configuration.

### 7.8 Where data lives

| Category | Data |
| --- | --- |
| Stored directly in the portal | Users, roles, sellers, referral and attribution data, prospects, drafts, BIS data, documents, signatures, workflow history, notifications, audit log, configuration, mappings, exchange batches |
| Referenced from outside | NOAH seller, customer, project and unit IDs; NOAH reference numbers; official receipt numbers if payments stay in NOAH or accounting |
| Synchronised with NOAH | Sellers, projects, units, price references, code tables (in); approved reservations, customer drafts, credited seller (out); NOAH IDs and statuses (in) |

### 7.9 Retention schedule skeleton

Periods are PENDING (DEC-43). The DPO and Legal fill them in. The structure is here so the retention job (M12) can be built against it.

| Record type | Examples | Period | Disposal | Owner |
| --- | --- | --- | --- | --- |
| Unverified registration drafts | registration\_drafts | \[SAMPLE 30 days\], as in 5.10 | Automatic delete | DPO |
| Prospects with no reservation | buyers, buyer\_contacts, touches | PENDING | Delete or anonymise | DPO |
| Rejected, cancelled and expired reservations | reservations, BIS, documents | PENDING | Secure deletion after the period | DPO, Legal |
| Approved and completed reservations | reservations, BIS, signatures, documents | PENDING, likely longest | Per Legal and tax requirements | Legal, Finance |
| Referral touches | referral\_touches (hashed) | PENDING, short | Automatic delete | DPO |
| Attribution events and disputes | attribution\_events, attribution\_disputes | Same as the related reservation or buyer | Follows parent | Sales Admin |
| OTP records and notification logs | otp records, notification\_log | PENDING, short | Automatic delete | IT |
| Audit log | audit\_log | Never shorter than the longest related record | Archive then delete | Auditor, DPO |
| Exchange files and logs | export and import batches | PENDING | Secure deletion | IT, NOAH team |
| Backups | Database and file backups | Defined cycle | Expire with the cycle. Deleted data can persist in backups until they expire, which the DPO must accept in writing | IT |

Legal holds suspend deletion for named records until released.
## Part 8. System workflows

### 8.1 Referral to reservation

**Figure 4. Referral to reservation sequence**

```mermaid
sequenceDiagram
  autonumber
  actor P as Prospect
  participant W as Portal web
  participant S as Server
  participant O as SMS provider
  actor Sel as Seller
  actor Adm as Admin
  participant N as NOAH
  P->>W: Scan QR or open referral URL
  W->>S: Resolve code
  S-->>W: Landing page, privacy notice
  S->>S: Write referral touch (no personal data)
  P->>W: Name, mobile, consent
  W->>S: Register
  S->>O: Send OTP
  P->>W: Enter OTP
  S->>S: Identity match, create prospect and Active attribution
  S-->>Sel: Masked referral appears
  Sel->>S: Start reservation for available lot
  S->>S: Attribution Locked, issue secure link
  S-->>P: Email and SMS with link
  P->>S: eBIS, documents, signature, submit
  Adm->>S: Review, conflict check, approve
  S->>S: Unit Reserved, credited seller fixed
  S->>N: Export batch (file now, API later)
  N-->>S: NOAH reference ID, statuses
  S->>S: Reconcile and update exchange status
```

1. Buyer scans the QR code or opens the referral URL; a touch is logged.
2. Buyer registers and verifies the mobile number; identity check runs; attribution is created or refused.
3. The seller sees the new referral (masked) and, in the same app, starts a reservation for an available lot. At this point the attribution becomes Locked.
4. The system issues a secure link; the buyer completes the eBIS, uploads documents and signs.
5. The buyer submits and the reservation moves to Submitted. The attribution stays Locked.
6. Admin reviews, then Approves, Returns or Rejects.
7. On approval the unit becomes Reserved after the conflict and eligibility check; the credited seller is fixed on the reservation.
8. The reservation is exported to NOAH; the NOAH reference is imported and the exchange status updates.

### 8.2 Reservation lifecycle

Draft, Awaiting buyer, Submitted, Under review, Returned for correction, Approved or Reserved, Rejected, Cancelled, Expired, Completed (DEC-08). Unit effects follow Section 7.3 of the baseline: Draft none; Awaiting buyer none or On-Hold (DEC-14); Approved Reserved; Rejected, Cancelled and Expired return the unit to Available and log Re-Opened; Completed needs NOAH confirmation. Hold and expiry timers use the two-timer pattern (temporary hold, then completion period) with values from NOAH B08 and B14 once confirmed.

**Figure 5. Reservation lifecycle (DEC-08)**

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> AwaitingBuyer: seller sends link
  Draft --> Cancelled: seller cancels
  AwaitingBuyer --> Submitted: buyer submits
  AwaitingBuyer --> Cancelled: seller or admin cancels
  AwaitingBuyer --> Expired: link or hold lapses
  Submitted --> UnderReview: admin takes it
  UnderReview --> Returned: return for correction
  Returned --> Submitted: buyer resubmits
  Returned --> Expired: correction window lapses
  UnderReview --> Approved: approve after checks
  UnderReview --> Rejected: reject with reason
  Approved --> Cancelled: authorised cancel
  Approved --> Expired: completion period lapses
  Approved --> Completed: NOAH confirmation
  Rejected --> [*]
  Cancelled --> [*]
  Expired --> [*]
  Completed --> [*]
  note right of Approved
    Approved / Reserved sets the unit to Reserved.
    It does not mean Sold (DEC-11).
  end note
```

### 8.3 Admin review and approval

1. Open the queue and take a reservation; the system marks it Under review.
2. Check buyer data against documents; accept or reject each document with a reason.
3. Run the conflict and eligibility check.
4. Choose Approve, Return for correction or Reject; confirm in the dialog.
5. The system records the decision, updates statuses, queues notifications and prepares the export.

### 8.4 NOAH exchange cycle

1. Admin selects approved reservations and generates an export after validation.
2. The file goes to NOAH through the agreed channel.
3. NOAH results are uploaded, previewed and applied; reference IDs and statuses are stored.
4. Reconciliation lists differences for review.

**Figure 6. NOAH exchange cycle (file exchange, Phase 1)**

```mermaid
flowchart LR
  A[Approved reservations] --> B[Validate required fields,<br/>codes, duplicates, status]
  B -- errors --> A
  B --> C[Export batch<br/>CSV or Excel, NOAH template]
  C --> D[Delivered to NOAH<br/>agreed channel]
  D --> E[NOAH loads or rejects rows]
  E --> F[Import result file]
  F --> G[Preview, validate, approve]
  G --> H[Apply: store NOAH IDs and statuses]
  H --> I[Reconcile portal vs NOAH]
  I -- differences --> J[Reconciliation list<br/>reviewed, never silently fixed]
  I -- match --> K[Reconciled]
  E -. rejected rows .-> L[Return to review with NOAH reason]
```

### 8.5 Attribution expiry and dispute

1. A daily job finds attributions expiring within the warning windows and sends notices.
2. At expiry the attribution is set to Expired and the buyer becomes eligible.
3. Either seller, or an admin, can open a dispute at any time before expiry or approval; timers and transfers freeze.
4. An admin reviews evidence (touch log, registration time, buyer statement), records a decision and reason, and the system applies it.

### 8.6 Buyer link lifecycle

1. The seller starts a reservation. The system issues one link with a random token. Only a hash of the token is stored.
2. The link goes to the buyer by email and SMS. The messages contain the link and no personal details.
3. The buyer opens the link. The system validates it, and, if step-up is on, asks for an OTP before showing any personal data.
4. The buyer works in stages. The draft is saved and can be resumed after re-verification, including on another device.
5. Resending a link revokes the old one. Expiry, use after submission, and revocation all show the same generic page with a Contact seller action.
6. If the admin returns the reservation, a fresh link or the same link is re-enabled for the returned items only \[CONFIG\].

### 8.7 Seller onboarding and offboarding

**Onboarding.** Seller imported from NOAH or created by admin, then account and MFA set up, project access assigned, referral code and QR issued, training completed, status set to active.

**Offboarding.** Seller set to inactive, access removed the same day, referral code retired (scans show a neutral page and create an unassigned lead), prospect attributions follow the policy in DEC-35, locked and confirmed records keep historical credit, and an admin review list is produced for bulk reassignment.

### 8.8 Data subject request

1. The request is received (by the buyer, seller, or through the DPO) and logged in the request tracker with a due date.
2. The requester's identity is verified.
3. All records are located: buyer, contacts, drafts, touches, documents, signatures, attribution events.
4. The DPO decides what can be given, corrected or deleted. Legal retention and holds may block deletion, and the reason is recorded.
5. The action is carried out and audited. The response is sent.

### 8.9 Inventory import and map update

1. Admin uploads the NOAH unit file. The system shows a preview of differences against current data.
2. Admin approves. Changes apply, the as-of time updates and unit status history records each change.
3. A new lot or a changed lot area flags its polygon for review. Geometry changes need the named verifier, and the new version replaces the old only after sign-off.
4. Open maps receive the change through the live stream, or on the next refresh.
## Part 9. Roles and permission matrix

### 9.1 Permission matrix

Roles: **Seller**; **Buyer** (link-scoped, no account); **Reservation Admin** (Sales Admin); **Finance Reviewer**; **System Admin** (IT); **Auditor or DPO** (read-only); **Integration service** (machine account). Principles: least privilege, project scoping for sellers, separate duties, second approval for ownership changes, quarterly access reviews.

| Capability | Seller | Buyer | Reservation Admin | Finance | System Admin | Auditor or DPO | Integration service |
| --- | --- | --- | --- | --- | --- | --- | --- |
| View Inventory Map | Assigned projects | No | Yes | Yes | Yes | Read | No |
| View lot details and price reference | Where authorised | No | Yes | Yes | Yes | Read | No |
| Start a reservation | Available lots | No | Exception, logged | No | No | No | No |
| Submit eBIS and documents | No | Own link only | Assist, logged | No | No | No | No |
| View buyer personal details | Masked fields only (DEC-34) | Own | Yes | Payment-related | No content access | Read, logged | No |
| Review and decide reservations | No | No | Yes | No | No | No | No |
| Verify payments | No | No | If delegated | Yes | No | No | No |
| View own QR code and link | Yes | No | All sellers | No | Yes | No | No |
| View referred buyers | Own, masked | No | All | No | No | Read | No |
| Open a dispute | Yes, own referrals | No | Yes | No | No | No | No |
| Extend, release attribution | No | No | Yes, with reason | No | No | No | No |
| Transfer or correct attribution | No | No | Yes, second approver | No | No | No | No |
| Resolve disputes | No | No | Yes | No | No | Read | No |
| Manage sellers and referral codes | No | No | Onboard, suspend, request code replacement | No | Approve code replacement | Read | No |
| Manage projects, units and imports | No | No | Yes | No | Technical support | Read | Imports through approved batches |
| Draw lot geometry | No | No | Yes | No | Yes | No | No |
| Sign off lot geometry (verifier) | No | No | Named verifier only | No | No | No | No |
| Manage project documents | No | No | Yes | Computation sheets | No | Read | No |
| Edit business configuration | No | No | Limited | Computation only | Technical settings | No | No |
| Manage users and roles | No | No | Sellers only | No | Yes | No | No |
| Run exports and imports | No | No | Yes | Read | Yes | No | Runs approved jobs only |
| Run and review reconciliation | No | No | Yes | Read | Yes | Read | Writes reconciliation items |
| Download computation | Where authorised | No | Yes | Yes | No | No | No |
| View reports | Own | No | All operational | Financial and payment | Technical | All, read | No |
| View audit log | Own activity | No | Yes | No | Yes | Yes | No |
| Handle data subject requests | No | Request only | Assist | No | Execute technical steps | Oversee | No |

### 9.2 Separation of duties

| Rule | Reason |
| --- | --- |
| The approver of a transfer or correction is never the person who requested it | Prevents one person changing ownership alone |
| A person who edits a sensitive setting cannot be its only approver | Prevents unreviewed policy changes |
| The person who draws a lot polygon is not the one who signs it off | Boundary accuracy needs a second pair of eyes |
| The person who uploads a NOAH import file is not the only approver of its application \[CONFIG\] | Prevents unreviewed bulk changes |
| Payment verification is done by Finance, not by the admin who approves the reservation, unless delegated and logged | Separates approval from money handling |
| System Admin can run the platform but cannot read buyer content | Operations access is not business access |
| A staff member who is also a registered seller cannot decide disputes or transfers involving their own referrals | Conflict of interest |
| No role can edit or delete audit log entries | Evidence must stay intact |
## Part 10. Security, governance and compliance plan

| Area | Requirement |
| --- | --- |
| Access control | Role-based access with least privilege, project scoping, object-level checks on every request, named accounts only, no shared logins |
| Authentication and sessions | MFA for admins and optionally sellers; HTTP-only, secure, same-site cookies; idle timeout \[SAMPLE 15 minutes for admin, 30 for sellers\]; lockout after repeated failures; strong password rules |
| OTP security | Six-digit one-time codes, stored hashed, valid \[SAMPLE 5 minutes\], single use, maximum \[5\] attempts, resend cooldown \[60 seconds\], limits per number, device and network, daily cap per number, no OTP in logs, protection against SMS pumping abuse |
| Encryption | TLS in transit; encrypted disks and database backups; field-level encryption for TIN, ID numbers and similar; keys held outside the code, with rotation |
| Personal information | Collect only what is needed per stage; mask by default; role-based views; privacy notice and consent records; process for access, correction and deletion requests |
| Document storage | Private storage, antivirus scan, signed short-lived download links, access logged, optional watermark on viewed IDs |
| Signed document integrity | SHA-256 hash of each signed file, timestamp, stored signature evidence, immutable versions |
| Audit trails | Append-only audit log for logins, views of sensitive records, decisions, attribution events, configuration changes, exports and imports |
| Backup and recovery | Encrypted off-site backups, point-in-time recovery, restore tests at least \[quarterly\], documented recovery steps, targets from 3.7 |
| Vulnerability management | Dependency and container scanning, static and dynamic testing, patch windows by severity, independent penetration test before launch and after major changes |
| Secure development | Threat modelling per module, code review, secret scanning, OWASP ASVS as the checklist, software bill of materials |
| API security | Authentication on every endpoint, schema validation, rate limits, idempotency keys, restrictive CORS, no sensitive data in URLs |
| Retention and deletion | Written schedule for completed, cancelled, rejected and expired reservations, prospects and unverified drafts; secure disposal. Periods PENDING (Q-10) |
| Incident response | Documented plan, named roles, triage levels, evidence preservation, breach assessment and notification steps; the DPO confirms the legal notification timelines |
| Access reviews | Quarterly review of all accounts and roles; immediate removal for leavers |
| Administrative accountability | Privileged actions logged; second approval for ownership changes; separation between those who configure and those who approve |
| Privacy by design on public pages | No third-party trackers on referral and buyer pages. Only essential cookies. Hashed device and network hints use a rotating salt and are kept for \[SAMPLE 90 days\]. A consent banner is needed only if non-essential cookies are ever added |
| Supplier risk | Data processing agreement, security questionnaire, service levels and an exit plan for every SMS, email, hosting, signing and payment provider |
| Secrets and keys | One secrets store. No secrets in code or repositories. Rotation schedule. A documented break-glass procedure with logging |
| Business continuity | A written manual fallback for when the portal is down (for example phone-in and paper capture), who may invoke it, and how records are entered afterwards |

**Needs approval from Legal, Compliance or the DPO**

1. Validity of electronic signatures under the Electronic Commerce Act (RA 8792) for the BIS, Termsheet and Reservation Agreement, and any wet-ink requirements (DEC-37).
2. Privacy notice and consent wording, lawful basis for prospect data collected through QR codes, and the retention schedule.
3. Privacy Impact Assessment as required by current National Privacy Commission rules.
4. Handling of sensitive data (TIN, IDs, civil status, income) and the hosting and cross-border position (DEC-38).
5. Data processing agreements with SMS, email, signing, payment and hosting providers.
6. Registration and reporting obligations to the National Privacy Commission and the breach protocol.
7. Anti-money-laundering and cash receipt obligations for real estate developers.
8. Seller agreement terms covering attribution, exclusivity, disputes and data use.

**Initial threat register** (to be extended by the per-module threat models)

| # | Threat | Main controls | Verified by |
| --- | --- | --- | --- |
| T-01 | Buyer link forwarded, guessed or replayed (R-07) | Long random token stored as a hash, expiry, one active link, optional OTP, generic errors, rate limits | 13.3 link tests |
| T-02 | Referral code enumeration | Non-guessable codes, check character, rate limits, identical neutral responses | 13.2 code abuse |
| T-03 | OTP pumping and SMS cost abuse | Per number, device and network limits, daily caps, bot challenge, cost alerts | 13.2 |
| T-04 | Seller gaming: self-referral, fake registrations, link sharing | Self-referral check, abuse flags, second approver, reports | 13.2 |
| T-05 | Insider misuse by an admin | Mandatory reasons, second approval, audit, sensitive-view logging, access reviews | Permission tests |
| T-06 | Seller or admin account takeover | MFA, lockout, session limits, alerts on new devices | Security tests |
| T-07 | Leak of ID images and documents | Private storage, signed short-lived links, encryption, access logs, optional watermark | Security tests |
| T-08 | Injection, cross-site scripting, broken access control | Validation, parameterised queries, output encoding, content security policy without inline scripts, CSRF tokens on every HTMX request, object-level checks | Scans, penetration test |
| T-09 | Tampered or wrong NOAH file | Checksum, preview, approval, rollback, role limits | 13.1 ERP tests |
| T-10 | Scraping of inventory and prices | Sign-in required, role scope, rate limits, no public listing | Penetration test |
| T-11 | Malicious upload | Type and size checks, antivirus scan, no execution, downloads from a separate origin | Security tests |
| T-12 | Backup loss or theft | Encrypted backups, separate keys, restore drills | 13.5 |
| T-13 | Compromised dependency | Pinned versions, scanning, software bill of materials, reviewed updates | Pipeline checks |
| T-14 | Missing permission check on a fragment or partial endpoint | One shared permission mixin with default deny, route inventory, a test for every route against every role (3.3.2, rule 1) | 13.1 permission and route tests |

## Part 11. UI/UX module and screen inventory

This part was checked against the wireframe PDF (BRN-UXF-001 v0.2, 122 pages) and the consolidated documentation. IDs follow the existing scheme (S seller, M map, B buyer, A administrator). Public referral screens use the new prefix **P** because R-01 to R-11 are already risk IDs.

### 11.1 Existing frames found in the wireframe PDF

| Area | Frames found | Gaps and notes |
| --- | --- | --- |
| Seller (mobile) | S-02 Home, S-03 Projects, S-04 Project details, S-05 (archived, replaced by the Inventory Map), S-06 Unit details and computation, S-08 Customer (individual, company, duplicate match), S-09 Reservation steps 1 to 4, S-10 Reservations, S-11 Reservation detail with Resend link and Message admin | No S-01 (sign-in) and no S-07. No leads (G-01), QR or referral screens |
| Inventory Map (desktop and mobile) | M-01 Project selection, M-02 to M-04 map views and lot details for all five statuses, M-05 computation (current and expired), M-06 file cards and download preview, M-07 location plan and model images, M-08 assistant states, M-09 system states, M-10 | Lot shapes are illustrative (W-14). The assistant frames are optional (W-11) |
| Buyer (mobile) | B-01 Complete your reservation (access check TBD, prototype states for expired, used and denied links), B-02 Buyer information (steps 1 and 2), B-03 Upload documents, B-05 Pay reservation fee (TBD), B-06 Review and submit, B-07 states (submitted, expired, used, denied), W-01 Buyer status page (TBD) | No B-04. B-02 is far shorter than the BIS. No signing, no OTP, no stage 2 sections |
| Administrator (desktop) | A-02 Reservation queue with filters and the full navigation list, A-03 Review with document accept or reject (reason required), approve, return and reject dialogs, decision preview and concurrent-edit warning | No A-01, no dashboard, and no screens behind most navigation items |

Corrections to earlier documents: the PDF does contain buyer and admin frames (Appendix A of the consolidated documentation says none were seen). The PDF cover still lists Sold / Booked as a reservation status, which conflicts with DEC-11 and C-01 and must be removed in the next Figma update.

### 11.2 New or changed screens required by this blueprint

| Area | Screens |
| --- | --- |
| Shared and access | S-01 Seller sign-in, MFA and password reset (new). A-01 Admin sign-in and MFA (new). X-01 Shared pages: session expired, permission denied, not found, maintenance, unexpected error with reference code |
| Seller | S-07 Profile and settings (new, FR-S3). S-12 My QR code and referral link. S-13 Referral dashboard. S-14 Referred buyer detail (masked). S-15 Seller performance. S-16 Notifications. G-01 Leads list and detail (now MVP) |
| Public referral | P-01 Referral landing. P-02 Registration form and consent. P-03 OTP verification. P-04 Registration result states (confirmed, already registered, invalid or retired code, error). P-05 Resume registration |
| Buyer link flow | B-02 split into stage 1 reservation minimum and stage 2 eBIS sections (principal, co-buyer or spouse, residence, employment and income, attorney-in-fact). B-03 documents. B-04 signing (new). B-05 payment instructions (kept as TBD). B-06 review and submit. B-07 states, plus an OTP step-up screen |
| Admin | A-04 Buyers list and detail. A-05 Duplicate review queue. A-06 Attribution management and history. A-07 Disputes. A-08 Seller management and codes. A-09 Projects and units. A-10 Map geometry editor. A-11 NOAH data management (exports, imports, reconciliation). A-12 Configuration console and policy versions. A-13 Reports. A-14 Audit log. A-15 Users and roles. A-16 Master data. A-17 Dashboard (new). A-18 Computation templates and versions (new). A-19 Project documents library (new). A-20 Notification templates and delivery log (new). A-21 Privacy requests and retention (new) |

### 11.3 Admin navigation mapped to screens

The wireframe navigation lists 14 items. Each now has a home:

| Navigation item (A-02) | Screens |
| --- | --- |
| Dashboard | A-17 |
| Reservation queue | A-02, A-03 |
| Reservations (all) | A-02 with all statuses, reservation detail |
| Sellers | A-08, A-06, A-07 |
| Customers | A-04, A-05 |
| Projects and inventory | A-09, A-10 |
| Pricing and computation | A-18 |
| Documents library | A-19 |
| Reports | A-13 |
| Notifications and templates | A-20 |
| NOAH data management | A-11, A-16 |
| Users and roles | A-15 |
| Audit log | A-14 |
| Settings | A-12, A-21 |

### 11.4 Design rules and update order

Design rules carry over: text plus icon for status, 44 px touch targets, TBD tags for unconfirmed items, no Live label, illustrative sample data only, mobile target 390 px, separate tracks for unit, reservation, payment, document and exchange status.

Suggested order for the next Figma update, so the proposal can be presented in a logical sequence:

1. Remove Sold / Booked from the cover legend and any counters.
2. Add the referral path: S-12, P-01 to P-05, then the seller's masked referral view (S-13, S-14).
3. Expand B-02 into the eBIS stages, add B-04 signing and the OTP step-up.
4. Add S-01, A-01 and the shared X-01 states.
5. Add the admin screens behind the navigation, starting with A-17, A-04, A-05, A-06 and A-11.
6. Add a prototype path for QR to reservation to approval, marked illustrative.
## Part 12. Software development roadmap

Phases follow dependencies. Effort figures are order-of-magnitude estimates in person-weeks, based on assumptions that must be re-estimated after Phase 0 and detailed design. They are not a quotation. Complexity: S small, M medium, L large, XL very large.

| Phase | Objectives and scope | Deliverables | Testing and acceptance | Dependencies and risks | Complexity and effort |
| --- | --- | --- | --- | --- | --- |
| 0. Discovery, audit and decisions | Requirements and process discovery; audit of Brooky and the NOAH Seller Portal; NOAH technical discovery; resolve DEC-30 to DEC-52 that block design; start the Privacy Impact Assessment; choose hosting and stack through ADRs | Validated requirements baseline, traceability matrix, ADRs, risk register, updated Charter | Walkthroughs with each owner; sign-off by Sponsor, Sales Admin, Finance, IT, DPO | Risks: R-02, R-03, R-04, unanswered decisions. Dependencies: owner availability | M. Business-driven, about 4 to 6 weeks elapsed |
| 1. Architecture, foundation and access | Detailed design; infrastructure and environments; CI/CD; database foundation; authentication, MFA, roles and permissions; audit log; configuration console skeleton | Running environments, pipeline, schema baseline, login, RBAC, audit, config service | Unit and permission tests; security baseline scan; restore test | Needs DEC-38 and DEC-39. Risk: infrastructure delays, skills gap | L. 8 to 12 |
| 2. Reference data, inventory and map | Import of sellers, projects, units and code tables; map assets; geometry editor; Inventory Map viewer; as-of times | Working map for pilot projects, import tooling | Map tests on real phones; data import reconciliation; AC-M1 to AC-M4 | Needs NOAH files, map images, DEC-25, DEC-26, DEC-42. Risk: poor image quality, boundary verification | L. 8 to 12 |
| 3. Sellers, QR referral and attribution | Seller onboarding; referral codes and QR; referral landing; OTP registration; identity matching; attribution engine; expiry job; admin extend, transfer, release; basic reports | Complete referral and attribution module (Part 5) | Concurrency, duplicate, expiry and permission tests (13.2); OTP delivery tests | Needs DEC-30 to DEC-35, DEC-40. Risks: policy changes, OTP delivery, privacy approval | L to XL. 10 to 14 |
| 4. Reservations, buyer link, eBIS and documents | Reservation workflow and statuses; holds and expiry; secure link; staged eBIS; document upload and scanning; signing (if approved); PDF generation | End-to-end buyer submission | AC-B1 to AC-B6; usability test with real buyers; document security tests | Needs DEC-14, DEC-15, DEC-31, DEC-37, DEC-43, DEC-44. Risks: form changes, signature approval | XL. 14 to 20 |
| 5. Administrator portal | Queue and review; approve, return, reject; conflict check; buyer and duplicate management; disputes; seller management; settings | Operational admin tools | AC-A1 to AC-A4; role tests; concurrency tests | Depends on phases 3 and 4. Risk: undefined approval workflow (Q-14) | L. 8 to 12 |
| 6. Computation and payments | Computation viewer and template engine; generated Reservation Application; payment references and verification if approved | Computation module | Finance-approved test cases match to the centavo | Needs DEC-22, DEC-24. Risk: formulas not agreed (R-08) | M. 4 to 8 |
| 7. NOAH integration | File export and import templates; mappings; validation; reconciliation; adapter interface; API client only if approved | Working exchange against NOAH UAT | Round-trip tests with invented data; error-case tests; sign-off | Needs NOAH templates and UAT access. Risk: NOAH changes before freeze | L. 8 to 12 |
| 8. Notifications and reporting | Templates, delivery log, reminders; operational and attribution reports | Notification and report modules | Delivery tests; report totals match source data | Needs DEC-40 | M. 4 to 6 |
| 9. Security and compliance testing | Penetration test; vulnerability fixes; load and recovery drills; PIA closure | Test reports, remediation record, compliance sign-offs | No open critical or high findings; recovery within targets | Needs completed features | M. 4 to 6 |
| 10. User acceptance and pilot | Scripts by role; pilot with a small seller group; training; migration of in-flight Brooky records | UAT sign-off, trained users | At least 95% of scripts pass; no open critical or high defects; sign-offs from Sales Admin, Finance, IT, NOAH team, DPO | Risk: adoption resistance (R-10), migration quality | M. 4 to 6 |
| 11. Production deployment | Cutover plan, parallel run with Brooky, rollback plan, go-live | Live platform | Smoke tests, reconciliation, rollback rehearsal | Needs DEC-45. Risk: cutover disruption (R-05) | S to M. 2 to 4 |
| 12. Monitoring and improvement | Support, monitoring, fixes; Release 2 items (e-signature, payments, status page or accounts, API, assistant) | Release notes, improvement backlog | Service targets met; defect trends | Brooky decommissioning only after reconciliation and rollback period (OBJ-01) | Ongoing |

**Indicative total for Release 1 (phases 1 to 11):** about 74 to 112 person-weeks. With a technical lead, three developers, one tester and a part-time designer, that is roughly 5 to 9 months after Phase 0. Phase 0 is business-driven and its duration depends on decisions.

**Suggested module ownership (for assigning developers)**

| Developer or team | Modules |
| --- | --- |
| Technical lead and platform | Phase 1, configuration, audit, deployment, security baseline |
| Developer A | Inventory, map, geometry editor, imports |
| Developer B | Sellers, referral, attribution, identity matching, reports |
| Developer C | Reservations, buyer link flow, eBIS, documents, signing |
| Developer D (shared) | Admin portal, NOAH exchange, notifications |
| QA and designer | Test plans, automation, UX specifications, usability testing |

After Phase 1, phases 2, 3 and 4 can run in parallel with interface contracts agreed first.

**Basis of the estimate.** The total above is raw effort. Elapsed time is effort divided by the team's real weekly capacity, which is lower than headcount because of meetings, support work and waiting for decisions. Using a focus factor of \[SAMPLE 70%\]:

| Team (full-time equivalents) | Effective person-weeks per week | Release 1 at 74 to 112 person-weeks |
| --- | --- | --- |
| About 5.5 (lead, three developers, tester, part-time designer) | 3.9 | About 19 to 29 weeks of pure capacity, or 4.4 to 6.7 months. The 5 to 9 months quoted above adds waits for decisions, reviews and ramp-up |
| About 3 | 2.1 | About 35 to 53 weeks, or 8 to 12 months |
| About 2 | 1.4 | About 53 to 80 weeks, or 12 to 18 months |

An in-house IT team that also runs daily support will have a lower focus factor. Team size is unconfirmed (DEC-51), so this table is a reason to settle it early, not a forecast.

**Release gates**

| Gate | When | Criteria |
| --- | --- | --- |
| G0 Baseline approved | End of Phase 0 | DEC-30 to DEC-35, DEC-38, DEC-39 and DEC-45 decided or owned with dates. Charter amended. Team and budget named. Privacy Impact Assessment started |
| G1 Foundation ready | End of Phase 1 | Environments, pipeline, access control, audit log and a successful restore test |
| G2 Feature complete | End of Phase 8 | All Release 1 modules in 2.4 meet their acceptance criteria. No open critical defects |
| G3 Release candidate | End of Phase 9 | Penetration test has no open critical or high findings. Recovery drill within RPO and RTO. Privacy Impact Assessment closed |
| G4 Pilot go or no-go | End of Phase 10 | User acceptance at least 95%. Sign-offs from Sales Admin, Finance, IT, NOAH team and DPO |
| G5 Production go or no-go | Phase 11 | Cutover checklist in Part 16 complete, rollback rehearsed |

**Definition of done** for any feature: code reviewed; automated tests passing; security checks passing; permissions covered by the matrix tests; audit events present; settings in the configuration console rather than code; accessibility checked; acceptance criteria demonstrated; traceability (Part 19) updated.
## Part 13. Testing and quality assurance plan

### 13.1 Strategy

| Test type | Scope | Measurable acceptance (SAMPLE) |
| --- | --- | --- |
| Unit | Business rules, normalisation, state machines, computation | At least 80% coverage on domain modules; every attribution and reservation transition covered |
| Integration | Module interfaces, database constraints, outbox, adapters | All critical paths automated and passing in CI |
| Routes and fragments | Route-level tests for every page and fragment, including negative and authorisation tests, plus contract tests from the OpenAPI definition for the JSON and integration endpoints | Every route has authorisation tests, fragments included. Zero unauthenticated access to protected data |
| Database | Migrations, constraints, backup and restore | Restore within the RTO; constraint tests pass |
| Permission | Role by capability matrix from Part 9, run automatically | Zero horizontal or vertical privilege escalation findings |
| Security | Static and dynamic scans, dependency scans, independent penetration test | No open critical or high findings at go-live |
| Performance and load | Peak concurrency from Q-08, map rendering, import size | 95th percentile under 2 seconds at peak; sustained twice the peak for 30 minutes with under 1% errors |
| Mobile responsiveness | 390 px phones, tablets, real device set | All primary flows usable without horizontal scrolling |
| Browser and PWA | Install, update, offline notice, caching rules, history snapshots, Android Chrome and iOS Safari, in-browser and installed | No personal data in any cache. The installed app behaves like the browser version. Payload budgets met (3.3.2) |
| Browser compatibility | Current and previous major versions of Chrome, Safari, Edge, Firefox; Android and iOS | No blocking defects |
| Data migration | In-flight Brooky records and reference data | 100% of sampled records match on key fields; no lost documents |
| ERP import and export | Round trips against NOAH UAT with invented data | All valid rows accepted; all error cases reported as specified |
| User acceptance | Scripts by role | At least 95% pass; sign-off by Sales Admin, Finance, IT, NOAH team, DPO |

### 13.2 Seller QR and exclusivity tests

| Scenario | Method | Pass criterion |
| --- | --- | --- |
| Simultaneous registrations | 50 parallel registrations of the same verified mobile through two or more sellers, repeated 100 times | Exactly one active attribution each run; no duplicate buyer; losers flagged |
| Duplicate variants | Phone formats (09xx, 9xx, +63 9xx), name case, accents, spaces, swapped middle names | Classified as designed; no automatic merge in any case |
| Expiry timing | Controlled clock tests with the scheduled job | Attribution expires within one job cycle of its time; warnings sent once; buyer never deleted |
| Expiry with an open reservation | Expire a timer while the reservation is Under review | Attribution stays Locked; no reassignment |
| Seller reassignment | Transfer, extension, release, correction | Each requires reason and approver where configured; one audit event each |
| Unauthorised ownership change | A seller calls attribution and referral endpoints of another seller | All attempts return a denial and are logged |
| Code abuse | Enumeration of invalid codes; repeated OTP requests | Rate limit triggers within the configured threshold; no code existence leak |
| Self-referral | Seller registers a buyer with the seller's own contact details | Blocked and flagged |
| Edge cases 1 to 13 | One automated scenario per case in 5.8 | All pass |
| Policy change | Change the exclusivity period in configuration | New attributions use the new period; existing ones keep their stored expiry; no release needed |
| QR scanning | Printed codes at the smallest approved size, ten phone models | At least 99% first-attempt scans |
| Registration on two devices | Start on device one, finish on device two after OTP | Data restored; attribution time equals verification time |

### 13.3 Reservation, inventory and buyer link tests

| Scenario | Method | Pass criterion |
| --- | --- | --- |
| Double approval of one unit | Two admins approve different reservations for the same unit at the same moment, repeated 100 times | Exactly one succeeds each run. The other is refused with a clear message |
| Imported Sold status | Import a file marking a unit Sold while a reservation is Under review | Approval is blocked and the conflict is shown to the admin |
| Stale versus fresh | Change a unit in the portal while an older NOAH file is imported | Differences appear in reconciliation. Nothing is silently overwritten |
| Link reuse and guessing | Reuse a submitted link, an expired link, a revoked link, and random tokens | All show the same generic page. No reservation data is returned. Attempts are rate limited and logged |
| Resend | Resend a link twice | Only the latest link works |
| Return and resubmit | Return a submission, edit as buyer, resubmit | History keeps both versions. Only returned items are editable |
| Hold and expiry timing | Controlled clock tests on temporary hold and completion period | Units return to Available and Re-Opened is logged at the right time |
| Malicious upload | Upload a disguised executable, an oversize file, an unsupported type | Rejected. Nothing is stored or executed |
| Export retry | Retry an export after a simulated timeout | One record in NOAH terms. The idempotency key prevents duplicates |
| Computation | Finance's approved test cases | Match to the centavo. A rule change creates a new version and leaves saved results unchanged |

### 13.4 Accessibility and usability tests

| Test | Scope | Pass criterion |
| --- | --- | --- |
| Automated accessibility scan | All public, buyer and seller screens | No critical violations against WCAG 2.2 AA |
| Keyboard and screen reader | Sign-in, reservation review, admin decision dialogs | Complete the task without a mouse |
| Contrast and status | All status badges | Meaning is clear without colour |
| Usability with real buyers | Stage 1 and stage 2 eBIS on a phone, five to eight participants | At least 80% finish unaided. Top issues fixed before the pilot |
| Usability with sellers | QR share, referral view, start reservation | Task times and errors recorded against targets set in Phase 0 |

### 13.5 Resilience and recovery tests

| Scenario (see 3.9) | Method | Pass criterion |
| --- | --- | --- |
| SMS provider failure | Block the provider in test | Links fall back to email. OTP failure is shown clearly. Alert raised |
| Scheduler stopped | Stop the worker across an expiry time, then restart | Expiry judged correctly from timestamps. Jobs catch up. No exclusivity extended |
| Storage unavailable | Disable storage during an upload | Drafts survive. Upload resumes later |
| Database restore | Restore to a point in time in a clean environment | Recovery within RPO and RTO. Data and constraints intact |
| NOAH unavailable | Withhold files for longer than the stale limit | Stale banner shown. Portal operations continue |

### 13.6 Test data, environments and defect severity

**Test data.** Invented data only. Production data is never copied down without masking. NOAH UAT receives invented records only.

**Entry and exit.** A phase starts testing when its features are code complete and reviewed. It exits when its acceptance criteria pass, no critical or high defect is open, and the traceability matrix (Part 19) shows each criterion executed.

| Severity | Definition | Example | Target response |
| --- | --- | --- | --- |
| S1 Critical | Data exposure, wrong ownership, double reservation, data loss | A seller can read another seller's buyers | Fix before any release |
| S2 High | A core flow is blocked with no workaround | Buyers cannot submit | Fix before pilot |
| S3 Medium | Defect with a reasonable workaround | Filter returns wrong order | Fix in the planned cycle |
| S4 Low | Cosmetic or minor | Text alignment | Backlog |
## Part 14. Configuration and decision register

### 14.1 How items are classified

| Class | Meaning | Where it appears |
| --- | --- | --- |
| A. Confirmed | Established by the Charter | Section 2.2, DEC-01 to DEC-06 |
| B. Proposed | Recommended here, awaiting approval | Parts 2 to 11 |
| C. Configurable placeholder | Changeable by an administrator without redevelopment | 14.2 |
| D. Pending business decision | Needs Management, Finance, Legal, Sales Admin, IT or NOAH confirmation | 14.3 |
| E. Technical decision | Needs architecture evaluation or developer validation | 14.3 and Part 3 |

### 14.2 Configuration register

All values are SAMPLE placeholders and are not RCD policy. Every setting is versioned, effective-dated, audited and managed in the administrator console. Business settings are changed by Sales Admin or Finance; technical settings by System Admin.

| Key | Purpose | SAMPLE value | Owner | Status |
| --- | --- | --- | --- | --- |
| reservation.fee | Reservation fee per project and scheme | Amount to be set | Finance | PENDING (DEC-22) |
| hold.temporary\_hours | Temporary hold while a buyer completes the first step | 48 | Sales Admin | PENDING (DEC-14) |
| reservation.completion\_days | Time to complete requirements | 15 | Sales Admin | PENDING (DEC-15) |
| buyer\_link.expiry\_hours | Secure link validity | 72 | Sales Admin | PENDING |
| attribution.prospect\_days | Seller exclusivity for a prospect | 30 (options 15, 30, 45, 60) | Management | PENDING (DEC-32) |
| attribution.extension\_limit | Number and length of extensions | 2 times, 15 days each | Management | PENDING |
| attribution.warning\_days | Reminder before expiry | 7 and 1 | Sales Admin | PENDING |
| attribution.grace\_days | Original seller's head start after expiry | 3 | Management | PENDING |
| attribution.applicant\_restart\_days | Window after an unsuccessful reservation | 15 | Management | PENDING |
| attribution.returning\_buyer\_days | Same-seller window for repeat buyers | 180 | Management | PENDING |
| attribution.scope | Buyer-wide or per project | Buyer-wide | Management | PENDING |
| attribution.second\_approver | Require a second approver for transfers | On | Management | PENDING |
| attribution.on\_seller\_departure | Keep until expiry or release at once | Keep until expiry | Management | PENDING (DEC-35) |
| seller.visible\_buyer\_fields | What sellers see of referred buyers | Masked name, stage, dates | DPO, Sales Admin | PENDING (DEC-34) |
| bis.required\_fields | Required fields per stage | Per BIS template version | Sales Admin | PENDING (DEC-44) |
| documents.required | Required documents per project | Valid ID 1, Valid ID 2, others TBD | Sales Admin | PENDING |
| signature.method | E-signature or wet-ink upload | Wet-ink upload until approved | Legal | PENDING (DEC-37) |
| computation.rules | Interest rate, down payment percentage, term, schedule, rounding | Supplied by Finance; no default | Finance | PENDING (DEC-24) |
| payment.channels | Approved payment channels | None in MVP | Finance | PENDING (DEC-36) |
| project.settings | Per project: schemes, fees, documents, visible statuses | Set per project | Sales Admin | CONFIG |
| notification.templates | Text per event, channel and language | Draft templates | Sales Admin | CONFIG |
| permissions.matrix | Role capabilities | Part 9 | System Admin | PROPOSED |
| noah.mode | File exchange or API | File | IT, NOAH team | PROPOSED |
| noah.field\_mapping, noah.code\_mapping | Mapping tables | Versioned per template | NOAH team | PENDING |
| otp.settings | Length, validity, attempts, cooldown | 6 digits, 5 minutes, 5 attempts, 60 seconds | IT | PROPOSED |
| session.timeouts | Idle timeouts | 15 minutes admin, 30 sellers | IT | PROPOSED |
| inventory.stale\_after\_hours | When the stale banner appears | 24 | Sales Admin | PENDING |
| retention.schedule | Retention per record type | Periods to be set | DPO, Legal | PENDING (DEC-43) |
| referral.url\_template | Domain and path | https://example.com/register/seller/CODE | IT | CONFIG |
| referral.old\_code\_grace\_days | How long a replaced code keeps resolving | 90 | System Admin | PROPOSED |
| registration\_draft.expiry\_days | Life of an unfinished registration | 7 | IT | PROPOSED |
| registration\_draft.unverified\_delete\_days | Deletion of unverified drafts | 30 | DPO | PENDING (DEC-43) |
| seller.registrations\_per\_hour | Abuse limit per seller | Value set after pilot | Sales Admin | PENDING |
| otp.daily\_cap\_per\_number | Cap on OTP requests per number per day | Value set after pilot | IT | PROPOSED |
| buyer\_link.resend\_cooldown\_minutes | Minimum gap between link resends | 5 | Sales Admin | PROPOSED |
| notification.quiet\_hours | Hours when non-OTP messages wait | To be set | Sales Admin | CONFIG |
| import.require\_second\_approver | Separate approver for import application | On | System Admin | PROPOSED |
| migration.parallel\_run\_days | Length of the parallel run with Brooky | To be set (DEC-49) | Sponsor | PENDING |
| log.retention\_days | Application log retention | 90 | IT | PROPOSED |

### 14.3 Decision register: new decisions from this blueprint

| ID | Decision needed | Class | Suggested owner | Needed by |
| --- | --- | --- | --- | --- |
| DEC-30 | Charter amendment: add QR referral intake and prospect registration to scope | D | Sponsor | Phase 0 |
| DEC-31 | Buyer verification: link only, link plus OTP step-up, or buyer accounts (W-01) | D | Sponsor, Sales Admin, DPO | Phase 0 |
| DEC-32 | Exclusivity policy: period, scope, per-state rules, first-touch rule, grace, returning buyers | D | Management, Sales Admin | Phase 0 |
| DEC-33 | Does attribution drive commission, and who owns that rule | D | Finance | Phase 3 |
| DEC-34 | Buyer fields visible to sellers | D | DPO, Sales Admin | Phase 3 |
| DEC-35 | Self-referral, related-party and seller-departure rules | D | Management, Legal | Phase 3 |
| DEC-36 | Payment channels and gateway (GCash and others) | D | Finance | Release 2 |
| DEC-37 | E-signature standard and where wet-ink is still required | D | Legal | Phase 4 |
| DEC-38 | Hosting and infrastructure (completes DEC-06) | E | IT, Sponsor | Phase 0 |
| DEC-39 | Technology stack (completes DEC-06) | E | Technical Lead | Phase 0 |
| DEC-40 | SMS and email providers and sender ID registration | E | IT | Phase 1 |
| DEC-41 | Real-time scope: Server-Sent Events or polling; stale thresholds | E | Architect, NOAH team | Phase 2 |
| DEC-42 | Map source files, resolution and who verifies lot polygons (W-14) | D | Sales Admin | Phase 2 |
| DEC-43 | Retention and deletion periods (Q-10) | D | DPO, Legal | Phase 4 |
| DEC-44 | Staged BIS: fields at reservation and fields later | D | Sales Admin, NOAH team | Phase 4 |
| DEC-45 | Go-live order of portal, NOAH and Brooky shutdown | D | Sponsor | Phase 0 |
| DEC-46 | Duplicate review ownership and match thresholds | D | Sales Admin | Phase 3 |
| DEC-47 | Ownership, licensing and data ownership terms, and whether reuse by others is ever pursued (N-15) | D | Sponsor, Legal | Phase 0 |
| DEC-48 | Languages (English only or English and Filipino) and accessibility target | D | Product Owner | Phase 2 |
| DEC-49 | Cutover model: length of the parallel run, rollback period, handling of in-flight Brooky reservations | D | Sponsor, IT | Phase 0 |
| DEC-50 | Seller relationship (employee, independent agent or broker) and the seller agreement terms | D | Management, Legal | Phase 0 |
| DEC-51 | Delivery team, budget and dates (Charter TBD items) | D | Sponsor | Phase 0 |
| DEC-52 | Support model and service targets after go-live | D | IT, Sales Admin | Phase 10 |

### 14.4 Open-question carry-over

The 18 open questions of the current-state documentation, and where each is handled here.

| Q | Question in brief | Handled in |
| --- | --- | --- |
| 1 | Reservation fee before or after BIS and documents | DEC-22, DEC-44, M1 staging |
| 2 | Wet-ink or e-signature | DEC-37 |
| 3 | NOAH mandatory fields at reservation | DEC-44, 6.10 |
| 4 | Code tables and loading | 6.5, 6.10, M11 |
| 5 | Unseen B0301 tabs | 1.3, 6.10 |
| 6 | Configured hold and expiry values (B08, B14) | DEC-14, DEC-15, 6.10 |
| 7 | Data Check and Load Details import path | 6.4, 6.10 |
| 8 | Interest rate and down payment rule | DEC-24, M6 |
| 9 | When installments start | DEC-24, M6 |
| 10 | Who may take cash, proof of receipt | DEC-36, M6, Part 10 |
| 11 | Spouse versus co-buyer | DEC-44, bis\_parties in 7.5 |
| 12 | Retention of BIS data, IDs and signatures | DEC-43, 7.9 |
| 13 | NOAH go-live date and portal order | DEC-45 |
| 14 | Where approved reservations go until NOAH is live | DEC-45, 6.8, Part 16 |
| 15 | Which of QuickBooks and SAP B1 holds which records | Not settled here. Finance must answer (20.3) |
| 16 | Which NOAH settings are final and when frozen | 6.10, R-21 |
| 17 | Brooky data and switch-off | DEC-28, DEC-49, Part 16 |
| 18 | Testing exports against NOAH UAT | 13.1, Phase 7 |
## Part 15. Deployment and maintenance plan

### 15.1 Operating plan

| Area | Plan |
| --- | --- |
| Environments | Development, test, UAT (connected to NOAH UAT where possible), production. Production data never copied to lower environments without masking |
| Pipeline | Build, automated tests, security scans, container build, deploy to test and UAT automatically, production by approved release |
| Infrastructure as code | Servers, network rules and application configuration described in version control; secrets kept outside the repository |
| Database changes | Versioned migrations, tested on a copy of production-like data, with a rollback or forward-fix plan |
| Release process | Release notes, approval by Product Owner and IT, planned windows, smoke tests after release, quick rollback |
| Backups and recovery | Daily full backups plus continuous change logs for point-in-time recovery, encrypted off-site copy, restore drill \[SAMPLE quarterly\], recovery runbook |
| Monitoring | Uptime checks, error rates, response times, queue depth, failed jobs, OTP delivery rate, import failures; alerts to a named on-call contact |
| Patching | Operating system and dependency updates on a regular schedule; critical fixes within \[SAMPLE 7 days\]; certificate renewal automated |
| Capacity | Quarterly review of load, storage growth and database size against Q-08 assumptions |
| Access reviews | Quarterly user and role review; leavers removed the same day |
| Support model | Level 1 helpdesk, Level 2 IT, Level 3 developers; service targets set with the business; runbooks and an admin guide; seller and admin training |
| Cutover | Parallel run with Brooky for a defined period, reconciliation of reservations and documents, rollback rehearsal, then freeze and switch |
| Brooky decommissioning | Only after export is complete, reconciliation is accepted and a rollback period has passed (OBJ-01) |
| Continuous improvement | Quarterly review of seller feedback, defect trends and configuration changes; Release 2 backlog managed by the Product Owner |

### 15.2 Service levels and incident severity (SAMPLE, DEC-52)

| Severity | Meaning | Response | Target resolution |
| --- | --- | --- | --- |
| Sev 1 | Portal down, data exposure, wrong ownership or double reservation | Immediate, on-call contact | \[4 hours\] |
| Sev 2 | A core flow blocked for many users, with no workaround | \[1 hour\] in business hours | \[1 business day\] |
| Sev 3 | A defect with a workaround, or one user affected | \[4 business hours\] | \[5 business days\] |
| Sev 4 | Question or cosmetic issue | \[2 business days\] | Planned release |

### 15.3 Runbook inventory

Written and tested before go-live: restore from backup; fail over or rebuild a server; rotate secrets and keys; revoke and reissue buyer links in bulk; replace an SMS or email provider; stale NOAH data response; failed import recovery; roll back a release; handle a suspected data breach (with the DPO); seller account takeover; manual fallback when the portal is down.

### 15.4 Maintenance calendar

| Frequency | Tasks |
| --- | --- |
| Daily | Backup check, failed jobs, OTP delivery rate, queue depth, expiry job heartbeat |
| Weekly | Patch review, error trends, open duplicate and dispute queues |
| Monthly | Dependency updates, certificate and domain checks, capacity numbers, access request review |
| Quarterly | Restore drill, access review, capacity review, report on attribution disputes and policy fit |
| Yearly | Independent security test, disaster recovery exercise, retention run review, policy and privacy notice review |
## Part 16. Data migration and cutover plan

Scope depends on DEC-28 and on whether Brooky allows export (Q-05, Q-13). Everything here is PROPOSED.

### 16.1 Scope options

| Option | Contents | Strengths | Risks |
| --- | --- | --- | --- |
| 1. In-flight only (proposed for Release 1) | Open reservations, buyers, documents and statuses, plus sellers and project references | Smallest and safest. Sellers and buyers carry on without restarting | Older history stays only in Brooky or in an archive |
| 2. In-flight plus completed reservations, read-only | Option 1 plus approved and closed reservations and their documents | Full reservation history in one place | More data to clean and protect. More retention duties |
| 3. Full including equity, amortization and ledger history, read-only | Option 2 plus financial history | One place for everything | Large and risky. NOAH or accounting may be the right home (C-07) |

A complete, read-only export archive of everything Brooky allows should be kept whichever option is chosen, under the retention schedule (DEC-43).

### 16.2 Principles

- Dry runs in a masked test environment before any real load. Production data is never used in lower environments without masking.
- Brooky IDs are kept as legacy references so every record can be traced back.
- Brooky passwords are never migrated. Sellers set up new credentials with MFA.
- Migrate only what the new platform needs. Everything else stays in the archive.
- Loads can be repeated without creating duplicates.
- Counts, key fields and amounts are reconciled and signed off by named owners.

### 16.3 Migration steps

| Step | Activity | Owner |
| --- | --- | --- |
| 1 | Confirm export rights and contract end date. Inventory every Brooky object and field (R-03, R-04) | Sponsor, IT |
| 2 | Map Brooky fields to portal fields. Decide how each Brooky status maps to the DEC-08 statuses | Sales Admin, IT |
| 3 | Extract and transform with validation rules. List records that fail and agree how to fix them | IT |
| 4 | Dry load into the UAT environment and reconcile | IT, QA |
| 5 | Business review of a sample of migrated records | Sales Admin, Finance |
| 6 | Final load at cutover after Brooky writes are frozen | IT |
| 7 | Reconcile again. Sign off | Sales Admin, Finance, IT |

### 16.4 Cutover plan

**Before cutover.** Pilot closed with sign-offs (G4). Sellers trained and credentials issued. QR and referral material reissued. Rollback rehearsed. Support rota ready. Communication sent to sellers and buyers.

**Go or no-go criteria (SAMPLE).** No open critical or high defects. Reconciliation of the dry run accepted. Backups and restore proven. NOAH exchange tested with UAT. Named approvers present.

**Parallel run.** Brooky stays readable for a period set by DEC-49, with new reservations created in the portal only, to avoid two live sources. In-flight Brooky reservations either finish in Brooky or are migrated and re-issued as portal links (DEC-49).

**Rollback.** Triggers: a Sev 1 incident that cannot be fixed within the agreed window, or failed reconciliation. Steps: stop new portal submissions, return to Brooky for new reservations, replay any portal-only records into Brooky or hold them, tell sellers, and review before trying again.

**Hypercare.** An agreed period after go-live with daily review of incidents, reconciliation and seller feedback.

**Brooky decommissioning (OBJ-01).** Only when all of the following are true: export is complete and verified, reconciliation is accepted, the rollback period has passed, an archive is stored under the retention schedule, the vendor contract end date allows it, credentials and integrations are revoked, and the vendor confirms deletion of RCD data where applicable.

## Part 17. Training, adoption and change management

R-10 (seller adoption resistance) is rated medium impact and medium likelihood in the Charter. This part is the plan to keep it there.

### 17.1 Audiences

| Audience | What they need | Format |
| --- | --- | --- |
| Sellers | Sign in with MFA, find a lot, share the QR code, start a reservation, track status, understand exclusivity | Short live session, quick-start card, short videos, FAQ, practice environment with sample data |
| Buyers | Clear help text on every step, what documents to prepare, who to contact | Guidance inside the flow and on the link-problem page |
| Reservation Admins | Queue, review, decisions with reasons, attribution actions, disputes, exports and imports | Hands-on workshops using test cases, runbook |
| Finance Reviewers | Computation versions, payment references, reports | Workshop with Finance's own test cases |
| IT and System Admins | Operations, runbooks, backups, monitoring, user management | Runbook walkthroughs and a restore drill |
| Management, Auditor and DPO | Reports, audit log, privacy tools | Short briefing and a guided tour |

### 17.2 Approach

1. Choose a pilot group of sellers across experience levels, including at least one sceptic. Collect their feedback weekly.
2. Name a super-user in sales administration to answer first-line questions.
3. Provide the practice environment before go-live, so no one learns on real buyers.
4. Reissue every seller's QR and referral material at launch. Tell sellers what happens to old material.
5. Publish the attribution rules in plain language and give sellers the dispute process before launch, because fairness concerns are the most likely cause of resistance.
6. Update the seller agreement terms (DEC-35, DEC-50) before launch.

### 17.3 Communication plan

| When | Message | From |
| --- | --- | --- |
| Before the pilot | Why the change, what stays the same, how it helps sellers | Sponsor |
| Before go-live | Dates, training schedule, new QR codes, what happens to Brooky | Sales Admin |
| Go-live week | Daily updates, known issues, who to call | IT and Sales Admin |
| After go-live | Results, fixes made, next improvements | Product Owner |

### 17.4 Adoption measures and feedback

Use the measures in 2.7. Add a monthly seller feedback form, a short buyer feedback prompt after submission, and a standing review of support tickets by topic. Decisions on changes go through the Release 2 backlog owned by the Product Owner.

## Part 18. Risk register

The baseline risks R-01 to R-11 come from the Charter. R-12 onward are new in this blueprint. Ratings are an initial, PROPOSED assessment (H high, M medium, L low) to be confirmed at Gate G0 and reviewed monthly.

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-01 | Competing records between platform and NOAH | M | H | Ownership and sync rules first (Part 6) | NOAH team |
| R-02 | NOAH lacks usable interfaces, or they change during its migration | Unknown | H | Early technical discovery (6.10). File exchange fallback | NOAH team, IT |
| R-03 | Incomplete understanding of Brooky behaviour | H | H | Inspect every screen and button in Phase 0 | Product Owner |
| R-04 | Brooky data cannot be fully exported | Unknown | H | Confirm export rights and contract early (Part 16) | Sponsor |
| R-05 | Disruption during cutover | M | H | Parallel run, rollback plan, rehearsal (Part 16) | IT |
| R-06 | Exposure of buyer personal data or IDs | M | H | Privacy by design, encryption, role-based access, PIA (Part 10) | DPO |
| R-07 | Buyer link misuse | M | H | Token design, expiry, revocation, rate limits, audit (T-01) | IT |
| R-08 | Computation and fee rules reproduced incorrectly | M | H | Finance-owned test cases and versioning (M6) | Finance |
| R-09 | Scope growth | H | M | Staged delivery, change control, 2.9 | Product Owner |
| R-10 | Seller adoption resistance | M | M | Training, pilot group, fairness communication (Part 17) | Sales Admin |
| R-11 | Offline or PWA behaviour causes conflicting submissions | L | H | Restrict offline use for critical records | Technical Lead |
| R-12 | Attribution rules contested by sellers or changed late | H | H | Decision pack 5.11, workshops, versioned policy, communicate before launch | Management |
| R-13 | OTP and SMS delivery unreliable, or abused and costly | M | H | Spike on local carriers, caps, email fallback, provider terms (3.9) | IT |
| R-14 | Prospect data collected before privacy approval | M | H | PIA and notice before the pilot. No QR launch without DPO sign-off | DPO |
| R-15 | Delivery capacity or skills gap, and key-person dependency | H | H | Confirm team (DEC-51), re-estimate, ADRs, code review, documentation | Sponsor, Technical Lead |
| R-16 | Lot polygons misrepresent real lots | M | H | Named verifier sign-off, illustrative disclaimer, versioning | Sales Admin |
| R-17 | E-signature not accepted legally | M | H | Legal opinion first. Wet-ink fallback stays configurable | Legal |
| R-18 | Stale inventory leads to offering a lot that is no longer available | M | H | As-of times, stale banner, conflict check, import cadence (DEC-26) | NOAH team, Sales Admin |
| R-19 | On-prem facility not reliable enough | M | H | Qualify the facility, hybrid option, tested backups (3.4) | IT |
| R-20 | Seller gaming: link sharing, self-referral, fake registrations | M | M | Abuse controls (5.10), reports, flags | Sales Admin |
| R-21 | NOAH templates change after the portal is built | H | M | Versioned mappings, freeze date, regression tests | NOAH team |
| R-22 | Estimate overrun because decisions stay open (DEC-30 to DEC-52) | H | M | Gate G0, owners and dates, re-estimate | Product Owner |
| R-23 | Ownership and licensing unresolved | M | M | DEC-47, contracts assign code to RCD, configuration not code (3.8) | Sponsor, Legal |
| R-24 | Prototype behaviour mistaken for approved requirements | M | M | Status labels, Part 11 cross-check, sign-offs | Product Owner |
| R-25 | Photos of filled forms and IDs keep circulating on phones | H | H | Make upload easy, train, policy, access logs | DPO, Sales Admin |
| R-26 | Brooky vendor slow to support export and decommissioning | M | H | Early written request, contract review (R-04) | Sponsor |
| R-27 | Buyers struggle with the eBIS on phones | M | M | Staged form, save and resume, usability tests (13.4) | Product Owner |
| R-28 | Server round trips make drawers and forms feel slow on weak mobile connections | M | M | Mobile spike before committing, payload budgets, caching of static and map files, loading states, regional hosting (3.3.2) | Technical Lead |
| R-29 | The event stream ties up application servers | L | M | ASGI serving, connection limits, polling fallback, load test (13.1) | Technical Lead |

## Part 19. Requirements traceability

### 19.1 ID conventions

| Prefix | Meaning |
| --- | --- |
| OBJ, BR | Objectives and business requirements (Part 2) |
| FR-B, FR-S, FR-A, FR-M, FR-C, FR-N | Functional requirements of M1 to M4, M6, M7 |
| FR-R | Referral and attribution (5.12) |
| FR-L, FR-D, FR-P, FR-K, FR-V, FR-X, FR-G, FR-I | M8 to M15 |
| AC- | Acceptance criteria, with the same letters as the module |
| AS, CN | Assumptions and constraints (2.8) |
| DEC, W, Q, C | Decisions, wireframe questions, open questions, conflicts |
| R | Risks |
| T | Threats |
| S, M, B, A, G, P, X | Screens: seller, map, buyer, admin, leads, public referral, shared pages |

### 19.2 Traceability matrix

| Requirement | Objective | Modules | Parts | Screens | Acceptance criteria | Tests |
| --- | --- | --- | --- | --- | --- | --- |
| BR-01 Company owns platform, data, code | OBJ-01, OBJ-07 | All | 3.8, 3.3 | None | Reviewed through ADRs and contracts | Legal and architecture review |
| BR-02 No double reservation | OBJ-04, OBJ-05 | M3, M4, M13 | 3.5, 7.7, 8.2, 8.3 | A-03, M-03 | AC-A5, AC-A6, AC-M3 | 13.1 database, 13.3 |
| BR-03 Auditable, protected attribution | OBJ-08 | M5, M8 | 5, 7.3 | S-12 to S-14, P-01 to P-05, A-05 to A-07 | AC-R1 to AC-R10, AC-S2, AC-L1 | 13.2 |
| BR-04 Every change recorded | OBJ-04 | M3, M11, M12 | 7.6, 10 | A-14 | AC-A2, AC-V3, AC-K1 | 13.1 permission, security |
| BR-05 Data Privacy Act | OBJ-06 | M1, M8, M12 | 7.9, 10 | P-02, A-21 | AC-B3, AC-B6, AC-V1, AC-V2 | Security, DPO review |
| BR-06 Mobile for sellers and buyers | OBJ-02 | M1, M2, M4 | 3.7 | All mobile | AC-B1, AC-M4 | 13.1 mobile, 13.4 |
| BR-07 No printing and rescanning | OBJ-03 | M1 | 4 | B-02 to B-06 | AC-B5 | 13.4 usability |
| BR-08 Approved reservations reach NOAH | OBJ-05 | M13 | 6, 8.4 | A-11 | AC-X1 to AC-X4 | 13.1 ERP |
| BR-09 Admins change policies, not developers | OBJ-04 | M11 | 14.2 | A-12 | AC-A4, AC-K1 to AC-K3 | 13.2 policy change |
| BR-10 Management sees performance | OBJ-08 | M10 | 5.9, M10 | A-13, S-15 | AC-P1, AC-P2 | 13.1 integration |
| BR-11 Modest, predictable cost | OBJ-07 | None | 3.4, 12 | None | Tracked by budget review (not testable) | Gate reviews |
| BR-12 Brooky data migrated or archived | OBJ-01 | M14 | 16 | None | AC-G1 to AC-G4 | 13.1 migration |
| BR-13 Works when NOAH, SMS or email is down | OBJ-02, OBJ-03 | M7, M13 | 3.9 | X-01 | Resilience scenarios | 13.5 |

### 19.3 Coverage check

Every objective maps to at least one requirement, module and acceptance criterion, with two stated exceptions: BR-01 and BR-11 are not testable in software and are controlled through contracts, architecture review and budget gates. As acceptance criteria and screens are added in later documents, this matrix becomes the master list, and each row should gain the matching Figma frame, API call and implementation task as the Consolidated Documentation (11.2) already intends.
## Part 20. Approvals and next steps

### 20.1 Approvals needed

| Approver | Approves |
| --- | --- |
| Sponsor or Project Owner | Scope, phasing, Charter amendment (DEC-30), budget and team (DEC-51), go-live order (DEC-45), ownership terms (DEC-47), cutover model (DEC-49) |
| Sales Administration | Status meanings and transitions, holds and expiry, exclusivity rules, seller-visible fields |
| Finance | Computation rules, reservation fee, payments, commission link, cash handling |
| NOAH ERP team | Ownership, templates, mappings, integration capabilities, UAT access |
| IT, Security and DPO | Hosting, security controls, privacy design, retention, Privacy Impact Assessment |
| Legal and Compliance | E-signature, consent and notice wording, seller terms (DEC-50), anti-money-laundering duties |

### 20.2 Next steps

1. Present Parts 2, 12 and 18 and the benefits in 2.6 to management and request the Charter amendment.
2. Run decision workshops for DEC-30 to DEC-35, DEC-47 to DEC-51 and DEC-45. Use 5.11 for the attribution policy. Record outcomes in the register.
3. Approve ADR-001 (stack, 3.3.3) and complete the hosting ADR using the criteria in 3.3.
4. Hold the NOAH technical discovery session using the questions in 6.10.
5. Run four short technical spikes before committing: the map and unit drawer (HTMX with Leaflet) on real phones and real networks, the event stream under the chosen server setup, OTP delivery on local carriers, and QR scanning from printed material.
6. Update the wireframes in the order given in 11.4, starting with removing Sold / Booked, then S-12, P-01 to P-05 and the eBIS sections.
7. Ask Brooky for written confirmation of export rights and the contract end date (Part 16).
8. Start the Privacy Impact Assessment and agree the retention schedule skeleton in 7.9 with the DPO.
9. Confirm team, budget and dates, then re-estimate effort after Phase 0 and the detailed design.

### 20.3 What this document does not settle

No business policy is final. NOAH field lists, templates and API availability are unconfirmed. Effort figures are order-of-magnitude. Legal positions on signatures, privacy, ownership and cash handling need professional confirmation. SAMPLE values are placeholders only. The split of records between QuickBooks, SAP B1 and NOAH until go-live (current-state question 15) is not settled and needs Finance. Figures 1 to 6 are conceptual diagrams, not final designs.

## Appendix A. Glossary

| Term | Meaning |
| --- | --- |
| ADR | Architecture Decision Record: a short note recording one technical choice, the options and the reason |
| Alpine.js | A small JavaScript library for interface state in the page, such as menus and toggles |
| Applicant | A buyer with an open reservation |
| As-of time | The time a NOAH-owned value was last refreshed. Shown instead of calling data Live |
| Attribution | The record of which seller introduced or is assisting a buyer, with a state and an expiry |
| BIS, eBIS | Buyer's Information Sheet. eBIS is the online, staged version |
| Brooky | The current third-party reservation platform being replaced |
| Credited seller | The seller stored on a reservation at creation, copied from the attribution |
| Django | The Python web framework proposed for the portal |
| DPO, NPC | Data Protection Officer. National Privacy Commission |
| Exclusivity | The period in which other sellers cannot take over an attributed buyer |
| Fragment | A partial piece of HTML returned for one region of a page and swapped in by HTMX |
| HTMX | A small library that lets HTML elements request fragments from the server and swap them into the page |
| Idempotency key | A value sent with a request so a retry cannot create a second record |
| IDOR | Insecure direct object reference: reading another user's record by changing an ID in a request |
| Leaflet | The open-source JavaScript map library used for the Inventory Map |
| Locked (attribution) | State while a reservation is open for the buyer |
| Lot, unit | One sellable parcel or home in a project. The two words are used for the same thing |
| MFA, OTP | Multi-factor authentication. One-time password sent by SMS |
| Modular monolith | One deployable application organised into separate modules with clear boundaries |
| NOAH ERP | The company's new ERP and system of record, currently in UAT |
| Outbox | A table of messages and events saved with the change that caused them and processed afterwards by workers, so none are lost |
| PIA | Privacy Impact Assessment |
| Prospect | A buyer with a verified mobile number and no reservation yet |
| PWA | Progressive web app: a website that can be installed and behaves like an app |
| Reconciliation | Comparing portal and NOAH records and listing differences without silently fixing them |
| RPO, RTO | Recovery point objective (data loss allowed) and recovery time objective (downtime allowed) |
| Service worker | A script the browser runs in the background that can cache files so a PWA loads fast and shows an offline page |
| Soft merge | Joining two records with a pointer, keeping both and allowing reversal |
| SSE | Server-Sent Events: a way for the server to push updates to an open page |
| Touch | A logged scan or visit of a referral link, with no personal data |
| UAT | User acceptance testing, and also the name of the NOAH test environment |

## Appendix B. Review log: what v0.2 changed and why

| # | Finding in v0.1 | Change in v0.2 |
| --- | --- | --- |
| 1 | The document ended at 16.3, and the figures it refers to (overall architecture and attribution data model) were not included | Part 20 now closes the document. Figures 1 to 6 added as diagrams |
| 2 | Part 4 covered M1 to M7, but DEC-20 scope also includes leads and customers, reports, project documents and the NOAH, configuration and audit tools | Modules M8 to M15 added, plus a notification event catalogue |
| 3 | M5 (Part 5) had no requirement or acceptance IDs | Added 5.12 with FR-R and AC-R |
| 4 | Inconsistency on when an attribution becomes Locked: Part 5 says when the seller starts the reservation, Part 8.1 said on submission | Part 8.1 corrected to match Part 5 |
| 5 | Public referral screens used R-01 to R-05, which collide with risk IDs R-01 to R-11 | Renamed to P-01 to P-05 |
| 6 | Part 11 said B-01 to B-07 and S-02 to S-11 existed. The PDF has no B-04, S-01 or S-07, and has more admin navigation than screens | Part 11 rebuilt from the PDF. Gaps filled with S-01, S-07, B-04, A-01 and A-17 to A-21 |
| 7 | The consolidated documentation says the PDF has no buyer or admin frames. It does | Corrected in 11.1 |
| 8 | The PDF cover still shows Sold / Booked as a reservation status | Flagged in 11.1 and first in the update order (11.4) |
| 9 | No risk register despite R-references in Part 12 | Part 18 added with 16 new risks |
| 10 | No migration, cutover, training or change plan, only one-line mentions | Parts 16 and 17 added |
| 11 | Approval, reconciliation and booking conflict rules were not covered by acceptance criteria | AC-A5 and AC-A6 added, and 13.3 tests |
| 12 | No traceability, as promised for Phase 0 | Part 19 added |
| 13 | Elapsed-time claim of 5 to 9 months had no stated basis | Capacity table and gates added to Part 12 |
| 14 | Permission matrix lacked the integration service, geometry, reports, disputes and privacy requests | Part 9 extended, with separation of duties |
| 15 | No treatment of ownership model, accessibility, language, failure modes or retention structure | 3.7, 3.8, 3.9, 7.9 and decisions DEC-47 to DEC-52 added |
| 16 | A statement about MinIO was given as fact | Reworded as a report to verify |
| 17 | Document map, reading guide and glossary absent | Added |
| 18 | Part 3 preferred a React single-page app with a REST API, which did not suit an in-house Python and Django team | Stack changed to Django, HTMX, Alpine.js and Leaflet as an installable PWA. Added the PWA design (3.3.1), rules (3.3.2) and ADR-001 (3.3.3). JSON API cut down to map, events and integration. Tests, threat T-14 and risks R-28 and R-29 added. Part 12 estimates were not re-baselined: a server-rendered stack should reduce front-end and API effort, to be confirmed in Phase 0 |

## Appendix C. Revision history

| Version | Date | Description |
| --- | --- | --- |
| 0.1 | 13 Dec 2026 | First blueprint draft, Parts 1 to 16 |
| 0.2 | 13 Dec 2026 | Completed and reviewed edition: figures, modules M8 to M15, Parts 16 to 19, renumbered approvals (Part 20), glossary, review log, corrections listed in Appendix B |
| 0.3 | 13 Dec 2026 | Stack decision proposed: Django, HTMX, Alpine.js, Leaflet, installable PWA (3.3, ADR-001). Figure 1, 3.1, 3.10, Part 13, threats, risks and glossary updated |
