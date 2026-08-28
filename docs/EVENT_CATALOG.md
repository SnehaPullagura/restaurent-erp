# Domain Event Catalog

All asynchronous communication across domains occurs via standardized domain events dispatched to the `DomainEventBus`.

## Event Schemas & Handlers

### 1. Order Domain Events
- **`OrderCreated`**: Fired when an order is first drafted.
  - Payload: `{ order_id, branch_id, customer_id, service_type, created_at }`
- **`OrderConfirmed`**: Fired when order is sent to kitchen. Triggers `KOTCreated` in Kitchen domain.
  - Payload: `{ order_id, branch_id, table_id, items: [...] }`
- **`OrderCompleted`**: Fired when order is settled and closed. Triggers recipe consumption in Inventory domain and sales revenue posting in Finance domain.
  - Payload: `{ order_id, branch_id, total_amount, items: [...] }`
- **`OrderCancelled`**: Fired on cancellation. If items were in prep, triggers wastage investigation.
  - Payload: `{ order_id, reason, cancelled_by, refund_required }`

### 2. Kitchen Domain Events
- **`KotCreated`**: Dispatched to station queues on KDS screens.
- **`KitchenItemStarted`**: Updates prep timer and table status.
- **`KitchenItemReady`**: Notifies waiter / expeditor for table delivery.

### 3. Inventory Domain Events
- **`InventoryReceived`**: Triggered by GRN approval; increases stock balance and creates ledger line.
- **`InventoryConsumed`**: Triggered by `OrderCompleted`; decrements batch stock.
- **`StockThresholdBreached`**: Triggered when quantity falls below reorder point; generates Purchase Request draft.
- **`WastageRecorded`**: Posts loss expense to Finance domain.

### 4. Financial Domain Events
- **`JournalPosted`**: Updates GL account balances.
- **`PaymentSettled`**: Updates cash register shift summary.
