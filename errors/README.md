# Error Catalog — dockuri/sessionflow

SessionFlow 0.1.0 is an offline synthetic prototype. It raises standard Python exceptions (`ValueError`) and returns structured hold states rather than emitting numeric error codes.

## Known states and exceptions

| Code / State | Kind | Meaning | Resolution |
| --- | --- | --- | --- |
| `HOLD_NO_QUALIFIED_VARIANT` | return state | No qualified, supported variant exists for the requested vertical. | Supply a qualified, supported `Variant` for that vertical. |
| `HOLD_UNSUPPORTED_OR_UNKNOWN_CURRENT` | return state | `preference.current` is not found among qualified, supported variants for the vertical. | Verify the current variant ID and vertical compatibility. |
| `ValueError: duplicate variant` | exception | Two or more `Variant` entries share the same `id`. | Ensure every `Variant.id` is unique. |
| `ValueError: invalid minimum` | exception | `aggregate(..., minimum=...)` received a non-integer or value `< 2`. | Pass an integer `minimum >= 2`. |
| `ValueError: invalid count` | exception | Cohort counts are non-integer or out of range (`0 <= completed/errors <= total`). | Fix the aggregated synthetic counts before calling `aggregate()`. |
