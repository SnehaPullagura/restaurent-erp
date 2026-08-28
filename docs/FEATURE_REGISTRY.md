# Feature Registry

This is the canonical registry of all functional features within RestaurantOS ERP.

| Feature ID | Feature Name | Domain | Primary Acceptance Criteria |
| :--- | :--- | :--- | :--- |
| `AUTH-001` | User Login & JWT Token Rotation | Identity | Authenticates via email/pass, issues access & refresh tokens, validates expiry |
| `AUTH-002` | RBAC Permission Gate | Identity | Validates user role and granular permission strings on all protected endpoints |
| `ORG-001` | Organization & Branch Hierarchy | Org | Manages multi-branch chains, brands, tax IDs, currency, and operating hours |
| `TBL-001` | Floor & Table Layout | Tables | Visual floor plan, capacity configuration, QR code URL generation |
| `TBL-002` | Table State Machine | Tables | Manages `AVAILABLE`, `OCCUPIED`, `RESERVED`, `CLEANING`, `OUT_OF_SERVICE` |
| `MENU-001` | Menu Category & Item Builder | Menu | Hierarchical category navigation, vegetarian/allergen tags, tax classes |
| `MENU-002` | Modifiers & Add-ons | Menu | Single-select / multi-select modifier groups with incremental pricing |
| `RCP-001` | Recipe Bill of Materials (BOM) | Recipes | Yield %, preparation waste %, ingredient unit ratios, live unit costing |
| `POS-001` | High-Speed Order Entry | POS | Fast keyboard & touch order entry for Dine-in, Takeaway, and Delivery |
| `POS-002` | Bill Splitting & Multi-Payment | POS | Equal split, itemized split, mixed settlement (`CASH`, `CARD`, `UPI`) |
| `KDS-001` | KOT Generation & Station Routing | Kitchen | Auto-splits ordered items to station queues (Grill, Pizza, Fryer, Bar) |
| `KDS-002` | Ticket Bump & SLA Preparation Timers | Kitchen | Touch bump bar, preparation countdown, delayed order visual escalation |
| `INV-001` | Immutable Stock Ledger | Inventory | Ledger entries for intake, transfers, recipe consumption, and wastage |
| `INV-002` | Recipe-Driven Auto Depletion | Inventory | Deducts ingredient balances upon `OrderCompleted` domain event |
| `PUR-001` | Requisition & Multi-Tier Approval | Procurement | Purchase requests routed to managers based on monetary thresholds |
| `PUR-002` | Goods Receipt Note (GRN) | Procurement | Intake verification against PO, batch creation, and automated AP journal |
| `SUP-001` | Vendor Performance Scoring | Suppliers | Quality rating, on-time delivery tracking, price variance records |
| `WST-001` | Wastage Logging & Audit | Wastage | Categorized waste tracking (spoilage, prep, cooking error) with cost loss |
| `CRM-001` | 360-Degree Guest Profiles | CRM | Lifetime spend, visit frequency, favorite dishes, allergy warnings |
| `LOY-001` | Tiered Loyalty & Points Ledger | Loyalty | Points accrual rules, tier upgrades, redemption against bill totals |
| `RSV-001` | Reservation Calendar & Waitlist | Reservations | Table allocation, party size conflict prevention, SMS confirmation |
| `HR-001` | Staff Attendance & Shift Rosters | HR | PIN/Biometric clock-in/out, shift scheduling, overtime hours tally |
| `PAY-001` | Jurisdictional Payroll Run | Payroll | Gross wage calculation, statutory deductions, net payslip generation |
| `FIN-001` | Double-Entry General Ledger | Finance | Debits/Credits balance enforcement, chart of accounts, journal postings |
| `FIN-002` | Real-Time Profit & Loss (P&L) | Finance | Real-time revenue vs COGS vs labor vs operational expenses |
| `HQ-001` | Multi-Branch Consolidation | Multi-Branch | HQ rollups, cross-outlet benchmarking, inter-branch stock transfers |
| `BI-001` | Product Mix (PMIX) Analysis | Analytics | Sales velocity vs profitability classification (Stars, Plowhorses, Puzzles, Dogs) |
| `AI-001` | Restaurant Profit Engine | AI | Menu contribution margin after BOM, packaging, labor & OpEx |
| `AI-002` | Food Cost Variance Intelligence | AI | Detects discrepancy between expected BOM consumption and physical inventory |
| `AI-003` | AI Operations Assistant | AI | Natural language query engine for operational and financial decision support |
