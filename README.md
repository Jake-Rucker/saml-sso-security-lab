# SAML SSO Security Lab

A hands-on lab where I built a working SAML single sign-on flow, then broke it, then fixed it — and proved the fix actually works.

## Why I built this

I wanted to understand identity attacks past the theory. Reading about assertion replay is one thing; capturing a valid SAML assertion in Burp, replaying it, and watching it succeed is another. This project walks through the whole loop: stand up a real SSO trust relationship, attack it, patch it, and confirm the patch holds.

## Setup

- **Identity Provider (IdP):** Okta (Integrator Free Plan)
- **Service Provider (SP):** Local Flask app using `python3-saml`
- **Attack tooling:** Burp Suite Community + SAML Raider extension

Okta issues a signed SAML assertion, the Flask SP validates the signature and logs the user in. Standard SSO trust chain — nothing exotic yet.

## The attack: assertion replay

Once I had a valid signed assertion captured in Burp, I just... sent it again. And again. Each resend authenticated successfully, because the SP had no protection against reusing an already-consumed assertion. A one-time credential was behaving like a reusable password.

That's the core problem with replay: SAML assertions are meant to be single-use, but "meant to be" doesn't mean "enforced." If nothing on the SP side tracks what's already been consumed, an intercepted assertion is just as good the second time as the first.

## The fix: a replay cache

I added a replay cache on the SP side that stores each assertion's unique ID after it's used. Before accepting an assertion, the SP checks that ID against the cache — if it's already there, the login is rejected.

**Before the fix:** resend the same assertion → authenticates cleanly, every time.
**After the fix:** first send authenticates normally → second send with the identical assertion gets rejected with `assertion_replay_detected`.

Screenshots of both states are in `/screenshots`.

## What I'd extend next

- Test assertion expiry (`NotOnOrAfter`) enforcement independently from replay protection
- Attempt XML Signature Wrapping (XSW) as a second attack class
- Move the replay cache from in-memory to something persistent (Redis) so it survives an SP restart

## Notes

Config values (Okta org ID, cert, endpoints) are redacted from this repo — only the request/response mechanics are shown.
