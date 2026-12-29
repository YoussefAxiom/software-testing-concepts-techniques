# Observations from the session

One observation came out of the run. It is recorded here in full, with the reason it is not filed as a defect, because knowing why something is *not* a bug is part of the job.

## OBS-01: an empty search result gives the user nothing to act on

**Where:** `https://automationexercise.com/products?search=zzzqqq`
**When:** 29 December 2026, 15:06 EET
**Severity if raised:** low, usability
**Status:** open as an observation, not a defect

**Steps to reproduce**

1. Open the catalogue.
2. Search for a term that matches nothing, for example `zzzqqq`.
3. Look at the result area.

**Expected:** the page says no products matched and offers a way out, such as a link back to the full catalogue or a suggestion to check the spelling.

**Actual:** the heading `SEARCHED PRODUCTS` appears with zero products under it. The category and brand sidebar is still there, and the page simply ends. Nothing tells the shopper whether the search ran, whether the site is broken, or whether the term was wrong.

**Why this is not filed as a defect**

No requirement says the site must show an empty-state message. The search does what it was asked: it returned zero matches and it returned them correctly. Calling it a defect would be asserting a requirement that does not exist, which is exactly the mistake a test report should not make.

**What would make it a defect**

If the site's own help page, or its test cases page, promised an empty-state message, then the page would be contradicting a promise it made, and the observation becomes a defect. Worth checking before raising it with the site's owner.

**Why it is still worth writing down**

An empty page with no explanation is where a shopper leaves. The behaviour is correct and the experience is still poor, and a tester who only records pass and fail would have lost that information.

## Checked and found clean

- The brand counts in the catalogue sidebar sum to 34, the same as the number of products on the page. A mismatch here would have been a real data defect; there is none.
- A wrong password produces a generic message rather than one that says which field was wrong. That is the safer design and it is doing its job.
- The empty cart names itself and links back to the catalogue, which is the empty state the search page is missing.
