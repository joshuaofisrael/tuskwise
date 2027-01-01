# Legal holds (reversible) — TuskWise / tuskwise.com

Holds for the 2027-01 legal-gate branch. No destructive deletion. Flip flags in `_build.py` and rebuild to restore.

| Flag | Default on this branch | Effect |
|---|---|---|
| `LEGAL_HOLD_NONESSENTIAL_TRACKING` | `True` | Do not emit GA4 / gtag.js or Cloudflare Web Analytics beacon. IDs `GA_ID` and `CF_BEACON_TOKEN` kept. |
| `LEGAL_HOLD_ADS` | `True` | Do not inject AdSense; hide ad slots. `ADSENSE_PUBLISHER_ID` and empty `ads.txt` kept. |
| `LEGAL_HOLD_CHILD_CONTACT` | `True` | Contact form (FormSubmit) held; adult/teacher instructions only. Prior markup preserved in `_src/pages/contact.html` HTML comment. |

Child-directed / mixed-audience portions documented in `LEGAL_GATE_REPORT.md` and `/privacy.html#audience`: `/games/` and `/teachers/`.
