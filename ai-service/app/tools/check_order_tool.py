MOCK_ORDERS = {
    "ORD001": {
        "status": "Shipping",
        "estimated_delivery": "2026-07-20"
    },

    "ORD002": {
        "status": "Delivered",
        "estimated_delivery": "2026-07-15"
    }
}

def check_order_status(
    order_id: str
):

    order = MOCK_ORDERS.get(
        order_id
    )

    if order is None:

        return {

            "success": False,

            "error": "Order not found"

        }

    return {

        "success": True,

        "data": order

    }