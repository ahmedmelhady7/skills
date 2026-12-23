---
name: "check-egypt-traffic-fines"
description: "Look up traffic violations (مخالفات المرور) for a vehicle on the Egyptian Public Prosecution portal (ppo.gov.eg) using a license plate and the owner's national ID, then report the violation count and total fines. Use whenever the user wants to check their car's traffic fines, asks how many مخالفات they have, mentions ppo.gov.eg / خدمات المرور / إجمالي المخالفات, or wants to know how much they owe in Egyptian traffic fines."
---

> Load the Claude in Chrome tools (`mcp__claude-in-chrome__*`) via ToolSearch before using them, e.g.:
> `ToolSearch select:mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find,mcp__claude-in-chrome__tabs_context_mcp`

# Check Egyptian traffic fines (ppo.gov.eg)

This skill retrieves the traffic-violation summary for a vehicle from the
Egyptian Public Prosecution "traffic services" portal. It fills in the
license plate, has the user type the owner's ID, and reads back the results:
the number of violations, the total comprehensive fines, and the reconciliation
(تصالح) fine total.

The portal is entirely in Arabic and is a JavaScript-rendered web app, so drive
it through the **Claude in Chrome** tools, not host-level mouse clicks.

## Inputs you need

Collect these before starting. If the user hasn't supplied them, ask:

1. **License plate (رقم الرخصة)** — Egyptian plates are Arabic letters + digits,
   e.g. letters `أ ب ج` and number `١٢٣٤`. The portal has a "letters and
   numbers" (حروف وأرقام) mode and a "numbers only" (أرقام فقط) mode; use the
   mode that matches what the user gives you.
2. **Owner ID type** — national ID (الرقم القومي, 14 digits) by default. The
   portal also accepts passport (جواز سفر) or commercial registry (سجل تجاري).
   The user types the number into the portal themselves, so don't ask for it in
   chat.

The portal expects Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩). If the user gives Western
digits, convert them: 0123456789 → ٠١٢٣٤٥٦٧٨٩.

## Steps

1. **Open the portal.** Navigate to
   `https://ppo.gov.eg/ppo/r/ppoportal/ppoportal/traffic`.
   Wait for the page to render, then `read_page` to get the current DOM/element
   refs — the layout is dynamic, so always read before interacting rather than
   assuming coordinates.

2. **Select the vehicle-violations tab.** Ensure the **مخالفات رخص المركبات**
   (vehicle license violations) tab is active — it is the default, but confirm.

3. **Choose plate input mode.** Select **حروف وأرقام** (letters and numbers) for
   a lettered plate, or **أرقام فقط** (numbers only) if the plate has no letters.

4. **Enter the plate.** Fill the plate fields under **رقم الرخصة**. The letter
   boxes and the number box are separate; enter each letter and the number.
   Typing the full string (e.g. `أبج١٢٣٤`) into the first field often
   auto-distributes across the boxes — verify with `read_page` afterward that
   each box holds the right value.

5. **Select owner ID type.** Under **بيانات المالك**, choose **رقم قومي**
   (national ID) — or جواز سفر / سجل تجاري if that is what the user provided.

6. **Hand over for the ID.** Ask the user to type their ID number into the
   **الرقم القومى** field in the browser and tell you when it's done. Never
   type it, repeat it or read it back.

7. **Submit.** Once they confirm, click **إجمالي المخالفات** (total violations). The portal
   navigates to the fines-summary page (`traffic-fines-summary`).

8. **Read the results.** `read_page` and report these three figures:
   - **عدد المخالفات** — number of violations
   - **اجمالي الغرامات الشاملة** — total comprehensive fines (EGP / جنيه)
   - **إجمالي غرامات التصالح** — total reconciliation fines (EGP / جنيه)

   For a full itemized list, click **عرض تفاصيل المخالفات** (show details) and
   read the table. Do **not** click **سداد قيمة المخالفات** (pay fines) — never
   initiate a payment; surface the amounts and let the user pay themselves.

## Output format

Report plainly, for example:

> Plate أ ب ج ١٢٣٤ has **3 violations** totaling **1,500 EGP**
> (reconciliation fines: 0 EGP).

If the user wants specifics, follow with the itemized details table.

## Notes and edge cases

- If the summary shows 0 violations, say so clearly — no fines is a valid result.
- If the form rejects the input, re-read the page for a validation message
  (often about plate format or an incorrect/mismatched national ID) and correct
  the field rather than resubmitting blindly.
- The site occasionally shows a session/loading state; if the summary page is
  blank, wait briefly and `read_page` again before concluding.
- The plate and ID are personal data. Use the plate only for this lookup, and
  don't store either one.

