CHECK_ORDER_TOOL = {
    "type": "function",
    "function": {
        "name": "check_order_status",
        "description": "Check customer order status",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "Customer order id"
                }
            },
            "required": [
                "order_id"
            ]
        }
    }
}

SEARCH_PRODUCT_TOOL = {
    "type": "function",
    "function": {
        "name": "search_product",
        "description": "Search products",
        "parameters": {
            "type": "object",
            "properties": {

                "keyword": {
                    "type": "string"
                },

                "max_price": {
                    "type": "integer"
                }

            },
            "required": [
                "keyword"
            ]
        }
    }
}

CREATE_TICKET_TOOL = {
    "type": "function",
    "function": {
        "name": "create_ticket",
        "description": "Create support ticket",
        "parameters": {
            "type": "object",
            "properties": {

                "subject": {
                    "type": "string"
                },

                "description": {
                    "type": "string"
                }

            },
            "required": [
                "subject",
                "description"
            ]
        }
    }
}

TOOLS = [

    CHECK_ORDER_TOOL,

    SEARCH_PRODUCT_TOOL,

    CREATE_TICKET_TOOL

]