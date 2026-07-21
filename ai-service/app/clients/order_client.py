import requests

class OrderClient:

    BASE_URL = "http://localhost:3000"

    @staticmethod
    def get_order(order_id: str):

        response = requests.get(
            f"{OrderClient.BASE_URL}/api/orders/{order_id}"
        )

        return response.json()