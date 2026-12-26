from payflow.services.goods_receipt_service import get_receipt_summary

result = get_receipt_summary(1)

for key, value in result.items():
    print(f"{key}: {value}")