# Workflows mock-up site, Dec 8 to 9, 2026 (Workflow chat with Cheski)

Saved so nothing is lost overnight. Not for Operations yet: the review is still going on.

## What is here
1. `patches/`: the changes to `cheskib/virtual-shelf-shopping`, as git patches on top of main at 735a9b6. Apply with `git am patches/*.patch`.
2. `site-src/` and `build.mjs`: how the mock-up site is built from the app's own Workflows pages (esbuild + Tailwind, hash routes, stubbed `next/link`, `next/navigation` and the page gate).

## What changed (so far)
1. Big map: side by side, one column per stage (`FlowMap.tsx`).
2. Workflow 23 v3: starts with Cheski's invitation; no email confirm.
3. Workflow 75 added (may be removed: POS is now the only way in).
4. Workflow 1: 1.1 signs up, 1.1.1 store field setup, 1.2 POS read into the store's holding area, 1.2.1 same as last read (skip / overwrite), 1.2.2 duplicates in one read (set aside), 1.3 must-haves per store, set asides instead of "not kept", return arrows, 1.10 into orphan data, private codes never go to orphan data.
5. Workflow 8 redrawn (items missing must-haves; fixed in the store's POS). Workflows 9 and 10 renamed to set asides.
6. `?` help keeps line breaks (lists one per line).

## Open questions for the morning
1. "By inventory": what it means when a store gives inventory.
2. Made-up codes starting with 2: move that check up so they skip length and check digit?
3. How often we read the POS.
4. Boxes 1.6A to 1.9A: "Set aside" or steps we work on?
5. Optional extras: other UPCs, bottle deposit, sale price with dates.
6. Workflow 75: remove, or cut to the POS lane?
