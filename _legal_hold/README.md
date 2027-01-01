# Legal hold archive (reversible)

Evidence and prior UI for features held in the 2027-01 legal gate. **Do not delete.**

| Hold flag (`_legal_holds.py`) | What was held | Restore |
| --- | --- | --- |
| `LEGAL_HOLD_CAN_DOGS_EAT_SAFE` | `yes` / "Safe in moderation" food-table verdicts and Snack or Nope "Safe" answers | Set flag `False`, rebuild |
| `LEGAL_HOLD_CHOCOLATE_ESTIMATOR` | Interactive chocolate methylxanthine dose estimator on `blog/dog-ate-chocolate.html` | Set flag `False`, rebuild; JS preserved in `chocolate_estimator.js` |
| `LEGAL_HOLD_NONESSENTIAL_TRACKING` | GA4 (`G-GRC8LBNEX4`), consent banner load of gtag.js, Cloudflare Web Analytics beacon, AdSense / personalized ads | Set flag `False`, rebuild; IDs stay in `_build.py` |

Held pages keep their URLs (200 with content withheld / replaced), not 404.
