import json
import re
from difflib import SequenceMatcher
from typing import Any, Dict, Optional, TypedDict

from agents import RunContextWrapper, function_tool


class OrderDetails(TypedDict):
    order_id: str
    order_status: str
    order_date: str
    order_total: float


ORDERS_DB: Dict[str, OrderDetails] = {
    "A123-456": {
        "order_id": "A123-456",
        "order_status": "Shipped",
        "order_date": "2026-12-28",
        "order_total": 1499.99,
    },
    "A234-567": {
        "order_id": "A234-567",
        "order_status": "Delivered",
        "order_date": "2026-12-25",
        "order_total": 2499.50,
    },
    "A345-678": {
        "order_id": "A345-678",
        "order_status": "Processing",
        "order_date": "2026-12-29",
        "order_total": 999.00,
    },
}


def _require_order_id(order_id: Optional[str]) -> str:
    if not order_id or not str(order_id).strip():
        raise ValueError("Missing required argument: order_id")
    normalized = str(order_id).strip().upper()
    if not re.fullmatch(r"A\d{3}-\d{3}", normalized):
        raise ValueError("Invalid order_id format; expected A followed by 3 digits, a hyphen, and 3 digits")
    return normalized


@function_tool
def lookup_order(ctx: RunContextWrapper[Any], order_id: str) -> str:
    normalized = _require_order_id(order_id)
    order = ORDERS_DB.get(normalized)
    if order is None:
        raise ValueError(f"Order {normalized} was not found")
    return json.dumps(order)


@function_tool
def cancel_order(ctx: RunContextWrapper[Any], order_id: str) -> str:
    normalized = _require_order_id(order_id)
    order = ORDERS_DB.get(normalized)
    if order is None:
        raise ValueError(f"Order {normalized} was not found")
    if order["order_status"] in {"Cancelled", "Canceled", "Delivered"}:
        return f"Order {normalized} cannot be cancelled because its status is {order['order_status']}."
    order["order_status"] = "Cancelled"
    return f"Cancellation confirmed for order {normalized}. The order status is now Cancelled."


@function_tool
def raise_complaint(
    ctx: RunContextWrapper[Any],
    order_id: str = "",
    issue: str = "",
) -> str:
    normalized = _require_order_id(order_id) if order_id else ""
    if normalized:
        if ORDERS_DB.get(normalized) is None:
            raise ValueError(f"Order {normalized} was not found")
    if not issue.strip() and not normalized:
        raise ValueError("Please provide the complaint issue or an order number")
    return "Complaint intake started. A support specialist will follow up by email. [MOCK]"


PAYMENT_METHODS = "Accepted payment methods: Visa, Mastercard, American Express, and PayPal."


@function_tool
def check_payment_methods(ctx: RunContextWrapper[Any]) -> str:
    return PAYMENT_METHODS


FAQ_DATA = [
    {"question": "What are your customer service hours?", "answer": "Customer service is available Monday to Friday, 9 am to 5 pm Pacific Time.", "category": "customer_service"},
    {"question": "How can I contact customer support?", "answer": "Email support@example.com or call +1-800-000-0000.", "category": "customer_service"},
    {"question": "How do I reset my account password?", "answer": "Open the login page, select Forgot Password, and follow the instructions sent to your email.", "category": "account"},
    {"question": "Where can I track my order?", "answer": "Log in and open Orders to view tracking information.", "category": "orders"},
    {"question": "What payment methods do you accept?", "answer": "We accept Visa, Mastercard, American Express, and PayPal.", "category": "payments"},
    {"question": "How do I cancel my order?", "answer": "Log in, open Orders, select the order, and choose Cancel. Orders that have shipped or been delivered may require support.", "category": "orders"},
    {"question": "Can I change my shipping address after placing an order?", "answer": "If the order has not shipped, update the address from Orders. If it has shipped, contact customer support.", "category": "shipping"},
    {"question": "How long does delivery take?", "answer": "Standard delivery takes 3 to 5 business days after processing. Express delivery takes 1 to 2 business days.", "category": "shipping"},
    {"question": "Do you offer international shipping?", "answer": "Yes, international shipping is available in selected countries. Shipping availability appears during checkout.", "category": "shipping"},
    {"question": "What is your return policy?", "answer": "Most items can be returned within 30 days of delivery for a full refund.", "category": "returns"},
]


@function_tool
def FAQ_retrieval(ctx: RunContextWrapper[Any], question: str = "") -> str:
    query = question.strip().lower()
    if not query:
        raise ValueError("Please provide the customer question")

    best = None
    best_score = 0.0
    for item in FAQ_DATA:
        candidate = item["question"].lower()
        score = SequenceMatcher(None, query, candidate).ratio()
        query_words = set(re.findall(r"[a-z0-9]+", query))
        candidate_words = set(re.findall(r"[a-z0-9]+", candidate))
        overlap = len(query_words & candidate_words) / max(len(query_words | candidate_words), 1)
        combined_score = max(score, overlap)
        if combined_score > best_score:
            best = item
            best_score = combined_score

    if best is None or best_score < 0.28:
        return "I could not find an exact FAQ answer. Please contact customer support at support@example.com."
    return json.dumps(best)
