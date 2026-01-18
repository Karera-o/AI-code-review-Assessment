from typing import TypedDict


class Order(TypedDict):
    status: str
    amount: float


def calculate_average_order_value(orders: list[Order]) -> float:
    """
    Calculate average order value for non-cancelled orders.

    Args:
        orders: List of orders, where each order is a dictionary
            with the following required keys:
            - status (str): Order status (e.g. "cancelled", "completed")
            - amount (float): Order monetary value

    Returns:
        float: Average order value of non-cancelled orders

    Raises:
        ValueError: If orders list is empty or contains no non-cancelled orders
        TypeError: If orders is not a list
    """
    if not isinstance(orders, list):
        raise TypeError("orders must be a list")

    if not orders:
        raise ValueError("Orders list cannot be empty")

    total = 0.0
    non_cancelled_count = 0

    for order in orders:
        if order["status"] != "cancelled":
            total += order["amount"]
            non_cancelled_count += 1

    if non_cancelled_count == 0:
        raise ValueError("No non-cancelled orders found")

    return total / non_cancelled_count
