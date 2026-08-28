import random
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, NotFoundException
from app.domains.billing.models import Invoice
from app.domains.orders.models import Order
from app.domains.orders.services import OrderService
from app.domains.payments.models import Payment, PaymentTransaction
from app.domains.payments.schemas import SettleOrderPaymentRequest


class PaymentService:
    @staticmethod
    def _generate_invoice_number() -> str:
        date_str = datetime.now(timezone.utc).strftime("%Y%m")
        rand_num = random.randint(10000, 99999)
        return f"INV-{date_str}-{rand_num}"

    @staticmethod
    async def settle_payment(db: AsyncSession, data: SettleOrderPaymentRequest, user_id: Optional[str] = None) -> Payment:
        order = await OrderService.get_order(db, data.order_id)
        if order.status == "COMPLETED":
            raise BadRequestException("Order is already settled and closed")

        total_tendered = sum(t.amount for t in data.transactions)
        if round(total_tendered, 2) < round(order.total_payable, 2):
            raise BadRequestException(
                f"Tendered amount ₹{total_tendered:.2f} is less than total payable ₹{order.total_payable:.2f}"
            )

        payment = Payment(
            order_id=order.id,
            branch_id=data.branch_id,
            total_amount=total_tendered,
            tip_amount=data.tip_amount,
            status="SETTLED",
            settled_at=datetime.now(timezone.utc),
        )
        db.add(payment)
        await db.flush()

        for t_data in data.transactions:
            txn = PaymentTransaction(
                payment_id=payment.id,
                method=t_data.method.upper(),
                amount=t_data.amount,
                transaction_reference=t_data.transaction_reference,
                is_success=True,
            )
            db.add(txn)

        # Generate Tax Invoice with 5% GST (2.5% CGST + 2.5% SGST)
        half_tax = round(order.tax_amount / 2.0, 2)
        invoice = Invoice(
            order_id=order.id,
            branch_id=order.branch_id,
            invoice_number=PaymentService._generate_invoice_number(),
            subtotal=order.subtotal_amount,
            discount_amount=order.discount_amount,
            service_charge=order.service_charge_amount,
            packaging_charge=order.packaging_charge_amount,
            cgst_amount=half_tax,
            sgst_amount=half_tax,
            igst_amount=0.0,
            total_tax=order.tax_amount,
            grand_total=order.total_payable,
            pdf_url=f"/invoices/pdf/{order.order_number}",
        )
        db.add(invoice)

        # Transition order to COMPLETED
        await OrderService.update_order_status(db, order.id, "COMPLETED", user_id=user_id)

        await db.commit()

        query = select(Payment).options(selectinload(Payment.transactions)).where(Payment.id == payment.id)
        res = await db.execute(query)
        return res.scalar_one()
