from sqlalchemy import select, func
from decimal import Decimal

from payflow.core.database import SessionLocal
from payflow.models.purchase_order_item import PurchaseOrderItem
from payflow.models.goods_receipt_item import GoodsReceiptItem  
from payflow.models.goods_receipt import GoodsReceipt



def get_receipt_summary(po_item_id: int):
    db = SessionLocal()

    try:
        # Step 1: Find the purchase order item
        po_item = db.get(PurchaseOrderItem, po_item_id)

        if po_item is None:
            raise ValueError(
                f"Purchase order item {po_item_id} does not exist."
            )

        # Step 2: Calculate total received quantity
        query = (
            select(
                func.coalesce(
                    func.sum(GoodsReceiptItem.received_quantity),
                    0
                )
            )
            .join(
                GoodsReceipt,
                GoodsReceiptItem.gr_id == GoodsReceipt.gr_id
            )
            .where(
                GoodsReceiptItem.po_item_id == po_item_id,
                GoodsReceipt.status == "RECEIVED"
            )
        )

        total_received = db.execute(query).scalar_one()

        # Step 3: Convert the result into Decimal
        total_received = Decimal(str(total_received))

        # Step 4: Calculate outstanding quantity
        ordered_quantity = po_item.ordered_quantity
        outstanding_quantity = ordered_quantity - total_received

        # Step 5: Determine receipt status
        if total_received == ordered_quantity:
            receipt_status = "FULLY_RECEIVED"

        elif total_received < ordered_quantity:
            receipt_status = "PARTIALLY_RECEIVED"

        else:
            receipt_status = "OVER_RECEIVED"

        # Step 6: Return the summary
        return {
            "po_item_id": po_item.po_item_id,
            "item_description": po_item.item_description,
            "ordered_quantity": ordered_quantity,
            "total_received": total_received,
            "outstanding_quantity": outstanding_quantity,
            "receipt_status": receipt_status
        }

    finally:
        db.close()