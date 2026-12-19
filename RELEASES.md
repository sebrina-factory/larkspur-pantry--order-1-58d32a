# Releases

## 1.0.0

- Sim Hours run: `01a28f57-8be1-7376-83e0-59f7da58d32a`, order `larkspur-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: calculate_missing_item_refund, calculate_spoiled_item_credit, validate_meal_swap, is_thursday_box_change_on_time
- Left out by the gate (the app uses the model for these): is_tuesday_box_change_on_time, is_saturday_box_change_on_time
- Built at: 2026-12-19T17:29:24Z

## 1.1.0

- Sim Hours run: `01a28f57-8be1-7376-83e0-59f7da58d32a`, order `larkspur-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-19T17:46:57Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R1, R2, R6
