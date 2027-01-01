"""Reversible legal-gate feature holds for SnoutsWise (legal-gate-2027-01).

Set any flag to False and rebuild (`python3 _build.py`) to restore prior behavior.
IDs for GA4 / Cloudflare beacon / ads.txt remain in `_build.py` even while gated off.
Preserved evidence for held UI lives under `_legal_hold/` (do not delete).
"""

# P0 harm: suspend can-dogs-eat "safe" / yes verdicts (fail closed -> unknown + contact vet / poison line)
LEGAL_HOLD_CAN_DOGS_EAT_SAFE = True

# P0 harm: suspend dog-ate-chocolate interactive toxicity dose estimator
LEGAL_HOLD_CHOCOLATE_ESTIMATOR = True

# P0 privacy/COPPA (animal site): disable GA4, AdSense, Cloudflare Web Analytics beacon and any nonessential tracking / personalized ads sitewide
LEGAL_HOLD_NONESSENTIAL_TRACKING = True
