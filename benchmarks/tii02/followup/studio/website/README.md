# E7Q website integration overlay — e7gt.com

**PREVIEW_CANDIDATE / NOT_DEPLOYED** · 27 December 2026

This is a three-route public-safe static overlay. It is not the existing
website repository, a replacement homepage, a deployment or production
E7Q integration. No website repository or hosting control plane has been
verified accessible. Keep PR #103 draft/unmerged; VQ-01 independent.
No customer data, private reviewer corpus, prices or contract terms.

## Files and proposed destinations

| Overlay file | Proposed destination |
|---|---|
| e7q/index.html | https://e7gt.com/e7q/ |
| e7q/studio/index.html | https://e7gt.com/e7q/studio/ |
| e7q/pilot/index.html | https://e7gt.com/e7q/pilot/ |
| e7q/style.css | same-directory stylesheet |

The ZIP includes the exact Studio HTML from E7Q commit
9b57a0411ab389630f05d1415c08307e0271bf7b (Git blob
5a8546106d8c47b3aed1b9e1aec2b7a321bdff01, SHA-256
4b210f405daa12c134b3223b9f7b9351260a473225de7a77a300f3a233646959).
The source tree intentionally does not store a second copy: build.py
copies the adjacent reviewed Studio index and verifies its pin.
Do not modify the historical data or pass it through a minifier or
framework. Product and pilot pages use a local stylesheet and relative
file links; Studio is self-contained and unchanged (use browser Back to return). No analytics, credentials, forms,
API calls, CDN assets or new server dependencies. Initial enquiries use
the existing website's public contact address via user-initiated mailto.

## Rehearse locally

From the repository website directory:
```
python -B build.py --output /tmp/e7q-site-preview --zip /tmp/E7Q_Website_Integration.zip
python -B test_overlay.py /tmp/e7q-site-preview
python -m http.server 8000 --bind 127.0.0.1 --directory /tmp/e7q-site-preview/site
```
For an exported ZIP, extract into a new directory and serve its site/
directory on loopback. Open http://127.0.0.1:8000/e7q/ in a real browser.
The site/ subtree is the deployable overlay; the rest is handoff material.
Do not publish the package root or the ZIP itself as a website root.

## Deployment sequence (not executed)

1. Identify existing e7gt.com repository, production branch, static
   output directory, build/publish provider, route ownership and preview
   process. Verify the three target paths are not already occupied.
2. On a new website-repository branch, copy only the overlay e7q/
   files into the correct static output tree. Keep existing root,
   navigation, redirects, DNS, domain settings, service worker, build
   workflows and other pages unchanged. If a target conflicts, stop
   and ask before replacing anything.
3. Preview branch via the existing hosting system or TuncHub's local
   preview. Verify actual HTML Content-Type and CSS, navigation,
   SHA-256 Studio checks, JSON and sidecar downloads, all tabs, keyboard
   and focus, 1440/1280/390 px and 125% zoom, print, offline/no unexpected
   network, console and link integrity. Confirm host CSP allows only what
   Studio needs; if a stricter host policy blocks it, do not globally
   weaken CSP. Prefer offline demo or a separately reviewed scoped rule.
4. Capture exact preview URL/commit/browser/version and results. Check
   production site's root routes remain unaffected. Obtain owner review.
5. If explicitly authorised later, use the website repo's established
   approval/deployment process. No changes to E7Q's draft PR status,
   production runtime or provider paths; no public price or private data.
   Link the overview from the existing E7Q card only in the reviewed
   website PR. Rollback by reverting the overlay commit through the same
   deploy process, not by altering DNS. Verify old routes afterwards.

TuncHub handoff: see TUNCHUB_HANDOFF.md. User approval and actual
website repository identity remain missing, so no publication attempted.

## Alignment and licensing

Retain E7Q/IR code, representation IDs, criteria, evidence, and existing
licences; adapt only public presentation. EEC-Q, SF, CFS and other
experimental mathematical profiles are not applied by this static
website. No repin, new semantics or architecture change; v0.15 source
boundaries inform presentation, not a new conformance claim. No
protected code or private commercial material. Public code retains its
Apache-2.0 terms; adapted public documentation remains CC BY-SA 4.0
and is attributed to Oleksandr Razinkov. Existing source notices in the
package's separately supplied licence files are reproduced unmodified.
The licensing boundary check is not independent rights certification.
