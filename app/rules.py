"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: calculate_missing_item_refund ---
@helper("Returns the exact meal price in cents to refund for a missing item.")
def calculate_missing_item_refund(meal_price_cents: int) -> int:
    return meal_price_cents


# --- stage: calculate_spoiled_item_credit ---
@helper("Returns store credit amount in cents if photo provided, else zero.")
def calculate_spoiled_item_credit(meal_price_cents: int, has_photo: bool) -> int:
    return meal_price_cents if has_photo else 0


# --- stage: validate_meal_swap ---
@helper("Returns True if the swap is allowed, False if it contains a declared allergen.")
def validate_meal_swap(target_meal_allergens: list, subscription_allergens: list) -> bool:
    return not any(allergen in subscription_allergens for allergen in target_meal_allergens)


# --- stage: is_thursday_box_change_on_time ---
@helper("Returns True if requested before Tuesday 18:00, False otherwise.")
def is_thursday_box_change_on_time(request_day: str, request_hour: int) -> bool:
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if request_day not in days:
        return False
    day_idx = days.index(request_day)
    tue_idx = days.index("Tuesday")

    if day_idx < tue_idx:
        return True
    if day_idx == tue_idx:
        return request_hour < 18
    return False
