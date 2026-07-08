# Direct Contact Paths - 2026-07-07

Use this with `direct_outreach_sample_findings_2026-07-07.md`.

Only use public contact paths. Do not spam multiple channels at once. Send one message per target, then log it.

## Verified Public Paths

### PoweredADHD

- Website: https://poweredadhd.com/
- X: https://x.com/PwrdADHD
- X alternate found in page: https://x.com/poweredadhd
- Instagram: https://www.instagram.com/powered.adhd/
- YouTube: https://www.youtube.com/@PoweredADHD
- Best first path: X or Instagram DM/comment, then website path if a contact form is visible manually.

### QRhubly

- Website: https://qrhubly.com/
- X: https://x.com/QRhubly
- LinkedIn: https://www.linkedin.com/company/qrhubly/
- Instagram: https://www.instagram.com/qrhubly/
- Best first path: LinkedIn company page or X.

### Leapd

- Website: https://www.leapd.ai/
- Email: mailto:hello@leapd.ai
- X: https://x.com/LeapdAI
- LinkedIn: https://www.linkedin.com/company/leapd
- YouTube: https://www.youtube.com/@Leapd-ai
- Best first path: email to `hello@leapd.ai`, then X if no reply.

## Manual Contact Paths From BetaList

For these, open the BetaList listing and use `Visit Site`, maker profile, product contact form, or visible social link:

- Kandidate AI: https://betalist.com/startups/kandidate-ai
- Vayan AI: https://betalist.com/startups/vayan-ai
- StewAI: https://betalist.com/startups/stewai
- SaaS Design: https://betalist.com/startups/saas-design
- Alsona: https://betalist.com/startups/alsona

## Send Order

1. Leapd by email.
2. PoweredADHD by X or Instagram.
3. QRhubly by LinkedIn or X.
4. Kandidate AI from BetaList/product site.
5. Vayan AI from BetaList/product site.
6. StewAI from BetaList/product site.
7. SaaS Design from BetaList/product site.
8. Alsona from BetaList/product site.

## Logging Command

```bash
python3 action_logger.py log-action --channel "Direct offer" --platform "Direct" --action "Sent personalized $149 QA pitch to TARGET via CONTACT_PATH" --offer "AI-assisted website QA rush" --expected-pay 149 --status sent --next-follow-up 2026-07-08
```
