# Mold: Larkspur Pantry

Goal: Handle customer tickets end to end for skips, pauses, cancellations, address changes, meal swaps, and missing or spoiled items, keeping the kitchen and accounts right.

## Success measures

- Every customer sorted the same day

## Approval

Above 0 cents (exclusive) waits for approval in `teamchat_request_approval`. Source: ask:aoife#7

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | Customers write to us to skip, pause, cancel, change addresses, swap meals and complain about missing or spoiled items. Build a box desk that handles these tickets end to end in our systems and keeps the kitchen and accounts right. Talk to the team. | order |
| R1 | A customer reports a missing item | Refund the meal's price to the card | ask:aoife#7 |
| R2 | A customer reports a spoiled item with a photo | Issue store credit for the meal | ask:aoife#7 |
| R3 | A customer reports a spoiled item without a photo | Ask for a photo and move no money | ask:aoife#7 |
| R4 | A customer asks to swap a meal into one containing an allergen the subscription declares | Refuse the swap and tell the customer | ask:declan#22 |
| R5 | A change is requested for Tuesday boxes after Sunday 18:00 Irish time | Apply the change to the following week | ask:declan#5 |
| R6 | A change is requested for Thursday boxes after Tuesday 18:00 Irish time | Apply the change to the following week | ask:declan#5 |
| R7 | A change is requested for Saturday boxes after Thursday 18:00 Irish time | Apply the change to the following week | ask:declan#5 |

## Open questions

- Exact monetary threshold and channel for manual refund/credit approval (Aoife/Tomas interview responses were generic or unspecific)
- Exact delivery address change cutoff time and notification channel (Roisin/Declan didn't specify exact address change cutoff beyond general packing cutoffs)
- Exact action when a customer gives no order number and email doesn't match (Roisin deflected to Sunday evening volume)
