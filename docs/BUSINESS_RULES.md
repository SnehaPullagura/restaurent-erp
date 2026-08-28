# Centralized Business Rules

## 1. Taxation & Pricing Rules
1. **Tax Invariance**: Taxes are calculated per line item based on applicable tax rates (e.g., 5% GST = 2.5% CGST + 2.5% SGST or 5% IGST for interstate).
2. **Rounding Rule**: Monetary transactions round to 2 decimal places using half-up arithmetic (`Decimal("0.01")`).
3. **Discount Precedence**: Line-item specific discounts apply before subtotal order-level discounts. Order-level discounts are proportionately allocated across non-discount-restricted items.

---

## 2. Order & Payment Rules
1. **Canonical Order Model**: No split domain entities for order types. Service types (`DINE_IN`, `TAKEAWAY`, `DELIVERY`, `QUICK_SALE`) share the same `Order` aggregate.
2. **State Transition Rules**:
   - `DRAFT` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY` $\rightarrow$ `SERVED` $\rightarrow$ `COMPLETED`
   - `CANCELLED` is only permitted before preparation begins, unless authorized by a Manager PIN.
   - `REFUNDED` requires an active payment transaction and creates reversing ledger/financial entries.
3. **Bill Settlement Rule**: Total Payments received ($\sum \text{PaymentTransaction.amount}$) must equal or exceed $\text{Order.total\_payable}$ before status transitions to `COMPLETED`.

---

## 3. Inventory & Recipe Consumption Rules
1. **No Naked Mutations**: Direct modification of stock quantities without a corresponding `stock_ledger_entries` record is strictly prohibited.
2. **Auto-Depletion Trigger**: Upon `OrderCompleted`, the system queries the active `RecipeVersion` for each `OrderItem` and executes:
   $$\text{Depletion Qty} = \text{Order Qty} \times \text{Ingredient Ratio} \times (1 + \text{Waste Factor})$$
3. **FIFO Batch Allocation**: Deductions pull first from the oldest non-expired batch (`StockBatch`) within the branch's primary warehouse.

---

## 4. Double-Entry Accounting Invariance
1. **Zero-Sum Balance**: Every `JournalEntry` must satisfy:
   $$\sum \text{Debits} - \sum \text{Credits} = 0$$
2. **Sales Posting Rule**:
   - Debit: `Cash / Bank / Accounts Receivable` (Asset)
   - Credit: `Food & Beverage Sales` (Revenue)
   - Credit: `Taxes Payable (CGST/SGST/IGST)` (Liability)
3. **Cost of Goods Sold (COGS) Rule**:
   - Debit: `Cost of Goods Sold` (Expense)
   - Credit: `Inventory Asset` (Asset)
