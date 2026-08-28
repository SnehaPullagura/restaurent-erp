# Domain Model & Boundaries Specification

## 1. Domain Boundary Catalog (38 Domains)

| Domain ID | Domain Name | Core Aggregates / Entities | Primary Responsibility |
| :--- | :--- | :--- | :--- |
| `DOM-01` | **Organization & Branch** | `Organization`, `Brand`, `Branch`, `Department` | Multi-tenant hierarchy, outlet settings, timezones, currency |
| `DOM-02` | **Identity & Security** | `User`, `Role`, `Permission`, `UserSession`, `ApiKey` | Authentication, RBAC permission enforcement, token rotation |
| `DOM-03` | **Restaurant Config** | `RestaurantConfig`, `ServiceChargeRule`, `PrinterConfig` | Operating rules, receipt templates, station routing rules |
| `DOM-04` | **Floor & Tables** | `Floor`, `Section`, `DiningTable`, `TableSession` | Table layouts, capacity, real-time availability states |
| `DOM-05` | **Menu Management** | `Menu`, `Category`, `MenuItem`, `Variant`, `ModifierGroup`, `Modifier` | Menu items, modifiers, add-on rules, pricing |
| `DOM-06` | **Recipe & BOM** | `Recipe`, `RecipeVersion`, `RecipeItem` | Ingredient ratios, yield %, waste factor %, unit costing |
| `DOM-07` | **Point of Sale (POS)** | `PosSession`, `CashDrawer`, `RegisterClosure` | Register opening/closing, fast cashier workflow |
| `DOM-08` | **Order Lifecycle** | `Order`, `OrderItem`, `OrderItemModifier`, `OrderTimeline` | Canonical order lifecycle (Dine-in, Takeaway, Delivery, Quick Sale) |
| `DOM-09` | **Kitchen & KDS** | `KitchenStation`, `KotTicket`, `KotItem`, `PreparationTimer` | Station routing, ticket bumping, real-time KDS queues |
| `DOM-10` | **Table Reservations** | `Reservation`, `WaitlistEntry`, `DiningParty` | Booking calendar, table allocation, no-show tracking |
| `DOM-11` | **Inventory Management**| `Ingredient`, `MeasuringUnit`, `Warehouse`, `StockLedger`, `StockBatch` | Immutable stock ledger, FIFO/Weighted Avg valuation |
| `DOM-12` | **Procurement** | `PurchaseRequest`, `PurchaseOrder`, `PoItem`, `PurchaseReturn` | Requisition approval workflows, PO issuance |
| `DOM-13` | **Supplier Management**| `Supplier`, `SupplierContact`, `SupplierPriceAgreement` | Vendor directory, contract terms, performance ratings |
| `DOM-14` | **Goods Receiving** | `GoodsReceiptNote (GRN)`, `GrnItem`, `InspectionRecord` | Stock intake verification, quality checks, ledger posting |
| `DOM-15` | **Wastage Management** | `WastageRecord`, `WastageItem`, `WastageInvestigation` | Spoilage, expiry, prep waste tracking and investigation |
| `DOM-16` | **Pricing & Promotions**| `PriceRule`, `Coupon`, `ComboOffer`, `HappyHourSchedule` | Dynamic discounts, promotional bundles, tiered pricing |
| `DOM-17` | **Payments Engine** | `Payment`, `PaymentTransaction`, `Refund`, `PaymentSplit` | Multi-method settlement (Cash, Card, UPI, Wallet, Online) |
| `DOM-18` | **Billing & Taxation** | `Invoice`, `TaxComponent` (CGST, SGST, IGST), `CreditNote` | Tax calculation, legal invoice generation, credit notes |
| `DOM-19` | **Customer CRM** | `Customer`, `CustomerProfile`, `CustomerFeedback` | 360-degree guest profile, RFM segmentation, visit history |
| `DOM-20` | **Loyalty Program** | `LoyaltyAccount`, `LoyaltyTier`, `PointsLedger` | Point accrual rules, tier upgrades, reward redemptions |
| `DOM-21` | **Delivery Operations**| `DeliveryOrder`, `DeliveryZone`, `Driver`, `DeliveryAttempt` | Driver assignment, zone delivery fee, live tracking |
| `DOM-22` | **Employee Management**| `Employee`, `EmploymentContract`, `EmployeeDocument` | Staff directory, compensation structure, documents |
| `DOM-23` | **Attendance Tracking**| `AttendanceRecord`, `TimeLog`, `LeaveRequest` | Biometric/PIN clock-in, overtime hours, leave balances |
| `DOM-24` | **Shift Management** | `ShiftTemplate`, `RosterAssignment`, `ShiftHandover` | Shift scheduling, staff swaps, station assignments |
| `DOM-25` | **Payroll Engine** | `PayrollRun`, `Payslip`, `SalaryStructure`, `TaxDeduction` | Gross pay, statutory deductions, net payroll generation |
| `DOM-26` | **Expense Management** | `ExpenseCategory`, `ExpenseClaim`, `ReceiptAttachment` | Operational expense claims, approval thresholds |
| `DOM-27` | **Financial Accounting**| `Account`, `JournalEntry`, `JournalLine`, `FiscalPeriod` | Chart of accounts, double-entry General Ledger, P&L |
| `DOM-28` | **Asset Management** | `FixedAsset`, `AssetDepreciation`, `AssetAssignment` | Equipment registration, depreciation schedules |
| `DOM-29` | **Maintenance** | `MaintenanceRequest`, `WorkOrder`, `PreventiveSchedule` | Equipment repairs, technician work orders, spare parts |
| `DOM-30` | **Multi-Branch HQ** | `HqConsolidation`, `InterBranchTransfer`, `BranchMetric` | Cross-branch comparisons, centralized stock transfers |
| `DOM-31` | **Reporting Suite** | `ReportDefinition`, `ReportExecution`, `ReportSchedule` | Standardized querying for sales, food cost, staff, tax |
| `DOM-32` | **BI & KPIs** | `KpiMetric`, `BenchmarkTarget`, `ExecutiveDashboard` | PMIX, AOV, Table Turns, Labor Cost %, Gross Margin |
| `DOM-33` | **Notifications** | `NotificationTemplate`, `NotificationMessage`, `UserPreference`| In-app, Email, SMS, Web Push alerts |
| `DOM-34` | **Workflow Engine** | `WorkflowDefinition`, `WorkflowInstance`, `ApprovalStep` | Configurable multi-tier approval rules & escalation SLAs |
| `DOM-35` | **Audit & Compliance** | `AuditTrailLog`, `SecurityEvent`, `CompliancePolicy` | Immutable change diffs, security audits, tamper logs |
| `DOM-36` | **Integrations** | `IntegrationConfig`, `WebhookSubscription`, `SyncLog` | Payment gateway APIs, SMS gateways, aggregators |
| `DOM-37` | **AI & Intelligence** | `ProfitAnalysis`, `VarianceInvestigation`, `DemandForecast`| Menu contribution margin, food cost variance, ML forecasts |
| `DOM-38` | **Platform Infra** | `SystemHealth`, `MetricSnapshot`, `BackupJob` | Prometheus telemetry, DB backup status, health checks |
