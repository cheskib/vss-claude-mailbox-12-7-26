# VSS (Virtual Shelf Shopping): all workflows, for review

## What VSS is

VSS gives local liquor stores (grocery stores later, in V2) their own online store that looks like their real shelves. Shoppers walk virtual aisles, tap a bottle on a shelf picture, and order for pickup or delivery.

How it works, in short:
1. A store sends us its POS file (its item list from the register system).
2. We match every item to our master product list by barcode (UPC). Items we don't have yet are found on the web, checked, and added to master with a clean picture.
3. We build the store's aisles and shelf pictures from its items.
4. The store goes live. Prices, stock and pauses come from the store and show at once.
5. Shoppers order; the card gets a hold and is charged after packing. Alcohol is handed over only after an age check (21+, New York).

Words used:
- Master: our one shared list of products, one record per product, used by every store.
- Orphan data: products we know about that no store sells yet.
- HQ / LQ: the high- and low-quality version of each product picture.
- VSS: our side (the people running VSS). "Store" is the liquor store. "Shopper" is the store's customer.
- Cheski: the owner of VSS, who approves every workflow.

## How the workflows are written

Each workflow has a Background (a short real-life example), where it starts ("Came from"), where it ends ("Done"), its Objective, a note with the decisions behind it, and every box with its help text. Box IDs are <workflow>.<n>; side boxes end in a letter (85.6A). Arrows are listed as from > to, with Yes/No labels.

"Drawing approved" means Cheski approved the design. It does not mean the app does it yet: "Built in the app" says how far the code is.

The workflows are in five groups, in this order:
1. New customer POS analysis
2. New customer setup
3. Website products: scrape to master
4. Pictures
5. After a product is live

This set passed two rounds of review by GPT and one by Grok; every point from those reviews is resolved.

THIS IS PART 2 OF 2: the index, then group 5 (After a product is live), Workflows 71 to 108. Part 1 (groups 1 to 4) you have already reviewed.

---

## How to read this

1. Each workflow has an ID, a status (finished, draft, not-drawn), where it starts ("Came from"), its end ("Done") and its Objective.
2. Boxes: start, step, question (yes/no), act (what happens on a side branch), status, objective. Box IDs are <workflow>.<n>, side boxes end in a letter (44.10C).
3. Arrows: from > to, with yes/no labels.
4. "Leads to" and "Comes from" are worked out from the text: every mention of another workflow, plus the big map tags.
5. Tool IDs (T-01 to T-39) are the tools in the Tool tester, Workflow 89.

Status words: "drawing approved" means Cheski approved the drawing. It does NOT mean it works in the app; see the "In the app" column (from a code check, Dec 6 to 16, 2026).

## Connections at a glance

| ID | Name | Drawing | In the app | Comes from | Leads to |
|---|---|---|---|---|---|
| 1 | Where does each POS item go? | drawing approved | mostly built | 2, 3, 7, 8, 9, 11, 21, 23, 24, 26, 69, 76, 77, 80, 82, 88, 104, 105 | 2, 3, 4, 5, 6, 7, 8, 9, 11, 21, 23, 69, 77, 80, 83, 91, 92, 105 |
| 2 | Wrong length | drawing approved | not built | 1, 8, 82 | 1, 11 |
| 3 | Store items | drawing approved | partly built | 1 | 1, 25 |
| 4 | Found in master | drawing approved | partly built | 1, 5, 16, 22, 25, 88 | 16, 79, 88 |
| 5 | Found in orphan | drawing approved | partly built | 1, 6, 21, 82 | 4, 25 |
| 6 | Not found anywhere | drawing approved | partly built | 1, 7, 18, 20, 22 | 5, 17, 18, 19, 20, 21 |
| 7 | PLU check | on hold | partly built | 1 | 1, 6, 25 |
| 8 | Items missing required data | drawing approved | not built | 1, 16 | 1, 2 |
| 9 | Inactive items, set aside | drawing approved | not built | 1, 22, 108 | 1 |
| 11 | Wrong UPC list | drawing approved | not built | 1, 2 | 1 |
| 16 | Quality check on approved products | drawing approved | partly built | 4, 87 | 4, 8, 25, 87 |
| 17 | Site lists and site cards | drawing approved | partly built | 6, 18, 22 | 18, 19 |
| 18 | Search a level's sites | drawing approved | partly built | 6, 17, 19 | 6, 17, 19 |
| 19 | Check one page | drawing approved | partly built | 6, 17, 18, 20 | 18, 42 |
| 20 | Level 3, the open web | drawing approved | partly built | 6 | 6, 19, 21 |
| 21 | Can't identify this item | drawing approved | not built | 1, 6, 20, 82 | 1, 5, 25, 82 |
| 22 | Review a rejected match | drawing approved | not built | 25, 74, 77, 79, 108 | 4, 6, 9, 17, 74, 79 |
| 25 | Master or store only? | drawing approved | partly built | 3, 5, 7, 16, 21 | 4, 22, 74 |
| 26 | Departments we don't have yet | drawing approved | partly built | 41, 81, 105 | 1, 81 |
| 77 | Start a store over | drawing approved | not built | 1 | 1, 22 |
| 80 | What the store sees after a read, by category | drawing approved | partly built | 1 | 1 |
| 81 | Give a product its category, and fix a wrong one | drawing approved | mostly built | 23, 26 | 26, 82 |
| 82 | VSS uploads products into orphan data | drawing approved | not built | 21, 81 | 1, 2, 5, 21, 42 |
| 86 | Daily duplicate check in orphan data and master | drawing approved | partly built | - | - |
| 87 | An item's history page | drawing approved | partly built | 16 | 16, 89 |
| 102 | Store applies on the website | drawing approved | not built | 23, 103 | 23 |
| 23 | Customer application | drawing approved | partly built | 1, 24, 78, 84, 102, 104 | 1, 24, 76, 81, 85, 102, 104 |
| 24 | Store users and customer dashboard access | drawing approved | mostly built | 23, 93, 104 | 1, 23, 93 |
| 104 | New store: from signed up to live | drawing approved | partly built | 23, 106 | 1, 23, 24, 69, 78, 85, 99, 105 |
| 105 | The store's category list (its aisles) | drawing approved | partly built | 1, 104, 106 | 1, 26, 93, 106 |
| 106 | Shelf design | drawing approved | mostly built | 105, 107 | 104, 105, 107 |
| 83 | Store hours, closed days and holidays | drawing approved | mostly built | 1, 76, 84, 99 | 78 |
| 93 | Category managers | drawing approved | not built | 24, 91, 92, 105 | 24, 91, 92 |
| 27 | Set up a site | drawing approved | mostly built | 28, 41 | 28, 41 |
| 28 | Read the site | drawing approved | mostly built | 27, 29, 41 | 27, 29, 39, 41, 42 |
| 29 | Brand, category and duplicates | drawing approved | mostly built | 28, 30, 31, 33, 34, 35, 36, 37, 38, 39 | 28, 30, 31, 33, 34, 35, 36, 37, 38 |
| 30 | cRc kosher check | drawing approved | mostly built | 29, 38, 40 | 29, 31 |
| 31 | Fill in the data | drawing approved | mostly built | 29, 30, 32 | 29, 32 |
| 32 | Into master: data and picture both passed | drawing approved | mostly built | 31, 48 | 31, 48 |
| 33 | Set aside: No brand | drawing approved | partly built | 29, 39 | 29, 34, 39 |
| 34 | Set aside: New brand family, review | drawing approved | mostly built | 29, 33 | 29 |
| 35 | Set aside: Manufacturer unknown or sites disagree | drawing approved | partly built | 29 | 29 |
| 36 | Set aside: Store section isn't one of ours | drawing approved | partly built | 29 | 29 |
| 37 | Set aside: No category found | drawing approved | partly built | 29 | 29, 39 |
| 38 | Set aside: Look-alikes, or same barcode with a big size gap | drawing approved | partly built | 29, 50 | 29, 30 |
| 39 | Bring back something deleted (data) | drawing approved | partly built | 28, 33, 37 | 29, 33 |
| 40 | Monthly cRc list update | drawing approved | partly built | - | 30 |
| 41 | Blocked sites: Try again | drawing approved | partly built | 27, 28 | 26, 27, 28 |
| 42 | Take in the picture and check it | drawing approved | mostly built | 19, 28, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 62, 63, 64, 65, 66, 67, 69, 82, 90 | 43, 50, 54, 56, 67 |
| 43 | AI look 1, on the original | drawing approved | mostly built | 42, 44, 45, 49, 50, 51, 52, 53, 58 | 44, 49, 51, 52, 53, 54, 57, 58, 67 |
| 44 | Remove the background, check the cut-out | drawing approved | partly built | 43, 45, 49, 51, 52, 55, 57, 58, 59, 60, 62, 63, 64 | 43, 45, 47, 55, 56, 59, 60, 62, 63, 64, 65 |
| 45 | AI look 2, on the cut-out | drawing approved | mostly built | 44, 46, 47, 55, 59, 60, 62, 63, 65, 66 | 43, 44, 46, 47, 51, 52, 53, 55, 64, 65, 66, 67 |
| 46 | VSS checks the picture (Good / No good) | drawing approved | mostly built | 45, 47, 48 | 45, 47, 48, 55 |
| 47 | Letters to fix | drawing approved | mostly built | 44, 45, 46, 48, 56, 63, 64, 65 | 45, 46, 48 |
| 48 | Make the HQ, the LQ and the enhanced-text LQ | drawing approved | mostly built | 32, 46, 47 | 32, 46, 47 |
| 49 | Set aside: Box | drawing approved | mostly built | 43 | 42, 43, 44 |
| 50 | Set aside: Same picture as another product | drawing approved | mostly built | 42 | 38, 42, 43 |
| 51 | Set aside: Box bits | drawing approved | mostly built | 43, 45 | 42, 43, 44 |
| 52 | Set aside: Not just the bottle | drawing approved | mostly built | 43, 45 | 42, 43, 44 |
| 53 | Set aside: Watermark | drawing approved | mostly built | 43, 45 | 42, 43 |
| 54 | Set aside: Wrong size picture | drawing approved | partly built | 42, 43 | 42 |
| 55 | Set aside: Background didn't come off right | drawing approved | mostly built | 44, 45, 46 | 42, 44, 45, 90 |
| 56 | Set aside: Too small | drawing approved | mostly built | 42, 44 | 42, 47, 90 |
| 57 | Set aside: Back of the bottle | not needed (kept for the record) | mostly built | 43 | 42, 44, 90 |
| 58 | Set aside: Wrong angle | drawing approved | mostly built | 43 | 42, 43, 44, 90 |
| 59 | Set aside: Cut off | drawing approved | mostly built | 44 | 42, 44, 45, 90 |
| 60 | Set aside: Tilted | drawing approved | mostly built | 44 | 42, 44, 45, 90 |
| 61 | Set aside: Bad cut-out | not needed (kept for the record) | - | - | - |
| 62 | Set aside: Too dark | drawing approved | partly built | 44 | 42, 44, 45, 90 |
| 63 | Set aside: Still soft | not needed (kept for the record) | mostly built | 44 | 42, 44, 45, 47, 90 |
| 64 | Set aside: Glare or label lighting | drawing approved | partly built | 44, 45 | 42, 44, 47, 90 |
| 65 | Set aside: Name can't be read | drawing approved | mostly built | 44, 45 | 42, 45, 47, 90 |
| 66 | Set aside: Wrong picture (different product) | drawing approved | partly built | 45 | 42, 45, 67 |
| 67 | Bring back something deleted (pictures) | drawing approved | partly built | 42, 43, 45, 66 | 42 |
| 68 | Set aside: Label lighting | not needed (kept for the record) | - | - | - |
| 69 | The store's own pictures | on hold | - | 1, 104 | 1, 42 |
| 72 | A store picture when master already has one | on hold | - | - | - |
| 89 | Tool tester: picture and data tools | drawing approved | partly built | 87, 91, 92 | - |
| 90 | Find a better picture | drawing approved | partly built | 55, 56, 57, 58, 59, 60, 62, 63, 64, 65, 103 | 42 |
| 71 | Store values vs master | drawing approved | partly built | 74 | 74, 88, 91 |
| 73 | Pause an item | drawing approved | not built | 76, 91, 107, 108 | - |
| 74 | Master changes reach the stores | drawing approved | not built | 22, 25, 71 | 22, 71, 79 |
| 76 | Sell by inventory | drawing approved | partly built | 23, 85, 92, 108 | 1, 73, 78, 83, 84, 85, 92 |
| 78 | Shopper cart and checkout | drawing approved | partly built | 76, 83, 104 | 23, 84, 85, 94, 98, 99 |
| 79 | The store says it is right and we are wrong | drawing approved | not built | 4, 22, 74, 88, 103 | 22 |
| 84 | Messages between the store and shoppers | drawing approved | partly built | 76, 78, 85, 99, 103 | 23, 83, 85 |
| 85 | An order with an item not in stock | drawing approved | not built | 23, 76, 78, 84, 97, 99, 104, 108 | 76, 84 |
| 88 | How a store's product is kept | drawing approved | partly built | 4, 71, 91 | 1, 4, 79 |
| 91 | Price check | drawing approved | not built | 1, 71, 93, 108 | 73, 88, 89, 93 |
| 92 | Low-stock alerts | drawing approved | partly built | 1, 76, 93 | 76, 89, 93 |
| 94 | Alcohol pickup: age check | drawing approved | - | 78 | 96 |
| 95 | Alcohol delivery: age check | drawing approved | - | 97 | 96 |
| 96 | Known customer | drawing approved | - | 94, 95 | - |
| 97 | Turning on delivery | drawing approved | - | - | 85, 95 |
| 98 | Store insights: weekly report | drawing approved | - | 78 | - |
| 99 | Scheduled orders | drawing approved | - | 78, 104 | 83, 84, 85 |
| 100 | Store downloads its customers | drawing approved | - | - | - |
| 101 | Powered by VSS | drawing approved | - | - | - |
| 103 | Every message to VSS lands in super admin Messages | drawing approved | partly built | - | 79, 84, 90, 102 |
| 107 | Shelf refresh | drawing approved | partly built | 106, 108 | 73, 106, 108 |
| 108 | Taking a product off the shelf | drawing approved | partly built | 107 | 9, 22, 73, 76, 85, 91, 107 |

Counts: 94 drawing approved, 4 not needed (kept for the record), 3 on hold. "Comes from" and "Leads to" are mentions in the text plus big map tags, not tested routes.

Not linked to any other workflow: 61, 68, 72, 86, 100, 101


## Files

1. pos-analysis.md: New customer POS analysis
2. customer-setup.md: New customer setup
3. website-products.md: Website products: scrape to master
4. pictures.md: Pictures
5. after-live.md: After a product is live

# Group: After a product is live (/admin/workflows/after-live)


## Workflow 71: Store values vs master

Status: drawing approved, version 3

Scenario: A store changes a detail on one of its items, for example Store B changes its Merlot's region to Napa. VSS looks at it, decides whether master should take it, and always messages the store.

Came from: The store's dashboard: a store fills in or changes a value

Done: VSS has looked at the store's change and messaged the store

Objective: Master gets the good values, and every store change gets an answer

Note: V2 (Cheski, Dec 16, 2026): store edits are off in V1. In V1 a store can't change a product detail; it tells VSS about a mistake (Workflow ID 79), VSS decides, and a fix reaches every store (Workflow IDs 74 and 88). This workflow is how store edits will work in V2. Once a store changes a product detail, that detail is the store's (Cheski, Dec 14, 2026). Only that detail: everything else still follows master (Workflow ID 88). Its value shows everywhere in its store, search and filters included. We never change it, even when master improves; the store only gets a notice (Workflow ID 74) and can press "Use VSS's version" to follow master again. A rejected value is marked so anyone can see it was rejected (Cheski, Dec 8, 2026).

Built in the app: partly. Have: A store's edit of a product detail is saved on its own store copy, with an audit row per field (app/api/products/route.ts PATCH); A per-store, per-detail override table with who and when (prisma/schema.prisma StoreProductOverride, lib/masterCatalog.server.ts); A table for store values VSS may want in master, with open, promoted or dismissed and who decided (prisma/schema.prisma MasterContribution). Missing: The override and contribution tables are not used by any screen or route yet; Store vs master list for VSS (71.3) (not found); Bring into master or Mark it Rejected buttons (71.4, 71.4A) (not found); Master gets the value and it goes to other stores (71.5) (not found); Message to the store by email and dashboard (71.6) (not found)

Boxes:
- 71.1 [start] Start: a store changes a detail | Name, size, picture, description
  Help: On its dashboard, Products, the store changes a product detail on an item it carries.

Price, stock and aisle don't count: those are always the store's.

Example: Store B changes its Merlot's region from Sonoma to Napa.
- 71.2 [step] The store's value is saved | Only that detail; it shows in its store
  Help: The moment the store changes a detail, that value is saved as the store's own (Workflow ID 88). Only that detail: everything else still follows master.

Its value shows everywhere in its store, search and filters included. We never change it again, even when master improves. The store gets a notice instead (Workflow ID 74).

Example: shoppers at Store B see Napa, and find it under Napa.
- 71.3 [step] Store vs master list | Item, detail, both values, store
  Help: The change goes on a list for VSS: the item, the detail, master's value, the store's value and which store.

Example: Merlot, region, master Sonoma, Store B Napa.
- 71.4 [question] Bring it into master? | VSS decides
  Help: Is the store right, and should master take this value?

Example: the label says Napa: yes.
- 71.4A [step] Mark it Rejected | Who and when
  Help: Master stays as it is. The value is marked Rejected, with who decided and when, so anyone can see it.

The store still keeps its own value.

Example: rejected by VSS, Dec 14: the label says Sonoma.
- 71.5 [step] Master gets the value | Every other store gets it (Workflow ID 74)
  Help: Master takes the store's value. Workflow ID 74 sends it to every other store that carries the item.

The store that sent it keeps its own value; nothing switches over.

Example: master Merlot is now Napa; Stores A and C get Napa.
- 71.6 [step] Message the store | VSS types it: email and dashboard
  Help: Either way, VSS writes the store a message in its own words. It goes by email and to the store's dashboard.

No fixed template for now.

Example, yes: "Thanks for the update on the Merlot. We changed it for every store."
Example, no: "Thanks. We checked the label and kept Sonoma; your item still shows Napa."
- 71.99 [objective] Objective: every store change gets an answer | Good values go into master
  Help: Done when VSS has decided on the change and messaged the store.

Example: 5 store changes this week: 3 into master, 2 rejected, 5 messages sent.

Arrows:
- 71.1 > 71.2
- 71.2 > 71.3
- 71.3 > 71.4
- 71.4 > 71.4A (No)
- 71.4 > 71.5 (Yes)
- 71.5 > 71.6
- 71.4A > 71.6
- 71.6 > 71.99

Comes from: 74. Leads to: 74, 88, 91.

## Workflow 73: Pause an item

Status: drawing approved, version 3

Scenario: A store needs to stop selling an item for a while, for example the Merlot delivery is late until Friday. It pauses the item so nobody can order it, and it comes back on its own date or when the store presses Resume.

Came from: The store, on the customer dashboard

Done: the item is turned back on

Objective: No orders for a paused item

Note: Shoppers see Currently unavailable. Not the same as Discontinue; works for POS stores too (Cheski, Dec 8, 2026). A pause is manual (Cheski, Dec 14, 2026): only the store turns it back on, by Resume or the until date it picked. Stock counts never undo a pause. Stores that count inventory: an item at 0 is treated the same way (Currently unavailable, no Add to cart) and comes back when stock is above 0. We'll see what stores say and change it if they ask.

Built in the app: not. Have: A store can turn an item off for online sale on What We Sell Online, a different, open-ended switch (app/shop/[storeSlug]/admin/product-approval/page.tsx); Checkout gets a fresh quote and stops if the cart can't be confirmed (app/api/orders/quote/route.ts); Where VSS keeps the stock, an item at 0 can't be ordered (lib/shopperCommerceState.ts, lib/vssStock.server.ts). Missing: A Pause button with an optional until date (73.1) (not found); 'Currently unavailable' label with no Add to cart for a paused item (73.2) (not found); Telling the shopper a paused item was taken from an open cart while the rest checks out (73.3) (not found); Resume button and turning back on at the until date (73.4) (not found)

Boxes:
- 73.1 [start] Start: the store pauses an item | From the customer dashboard, with an optional until date
  Help: The store presses Pause on an item. It can pick a date to turn it back on, or leave it blank. Example: the store pauses the Merlot until Friday because the delivery is late.
- 73.2 [step] Stop new orders right away | Marked Currently unavailable, no Add to cart
  Help: From that moment nobody can add it to a cart. It stays on the shelf, marked Currently unavailable, so the shelf has no gap. Example: a shopper sees the Merlot with a Currently unavailable tag and no Add button.
- 73.3 [step] Block it in carts already open | Shopper is told, the rest checks out
  Help: If it is already in someone's cart, it cannot be checked out. The cart shows why, and the shopper can still buy everything else. Example: "Merlot is currently unavailable and was taken out of your order."
- 73.4 [act] Turn it back on | The store presses Resume, or the until date comes
  Help: Only the store brings it back: it presses Resume, or the until date it picked comes. A stock count from the POS never turns it back on. Example: on Friday the Merlot can be ordered again.
- 73.5 [objective] Objective: no orders for a paused item | Not new ones, not ones in a cart
  Help: Done. While an item is paused, nobody can buy it. Example: 0 Merlot orders while it was paused.

Arrows:
- 73.1 > 73.2
- 73.2 > 73.3
- 73.3 > 73.4
- 73.4 > 73.5

Comes from: 76, 91, 107, 108. Leads to: -.

## Workflow 74: Master changes reach the stores

Status: drawing approved, version 5

Scenario: Master gets fixed or gets something new, for example Buffalo Trace's size changes from 1.75 L to 750 ml. Every store that carries it shows the change and hears about it.

Came from: Master changes: a fix from Workflow ID 22, our research, or Workflow ID 71 or 72

Done: every store that carries the item has been told

Objective: Every store shows every master change and hears about it

Note: Every store's item follows master in every detail (Cheski, Dec 16: store edits are off in V1 and come back in V2). Price, stock and aisle are always the store's and don't count. A store doesn't fix anything itself: it tells us (Workflow ID 79), VSS decides, and a fix reaches every store.

Built in the app: not. Have: Each store copy points to its master (sourceMasterId), so the stores that carry an item can be found (lib/masterResearchApply.server.ts); Email, text and WhatsApp sending with an audit row (lib/notifications/notify.ts). Missing: A master change is never passed to store copies today (lib/masterImageHandoff.ts) (74.4); Email and dashboard notice to the store about a master change (74.5) (not found)

Boxes:
- 74.1 [start] Start: master changes | A value or a picture
  Help: Master gets a fix or something new.

It can come from:
1. A store that was right (Workflow ID 22)
2. Our research
3. A store value or picture we made master (Workflow ID 71 or 72)

Example: master Buffalo Trace changes from 1.75 L to 750 ml.
- 74.2 [step] Find every store that carries it | Every store with this item
  Help: Every store that has this item on its list.

Example: 3 stores carry Buffalo Trace: A, B and C.
- 74.4 [step] Every store shows the change | Right away; nothing is copied
  Help: Every store's item reads its details from master, so it shows the change the moment master changes. Nothing has to be copied. In V1 a store can't keep its own version of a detail (Cheski, Dec 16); that is V2.

Example: Stores A, B and C all show 750 ml right away.
- 74.5 [step] Tell the store | Dashboard notice; email if it wants one
  Help: Every store that carries the item is told about every change, big or small (Cheski, Dec 16). It always gets a notice on its dashboard, to read or not. It also gets an email unless it turned those emails off in its settings.

Example: "We changed an item you carry: Buffalo Trace, size 1.75 L is now 750 ml. Your item shows it now."

If the store thinks it's a mistake, it tells us (Workflow ID 79), and VSS decides.
- 74.99 [objective] Objective: every store hears about every master change | Every store shows what master has
  Help: Done when every store that carries the item shows the change and has been told.

Example: A, B and C updated and told.

Arrows:
- 74.1 > 74.2
- 74.2 > 74.4
- 74.4 > 74.5
- 74.5 > 74.99

Comes from: 22, 25, 71. Leads to: 22, 71, 79.

## Workflow 76: Sell by inventory

Status: drawing approved, version 4

Scenario: A store keeps its POS stock accurate and chose to sell by inventory, for example Main Street Wines. We read its stock through the day, and a shopper can only buy what the store really has.

Came from: Workflow ID 23, box 23.4.1: the store chose "by inventory" at sign-up, or switched to it later

Done: a shopper can only buy what the store has

Objective: Never sell an item the store doesn't have

Note: Only for stores that sell by inventory. Other stores sell by active items: every active item can be ordered, and the store deals with shortages after the sale (Workflow ID 23, box 23.4.1) (Cheski, Dec 9). Out of stock stays on the shelf as Currently unavailable; inactive comes off the shelf. Dec 14 (Cheski): at 0 there is no Add to cart (same as a pause, Workflow ID 73). Card rule (Cheski, Dec 14, 2026, replaces Dec 9's no-hold rule): at checkout we put a hold on the card for the order total. After the order is packed we charge only what is in the bag; the rest of the hold drops off. No refunds, no refund fees. Every card processor we connect must support holds; Operations checks each one. Telling the POS about the sale: if the store's POS lets us, we send the sale in ourselves. If not, the store scans the barcodes on our pick sheet at its register. Between reads we subtract what we sold, so we never sell the same bottle twice. Stock is checked 4 times: on the shelf, at Add to cart, with a live POS read at checkout, and when the store packs. The final charge comes only after all 4. Canceled order (Cheski, Dec 16): if the order is canceled at any point before the charge, by the store or because nothing is left, the hold comes off the card right away, nothing is charged, and the shopper is told. A shopper canceling online is V2.

Later:
- Version 2, not now: restock times ("in by tomorrow"), so the shopper can still check out with a later pickup.
- Low-stock alerts (Cheski, Dec 14): tell the store when an item is running low, by email and on its dashboard. Based on its stock and how fast it sells, online and in the store. Also: items shoppers tried to buy while they were out. A way into the store's buying, beyond what its POS shows. To draw as its own workflow.

Built in the app: partly. Have: 'Sells by inventory' setting chosen at sign-up and shown on the admin Stores page (prisma/schema.prisma posSellsByInventory, app/admin/stores/page.tsx); POS reads at opening, every hour and closing for stores that sell by inventory (lib/storePos/readSchedule.ts, app/api/cron/pos-reads/route.ts); Each read keeps the POS stock in the store's POS copy (lib/storePos/posReadRun.server.ts); Where VSS keeps stock, the order reserves it and can't oversell (lib/vssStock.server.ts). Missing: The POS stock read does not set what is in stock on the shelf (76.3, 76.3A); Read the POS once more at checkout (76.5, 76.6) (not found); Hold on the card at checkout and charge only what is in the bag (76.7, 76.10): checkout keeps only the card's last 4 digits, no processor call; Packing check and hand-off to Workflow ID 85 (76.8, 76.8A) (not found); Sending the sale into the POS or a pick sheet scan (76.9) (not found)

Boxes:
- 76.1 [start] Start: the store sells by inventory | Chosen at sign-up (23.4.1), or switched later
  Help: The store told us its POS stock is accurate, so we sell by it.

A store can switch at any time between "by inventory" and "I manage it".

At setup we also ask its restock time, one for the whole store, in business days: how long it takes to get new stock in. Shoppers see it on a sold-out item.

Business days skip the days the store is closed: its weekly days off and its holidays (Workflow ID 83). Example: 1 business day, ordered Friday, store closed Saturday and Sunday: back Monday.

Inventory is required data for this store (Workflow ID 1, box 1.3).

Example: Main Street Wines keeps its stock up to date and chose "by inventory".
- 76.2 [step] We read its stock | At opening, every hour, full read at closing
  Help: Only while the store is open, on its local time. Nothing overnight.

1. A read when it opens
2. An update every hour
3. A full read when it closes

The store also has 3 extra "Read now" reads a day (Workflow ID 1, box 1.6).

Example: Main Street Wines opens at 10 am. We read at 10, 11, 12 and so on, and a full read at closing.

Between reads we subtract what we sold since the last read. Example: the 2 pm read says 2 Buffalo Trace; we sell 2 at 2:10; we show 0 until the next read.
- 76.3 [question] In stock? | On the shelf and at Add to cart
  Help: We check each item's stock: the last read, minus what we sold since. We check when the shelf shows it, and again when a shopper presses Add to cart.

We check the amount, not just above 0. A shopper can add up to what is in stock, no more. If they ask for more, the cart takes what there is and says so.

Example: the shopper wants 2 Buffalo Trace, 1 is in stock. The cart takes 1 and shows: "Only 1 left. We added 1."
- 76.3A [act] Currently unavailable | No Add to cart / Back on when stock is above 0
  Help: The item stays on the shelf, but it can't go in a cart (Cheski, Dec 14, same as a pause, Workflow ID 73).

A shopper who clicks it sees: "This item is currently unavailable. It should be back in 1 business day. Please check with the store to confirm." The time is the store's restock time, counted in the store's business days (Workflow ID 83).

When a later read shows stock above 0, it is on again by itself.

Different: an item the store makes inactive comes off the shelf (Workflow ID 1, box 1.11).

Example: Tito's 1.75 L sold out at 2 pm. At the 3 pm read it shows as Currently unavailable.
- 76.4 [status] In the cart | Shoppers can buy it
  Help: The item is on the shelf and in the shopper's cart.

Example: 2 Buffalo Trace 750 ml in the cart.
- 76.5 [step] A shopper checks out | We read the POS once more
  Help: Before the order goes through, we read the store's POS one more time. Stock can change between hourly reads.

The same read catches price changes (Workflow ID 78).

Example: a shopper checks out at 2:40 pm with 2 bottles of Buffalo Trace.
- 76.6 [question] Still in stock? | Every item in the cart
  Help: Does the store still have enough of each item, in the amount in the cart?

Example: the shopper has 2 in the cart, the POS now says 1 left: no. The shopper is told before the order goes through and can keep 1 (Workflow ID 85).
- 76.6A [act] Not in stock | Next: Workflow ID 85
  Help: An item ran out between reads. We don't charge anything; the order goes to the owner first (Workflow ID 85).

Example: the shopper wants 2 Buffalo Trace, the POS says 1 left.
- 76.7 [step] Hold the amount on the card | Nothing is charged yet
  Help: At checkout we put a hold on the card for the order total (Cheski, Dec 14). A bad card or not enough money shows up right here, before the store pulls anything.

A hold lasts about 7 days.

Example: order total $64: $64 is held on the shopper's card.
- 76.8 [question] The store packs it: all there? | Its count can still be wrong
  Help: The store packs the order from the pick sheet. Even a store that counts its stock can be wrong: a broken bottle, a miscount.

Example: the sheet says 2 Buffalo Trace, the shelf has 1: no.
- 76.8A [act] Something isn't there | Next: Workflow ID 85
  Help: The owner tells the shopper what is missing and when it can be in. The shopper says yes or no by text or WhatsApp (Workflow ID 84). Nothing is charged until the order is settled (Workflow ID 85).

Example: "We have 1 Buffalo Trace, not 2. The second can be in Friday. OK?"
- 76.9 [act] The sale reaches the POS | We send it in, or the store scans the pick sheet
  Help: Two ways, depending on the store's POS:

1. If its POS lets us, we send the sale in ourselves. The count drops by itself.

2. If not, the store gets a pick sheet with the order: each item with its barcode, one barcode per bottle. The store scans the barcodes at its register, and checks the customer out. Its POS count drops.

Example: order 1042, 2 Buffalo Trace 750 ml: the sheet shows 2 barcodes; the clerk scans both.

We only ever send sales into a store's POS, never product changes: our connection can't change the store's item list or prices.
- 76.10 [step] Charge the final amount | What is in the bag; the rest drops off
  Help: Once the order is packed, we charge only what is in the bag. The rest of the hold drops off by itself. No refund, no refund fee.

A back order (Workflow ID 85) is charged separately when it comes in.

Example: $64 was held; the store had 1 Buffalo Trace, not 2: we charge $32 and $32 drops off.
- 76.11 [objective] Objective: never sell what the store doesn't have | And the POS always knows what was sold
  Help: A shopper only pays for items the store has, and the store's count stays right.

Example: Main Street Wines' POS shows 4 Buffalo Trace left after the order.

Arrows:
- 76.1 > 76.2
- 76.2 > 76.3
- 76.3 > 76.3A (No)
- 76.3 > 76.4 (Yes)
- 76.4 > 76.5
- 76.5 > 76.6
- 76.6 > 76.6A (No)
- 76.6 > 76.7 (Yes)
- 76.7 > 76.8
- 76.8 > 76.8A (No)
- 76.8 > 76.9 (Yes)
- 76.9 > 76.10
- 76.10 > 76.11

Comes from: 23, 85, 92, 108. Leads to: 1, 73, 78, 83, 84, 85, 92.

## Workflow 78: Shopper cart and checkout

Status: drawing approved, version 4

Scenario: A shopper fills a cart at Main Street Wines at 4:45 PM. The store closes at 5:00 PM and needs 10 minutes to put an order together. While the shopper decides, one wine's price drops and one bottle sells out. The shopper should see all of it before paying, get a pickup time the store can really meet, and pay only for what ends up in the bag.

Came from: A shopper with an account, shopping at one store

Done: the order is packed, charged for what is in the bag, and ready

Objective: No surprises: the right price, a time the store can meet, and pay only for what you get

Note: Built from Cheski's decisions of Dec 9, Dec 11 and Dec 14. Card rule (Dec 14): a hold at checkout for the total; after packing, charge only what is in the bag; the rest of the hold drops off. No refunds. Every card processor must support holds; Operations checks each one (WF-020). Delivery (Cheski, Dec 15): by zip code; every delivery has a delivery charge, set at sign-up; the address keeps how to get in and who to call. Pickup and paying (Cheski, Dec 15): pickup inside or curbside (with the car); the shopper can pay at pickup or delivery, by card or cash, and says how much cash so the change comes with the order. Shopper accounts (Cheski, Dec 18): in V1 each store has its own shopper accounts; one login for every store is for V2. A shopper can delete their own account: the login and personal details go, but the store's order records and age checks are kept, for the store's books and as proof of the age check. The full rules for deleting are for V2. Receipt (Dec 18): when the final charge is taken after packing, the shopper gets a receipt by email and text with the final amount, so a lower total is never a surprise. Sales tax (Dec 18): each item's taxable yes/no comes from the store's POS (Workflow ID 1, 1.3); the rate is the store's local rate; tax shows at checkout, is in the card hold, and is on the receipt.

Later:
- Shipping by UPS or FedEx (mail order): later, only if a store wants it. We don't connect to a carrier now (Cheski, Dec 15)
- Version 2: restock times ("in by tomorrow"), so a shopper can check out with a later pickup (Workflow ID 76)
- Store hours and closed days themselves: Workflow ID 83
- Messages between the store and the shopper: Workflow ID 84
- How much the delivery charge is
- Version 2: a problem after pickup (broken or wrong item, refund, a shopper disputing the charge with their bank): customer service, not this workflow (Cheski, Dec 18)
- Version 2: one shopper login for every store, and the full rules for deleting an account (Cheski, Dec 18)

Built in the app: partly. Have: A checkout page for every store, with pickup, local delivery and a ship option turned off (/shop/[store]/checkout); Order numbers: last name and 4 digits; Curbside: the car description, saved for next time, and the "I'm here" buttons; Pay at pickup; Store settings: delivery zip codes, delivery fee, minimum order, time to put an order together; Delivery contact name, phone, and text or WhatsApp; Shopper sign-up with the 21 or older confirmation. Missing: How much cash the shopper will pay with, so the change comes with the order; Door code, apartment, and meet outside or come in; Telling the shopper about a price change in the cart; The last POS read before paying; The card hold, and charging after packing

Boxes:
- 78.1 [start] Start: a shopper fills a cart | At one store
  Help: The shopper has an account, and confirmed at sign-up that they are 21 or older.

A cart belongs to one store.

Example: a shopper puts 3 bottles from Main Street Wines in the cart.
- 78.2 [step] Prices in the cart stay current | A change: the shopper is told
  Help: If a price changes while it's in the cart, up or down, the shopper is told right away and the cart shows the new price. The shopper keeps the item or takes it out (Cheski, Dec 9).

A sold-out item can stay in the cart. It is handled in Workflow ID 85.

Example: a wine drops from $19.99 to $17.99. The shopper sees: "Price changed: now $17.99".
- 78.3 [question] Delivery? | Only if the store offers it
  Help: Each store sets whether it offers pickup, delivery, or both (Cheski, Dec 11). The shopper only sees what the store offers. If it offers only one, nobody is asked.

Example: Main Street Wines offers both. The shopper picks delivery.
- 78.3A [step] Pickup: inside or curbside | Curbside: which car? Then 78.7
  Help: Pickup at the store, in two ways:
1. Inside, at the counter
2. Curbside: the store brings it out to the car. The shopper says what car (color, make, model). It can be saved for next time

On the day, the shopper taps "I'm here" (or "Running 5 minutes late") and the store sees the order number and the car.

Example: curbside, gray Honda Odyssey.
- 78.4 [step] The delivery address | Address, how to get in, who to call
  Help: The shopper picks a saved address or types a new one. Saved with the address, so it's asked once (Cheski, Dec 15):
1. Apartment, floor, building name
2. A code or buzzer to get in
3. Meet the driver outside, or the driver comes to the door
4. Who the driver calls on the way: name and phone
5. Anything else for the driver

Example: 40 Oak Avenue, Apt 3, buzzer 3B. Driver comes up. Call Sarah, 555-0142.
- 78.5 [question] Does the store deliver there? | Its delivery area, by zip code
  Help: Each store sets the zip codes it delivers to (Cheski, Dec 15).

Example: Main Street Wines delivers to 3 zip codes. 40 Oak Avenue is in one of them.
- 78.5A [act] Outside the delivery area | Pickup, or another address
  Help: The shopper is told before paying: "Main Street Wines doesn't deliver to this address." They can switch to pickup or use another address.

Never found out after paying.
- 78.6 [step] Add the delivery charge | And its minimum order, if any
  Help: Every delivery has a delivery charge (Cheski, Dec 15). It is added to the order and shown before paying.

The store sets it when it signs up (Workflow ID 23), with its delivery zip codes. How much is decided later.

Example: delivery $5.

A store can also set a minimum order for delivery. It can be $0.
- 78.7 [step] Pick a time | Only times the store can meet
  Help: Checkout only offers times the store can meet (Cheski, Dec 11):
1. The earliest is now plus the time the store needs to put an order together (set at sign-up, 10 minutes by default)
2. Never after the last pickup time, or the last same-day delivery time
3. Store closed (nights, Shabbos, holidays): the first choice is when it opens

The shopper always sees what to expect. Nothing is promised that the store can't meet.

Example: the store closes at 5:00 PM, last pickup 4:50 PM. An order at 4:45 PM shows "Ready tomorrow from 10:00 AM" first.
- 78.8 [question] Anything changed in the POS? | One last read before paying
  Help: Right before paying, we read the store's POS once more (Cheski, Dec 9).

We look for:
1. A price change
2. An item that sold out

Example: one bottle sold out 5 minutes ago.
- 78.8A [act] The shopper sees the changes | Keeps or removes. Then 78.9
  Help: Every change is shown before the shopper pays. The shopper keeps or removes each item. A sold-out item that is kept goes to Workflow ID 85 after checkout.

Example: "Tito's 1.75L just sold out. Keep it and wait, or remove it?"
- 78.9 [question] Pay now by card? | Or pay at pickup or delivery
  Help: The shopper picks how to pay:
1. Now, by card online (78.10)
2. At pickup or delivery, by card or cash (78.9A)

Example: the shopper picks cash at delivery.
- 78.9A [step] Pay at pickup or delivery | Card or cash. Then 78.11
  Help: The shopper pays when the order is handed over, by card or cash.

Cash: the shopper says how much they will pay with, so the store brings the change with the order.

Example: the order is $57.50. "I'll pay with $100." The driver brings $42.50 in change.
- 78.10 [step] Hold the total on the card | Nothing is charged yet
  Help: At checkout the card gets a hold for the order total. Nothing is charged yet (Cheski, Dec 14).

It goes through the store's own card processor. Every processor we connect must support holds; Operations is checking each one (WF-020).

A bad card shows up here, before the store packs anything.

Example: a $62.97 hold.
- 78.11 [status] The order goes to the store | With its order number
  Help: The store gets the order, with its order number: the shopper's last name and 4 digits (example: Cohen-4821). The shopper and the store both use it when they call. The shopper gets a confirmation that says what to expect: the pickup or delivery time, and, if the store is closed, when it will confirm.

The shopper can reach the owner by text or WhatsApp (Workflow ID 84).

Example: "Main Street Wines is closed. They will confirm your order Sunday at 10 AM."
- 78.12 [question] Packed: is everything there? | The store packs the order
  Help: The store packs the order and marks what is in the bag.

Example: all 3 bottles are there.
- 78.12A [act] Something isn't there | Workflow ID 85
  Help: An item is missing. The order goes on hold and the owner and the shopper decide (Workflow ID 85).

Example: one bottle broke in the back.
- 78.13 [step] Charge what's in the bag | Paid by card online. The rest drops off
  Help: We charge only what is actually in the bag. The rest of the hold drops off. No refunds, no refund fees (Cheski, Dec 14).

Example: hold $62.97, all there: charged $62.97.

Paying at pickup or delivery: the shopper pays the final amount then.
- 78.14 [status] Ready for pickup or on its way | Curbside: brought to the car. ID checked
  Help: The shopper is told the order is ready, or on its way.

Curbside: the store brings it out to the car.

The store checks ID at pickup or delivery: 21 or older. The sign-up confirmation is not enough on its own.

Example: "Your order is ready at Main Street Wines."
- 78.99 [objective] Objective: no surprises at checkout | Right price, a time the store can meet, pay for what you get
  Help: The shopper sees every change before paying, gets a time the store can really meet, and pays only for what is in the bag.

Example: the shopper picks up at 10:15 AM, as promised, and pays $62.97.

Arrows:
- 78.1 > 78.2
- 78.2 > 78.3
- 78.3 > 78.3A (No)
- 78.3 > 78.4 (Yes)
- 78.4 > 78.5
- 78.5 > 78.5A (No)
- 78.5 > 78.6 (Yes)
- 78.6 > 78.7
- 78.7 > 78.8
- 78.8 > 78.8A (Yes)
- 78.8 > 78.9 (No)
- 78.9 > 78.9A (No)
- 78.9 > 78.10 (Yes)
- 78.10 > 78.11
- 78.11 > 78.12
- 78.12 > 78.12A (No)
- 78.12 > 78.13 (Yes)
- 78.13 > 78.14
- 78.14 > 78.99

Comes from: 76, 83, 104. Leads to: 23, 84, 85, 94, 98, 99.

## Workflow 79: The store says it is right and we are wrong

Status: drawing approved, version 2

Came from: The store's dashboard: any item on its shelf

Done: VSS has the store's complaint to review

Objective: Every time a store says we are wrong, VSS hears about it and answers

Note: The store reports it; VSS decides (Workflow ID 22). The item comes off the store's shelf while we look: the store said it is wrong, so we don't sell it. If we find the store was wrong, it goes back on. Before this, the item was already on the store's shelf (matched in Workflow ID 4 or 6).

Built in the app: not. Have: Shoppers (not stores) can report a problem with a listing, with a reason list (app/api/listing-report/route.ts). Missing: A store's 'you are wrong' button on an item on its shelf (79.1) (not found); Pick a reason and add the right data, from the store side (79.2) (not found); Take the item off the shelf while VSS looks, back on if the store was wrong (79.3) (not found); Sending it to VSS review, Workflow ID 22 (79.4) (not found)

Boxes:
- 79.1 [start] Start: the store says we're wrong | Any item on its shelf
  Help: On its dashboard, every item on the store's shelf has a "This is wrong" button.

Example: the store sees our Buffalo Trace shows 1.75 L, but its bottle is 750 ml.
- 79.2 [owner] The store says what is wrong | Pick a reason, add the right data
  Help: The store picks a reason:
1. Wrong size
2. Wrong bottle (a different product)
3. Wrong picture
4. Wrong name or details
5. Something else

It can type the right data and add a photo of its bottle.

Example: wrong size; the right size is 750 ml; photo of the label.
- 79.3 [step] Off the shelf while we look | Back on if the store was wrong
  Help: The store said it is wrong, so we don't sell it until VSS has looked.

If VSS finds our record was right, it goes back on the shelf.

Example: Buffalo Trace 1.75 L is hidden from shoppers today.
- 79.4 [step] Goes to VSS for review | Next: Workflow ID 22
  Help: The complaint goes to VSS with everything the store sent: the reason, the right data and any photo.

VSS sorts it there (master or our search), so 79 doesn't.

Example: Buffalo Trace, wrong size, right size 750 ml, photo of the label.
- 79.99 [objective] Objective: VSS hears every time a store says we're wrong | Next: Workflow ID 22, VSS reviews it
  Help: Done when every complaint has reached VSS and the item is off the shelf until it is answered.

Example: 3 complaints this week, all with VSS, all 3 items off the shelf.

Arrows:
- 79.1 > 79.2
- 79.2 > 79.3
- 79.3 > 79.4
- 79.4 > 79.99

Comes from: 4, 22, 74, 88, 103. Leads to: 22.

## Workflow 84: Messages between the store and shoppers

Status: drawing approved, version 2

Scenario: Main Street Wines gets an order for 2 Buffalo Trace but has only 1. The store needs the shopper's OK before charging, and the shopper is on WhatsApp, not by the phone. The answer must be kept, so nobody can say later "it wasn't me".

Came from: An order that needs the shopper (Workflow ID 78, 85)

Done: the shopper answered, and the answer is kept on the order

Objective: Every message about an order is on the order

Note: Cheski, Dec 9: messages go back and forth by WhatsApp and text (SMS). The shopper agrees that an answer by text or WhatsApp binds them to the order, so "it wasn't me" doesn't work. At sign-up the store tells us how it likes to be reached (Workflow ID 23). A lawyer should check the agreement wording. Consent (Dec 18): the yes to order texts is separate from any yes to marketing, and never counts as one. STOP works per phone number, for texts and WhatsApp both; after a STOP we never fall back to the other one.

Later:
- The agreement wording: a lawyer should check it
- Messages not about an order (sales, news): not now

Built in the app: partly. Have: The shopper's own yes to texts or WhatsApp at checkout, kept with the time; Text, WhatsApp and email sending, from the store's own number; STOP and START replies; Order messages: placed, confirmed, ready, out for delivery, delivered; The "I'm here" curbside button. Missing: The phone code, once per number (84.3A); The store writing its own message from the order page, with ready-made messages; Shopper replies landing on the order; The binding wording in the checkbox; The reminder when there is no answer

Boxes:
- 84.1 [start] Start: the store needs the shopper | About an order
  Help: Something about an order needs the shopper: a missing item, a substitute, a time change, or a question.

Example: Main Street Wines has 1 Buffalo Trace, not 2.
- 84.2 [question] Did the shopper agree to texts? | A checkbox at checkout
  Help: Why we ask: texts and WhatsApp need the shopper's own yes, never a box ticked for them (the phone carriers' rules). The shopper also agrees that a yes or no by text or WhatsApp binds them to the order, so "it wasn't me" doesn't work (Cheski, Dec 9).

A STOP reply turns texts off; START turns them back on.

Example: the shopper ticked "Text me about my order".
- 84.2A [status] Email only | Same steps, by email
  Help: No agreement, or the shopper sent STOP: every message goes by email instead.

Example: "Main Street Wines has a question about your order Cohen-4821."
- 84.3 [question] Phone number confirmed before? | Yes for almost every order
  Help: Why we ask: an answer by text only counts if the number is the shopper's own.

The code is sent only once per phone number: the first time the shopper uses it. After that, every order skips this step. A new code is sent only if the shopper changes their number.

Example: Cohen's first order, a code. Every order after, nothing.
- 84.3A [act] Send a code, once | First time, or a new number
  Help: We text a code and the shopper types it in at checkout. Once done, it is never asked again for that number.

Example: "Your Main Street Wines code is 482190."
- 84.4 [step] Text or WhatsApp | The shopper's pick at checkout
  Help: The shopper picks how to be reached: text (SMS) or WhatsApp. Messages come from the store's own number, so the shopper sees the store's name.

Example: WhatsApp.
- 84.5 [act] The store writes | From the order page, or a ready-made message
  Help: Staff write from the order page. Ready-made messages save typing: item missing, item in tomorrow, substitute, ready for pickup.

Example: "We have 1 Buffalo Trace, not 2. The second can be in Friday at 12. OK?"
- 84.6 [question] Does the shopper answer? | Yes, no, or a question
  Help: The shopper answers in the same chat.

Example: "Yes, Friday is fine."
- 84.6A [status] Reminder | The store follows up; never cancelled
  Help: No answer: we send one reminder. The order stays open and the store follows up by phone. We never cancel an order for no answer (Cheski, Dec 9).

Example: a reminder the next morning at 10 AM, when the store is open (Workflow ID 83).
- 84.7 [step] The answer is kept on the order | The record: who, when, what
  Help: Every message, both ways, is kept on the order with the time. A yes is the shopper's OK to charge (Workflow ID 85).

The owner is told a reply came in, the way the store picked at sign-up (Workflow ID 23).

Example: "Yes, Friday is fine", Dec 15, 2:14 PM, from +1 718 555 0100.
- 84.8 [start] Start: the shopper writes first | Goes to the store, on the order
  Help: The shopper texts the store's number. The message lands on their open order.

Example: "Can I pick up at 5 instead of 4?"
- 84.99 [objective] Objective: every message about an order is on the order | A yes by text counts
  Help: The store and the shopper talk by text or WhatsApp, and every message is kept on the order as the record.

Example: the shopper says yes to the Friday Buffalo Trace, and the store charges for it when it comes in.

Arrows:
- 84.1 > 84.2
- 84.2 > 84.3 (Yes)
- 84.2 > 84.2A (No)
- 84.3 > 84.4 (Yes)
- 84.3 > 84.3A (No)
- 84.3A > 84.4
- 84.4 > 84.5
- 84.5 > 84.6
- 84.6 > 84.7 (Yes)
- 84.6 > 84.6A (No)
- 84.8 > 84.7
- 84.7 > 84.99

Comes from: 76, 78, 85, 99, 103. Leads to: 23, 83, 85.

## Workflow 85: An order with an item not in stock

Status: drawing approved, version 3

Scenario: A shopper ordered something the store turns out not to have, for example Tito's 1.75 L ran out after it went in the cart. The store says if and when it can get it, the shopper says yes or no, and the rest of the order still goes ahead.

Came from: Workflow ID 76: an item ran out at checkout (76.6A) or isn't there when the store packs (76.8A); or a store that sells by active items finds an item isn't there when it packs

Done: the shopper said yes to the wait, and the card was charged

Objective: The shopper gets what they ordered, and the store keeps the sale

Note: At checkout the card gets a hold for the total (Cheski, Dec 14, replaces Dec 9's no-hold rule). Nothing is charged at checkout: the final amount is charged after the order is packed, and here only after the shopper says yes. A back order is charged separately when it comes in. Every yes and no by text or WhatsApp is kept as the record (Workflow ID 84) (Cheski, Dec 9). We never cancel an order for no answer: following up is the store's job; we only remind. Canceled order (Cheski, Dec 16): if the order is canceled at any point before the charge, by the store or because nothing is left, the hold comes off the card right away, nothing is charged, and the shopper is told. A shopper canceling online is V2. More than one missing item (Cheski, Dec 16): they are handled together in one round, not one at a time. The owner answers for each on one screen, the shopper gets one message listing them all, and 85.6B and 85.6C are asked once at the end. Back order payment (D5, Dec 16): use the checkout hold while it is good; once it runs out (about 7 days), the shopper OKs the card again by a text link before any charge. One delivery fee per order; a second paid delivery only if the shopper agrees.

Later:
- Later, not now (Cheski, Dec 9): how the owner is told a question is waiting (dashboard on a computer, phone, or both).

Built in the app: not. Have: The store can mark a whole order 'Out of stock', which ends it (lib/orderLifecycle.ts); The store can edit an order's lines, for example take an item off (app/shop/[storeSlug]/admin/orders/[orderId]/edit/EditOrderClient.tsx); Ready for pickup message by email, text or WhatsApp, with consent kept (lib/notifications/templates.ts, lib/orderUpdateConsent.ts). Missing: Order on hold with the card held, not charged (85.2): there is no card hold or charge at all today; Asking the owner 'Can you get it? When?' and the shopper 'OK with the wait?' (85.3 to 85.6) (not found); Splitting into an in-stock order and a back order (85.7A) (not found); Charge only after the shopper's yes (85.8) (not found); Pickup reminders until picked up (85.9) (not found)

Boxes:
- 85.1 [start] Start: an item in the order isn't there | At checkout, or when the store packs
  Help: Since Dec 14, a sold-out item can't go in the cart (Workflow ID 76). An order still lands here when:

1. The item ran out between the cart and checkout (76.6A).
2. The store packs the order and the item isn't on the shelf (76.8A).
3. A store that sells by active items packs the order and marks an item "don't have it".

The card has a hold; nothing is charged yet.

Example: the cart had Tito's 1.75 L; at packing the shelf is empty.
- 85.2 [step] The order is on hold | Checkout hold kept; no second hold
  Help: The hold put on the card at checkout (76.7) stays. We never put a second hold on the card; it is the same hold the whole way. Nothing is charged yet. The final amount is charged after the order is packed (85.8).

A pay-at-pickup order has no card hold. It is paid at handover, for what is in the bag.

Example: a cart with 4 items in stock and Tito's 1.75 L not in stock. The $120 hold from checkout stays.
- 85.3 [step] The order goes to the owner | Every missing item, on one screen
  Help: We send the order to the owner and ask about every item not in stock at once, on one screen. For each one the owner answers: can get it and when, can't get it, or a swap (Cheski, Dec 16).

Example: "Order 1042 has Tito's 1.75 L, not in stock. Can you get it, and when?"

The owner sees it on the store's dashboard, on a computer or a phone.

If the owner doesn't answer:
1. We expect an answer within about 30 minutes while the store is open.
2. No answer in 1 hour: we email the owner, and send a text or WhatsApp to the owner's phone: "You have a question waiting on an order."
3. No answer in 2 hours while the store is open (Cheski, Dec 14): we text the shopper something like "Sorry, we're still waiting to hear about your order. Please call the store at (555) 123-4567." The number is the store's own.

We never cancel the order. Answering is the store's job; we do our best to remind.
- 85.4 [question] Can the owner get it?
  Help: Example: the owner says yes, his distributor delivers tomorrow.
- 85.4A [act] Item off, or a swap | Owner can offer a swap
  Help: The owner can't get it. A swap (Cheski, Dec 16): the owner can offer a similar item instead, on the order screen. The shopper says yes or no by text, WhatsApp or a phone call (Workflow ID 84).

1. Yes: the swap goes in the order at its own price.
2. No: the item comes off.

If the swap costs more than the hold on the card, the shopper OKs the new total first.

Then we check what is left (85.6B).

Example: "Sorry, no Tito's 1.75 L. We have Smirnoff 1.75 L for $24.99. Want it instead?"
- 85.5 [step] The owner says when | Tomorrow, in 10 days, and so on
  Help: The owner tells us when the item will be in.

Example: "It will be here tomorrow at 12."
- 85.6 [question] The shopper OK with the wait? | Text, WhatsApp or a phone call
  Help: We ask the shopper by text or WhatsApp (Workflow ID 84), or the store calls and marks the answer on the order. The answer is kept as the record.

More than one missing item: one message lists them all, and the shopper answers each one (wait, swap, or take it off). Never one message per item.

Example: "Tito's 1.75 L will be in tomorrow at 12. Is that OK?" The shopper answers: yes.

If the shopper doesn't answer: we send a reminder. The order stays open and the store follows up. We never cancel it.
- 85.6A [act] Item off, or a swap | Shopper said no to the wait
  Help: The shopper doesn't want to wait. A swap (Cheski, Dec 16): the owner can offer a similar item instead, on the order screen. The shopper says yes or no by text, WhatsApp or a phone call (Workflow ID 84).

1. Yes: the swap goes in the order at its own price.
2. No: the item comes off.

If the swap costs more than the hold on the card, the shopper OKs the new total first.

Then we check what is left (85.6B).

Example: the shopper says no to Tito's tomorrow, and yes to Smirnoff today.
- 85.7 [question] Pick up the rest now? | Only if other items are in stock
  Help: We ask the shopper: pick up the items in stock now, and the rest later? Or wait and pick up everything together?

Example: "4 of your 5 items are ready now. Pick them up now and Tito's tomorrow?"
- 85.7A [step] Two orders | Late back order: card OK'd again
  Help: The order is split in two, so the owner doesn't have to delete the item and put it on a new order:
1. The items in stock, ready now
2. A back order with the item not in stock, ready when it comes in

If the waiting items come in on different days, there is one back order per day.

Example: order 1042 with 4 items now, and back order 1042-B with Tito's for tomorrow.

Paying for the back order (D5, Dec 16):
1. If the back order is ready while the checkout hold is still good (about 7 days), we use that hold. Never a second hold.
2. If it comes later, the hold has run out. The shopper gets a text link to OK the card again. Nothing is charged until they do.
3. One delivery fee per order. The back order comes free with a second delivery, or is picked up. A second paid delivery only if the shopper agrees to it first.

Example: Tito's comes in 10 days later. The shopper gets a link, OKs the card, and Tito's is delivered at no extra fee.
- 85.6B [question] Anything left in the order? | Once every missing item is settled
  Help: Asked once, after every missing item is settled (taken off, swapped, or waiting): is anything still in the order? A swap counts.

Example: 5 items ordered, 3 missing: 1 swapped, 1 taken off, 1 waits for tomorrow. Yes, 4 are left.
- 85.6C [question] Shopper still wants the rest? | Text, WhatsApp or a phone call
  Help: An item came off, so we ask the shopper before charging anything (Cheski, Dec 16). The answer is kept as the record (Workflow ID 84). Or the store calls the shopper and marks the answer on the order, so it is still kept.

Example: "Sorry, Tito's 1.75 L can't be had. Do you still want the other 4 items?"

If the shopper doesn't answer: a reminder, the order stays open and the store follows up, as in 85.6. We never cancel for no answer.
- 85.6D [status] Order canceled | Hold off the card; nothing charged
  Help: The hold comes off the card right away, nothing is charged, and the shopper is told (Cheski, Dec 16).

Example: "Your order 1042 is canceled. Nothing was charged."
- 85.8 [step] Charge only what's ready | Back order: charged when it's ready
  Help: Now the final amount is charged from the checkout hold, and the rest of the hold drops off. A pay-at-pickup order is paid at handover instead. A back order is charged separately when it comes in, since a hold lasts only about 7 days.

Example: $96.50 for the 4 items now; Tito's is charged Friday when it comes in. If the charge fails (for example the card was closed), it goes the same way as 99.9A: the shopper gets a text and email with a link to pay with another card, and the order waits; it is not handed over until it is paid. When the charge goes through, the shopper gets a receipt by email and text with the final amount, and any item taken off.
- 85.9 [step] Ready for pickup | Reminders until picked up
  Help: The order is ready on the day the owner gave. We send the shopper reminders until it is picked up.

Example: "Your Tito's is in. Pick it up at Main Street Wines today."
- 85.10 [objective] Objective: the shopper gets the order, the store keeps the sale | Nothing charged without the shopper's yes
  Help: Example: the shopper picks up 4 items today and the Tito's tomorrow.

Arrows:
- 85.1 > 85.2
- 85.2 > 85.3
- 85.3 > 85.4
- 85.4 > 85.4A (No)
- 85.4 > 85.5 (Yes)
- 85.5 > 85.6
- 85.6 > 85.6A (No)
- 85.6 > 85.7 (Yes)
- 85.7 > 85.7A (Yes)
- 85.7 > 85.8 (No: all together)
- 85.7A > 85.8
- 85.8 > 85.9
- 85.9 > 85.10
- 85.4A > 85.6B
- 85.6A > 85.6B
- 85.6B > 85.6C (Yes)
- 85.6B > 85.6D (No)
- 85.6C > 85.8 (Yes)
- 85.6C > 85.6D (No)

Comes from: 23, 76, 78, 84, 97, 99, 104, 108. Leads to: 76, 84.

## Workflow 88: How a store's product is kept

Status: drawing approved, version 2

Scenario: A store's item has just been matched to master, for example Store A's item 4410 is Buffalo Trace 750 ml. This is the rule for whose detail is whose: the product details are master's, and the price, stock and aisle are the store's.

Came from: A store item matched to master (Workflow ID 4 or 6)

Done: every store item shows master's details and its own price, stock and aisle

Objective: Each detail has one owner: master for the product, the store for price, stock and aisle

Note: Decided (Cheski, Dec 14, 2026): a store's item is a link to master, not a copy. Store edits are off in V1 (Cheski, Dec 16): a store can't change master details; it tells VSS about a mistake and VSS decides. A store keeping its own version of a detail comes in V2; the store-changes table already built is kept for it. Built today: every store gets a full copy at once; Operations changes it to this. Price (Cheski, Dec 14, 2026): master keeps a guide price for VSS only. Stores never see it and it is never their price; VSS uses it to spot a store price that looks below cost or far off the market, and messages the store to check it.

Later:
- A price check workflow: VSS compares each store's price with master's guide price and messages the store when one looks wrong. To draw.

Built in the app: partly. Have: Every store item is its own full copy of the product, pointing to its master (sourceMasterId) (lib/masterCatalogB2.server.ts, lib/masterCatalogM4.server.ts); Price, sale price, stock, aisle and shelf live on the store's listing only (prisma/schema.prisma StoreProduct); The rules for store's value or master's value, detail by detail, are written (lib/masterCatalog.ts); Save and revert of one detail as the store's own is written (lib/masterCatalog.server.ts); kept for V2. Missing: The store item as a link to master; today it is still a full copy (88.2, 88.4). Operations is building step 1 (OPS-024, Dec 15); Store edits of master details turned off for V1; a store can only tell VSS about a mistake (Cheski, Dec 16); Shopper pages showing master's details and the store's price (88.6) (not found); Master guide price for VSS only (not found)

Boxes:
- 88.1 [start] Start: a store item is matched | From Workflow ID 4 or 6
  Help: The store's POS item is matched to a master product.

Example: Store A's item 4410, BUFF TRACE 750, is matched to VSS ID 51234, Buffalo Trace Bourbon 750 ml.
- 88.2 [step] The POS item points to master | Item 4410 to VSS ID 51234
  Help: We keep the store's POS copy as it is (Workflow ID 1) and note which master product it is.

Example: Store A, item 4410, VSS ID 51234.
- 88.4 [step] Every detail shows master | Name, size, picture, description
  Help: Every product detail is read straight from master. When master improves it, the store sees it at once: nothing is copied and nothing can be missed. In V1 the store can't change these details (Cheski, Dec 16). If it sees a mistake, it tells VSS (Workflow ID 79), and VSS decides.

Example: master fixes the picture; Store A and Store B both show the new picture right away.
- 88.5 [step] The listing: price, stock, aisle | Always the store's
  Help: The store's own selling details: price, sale, stock, aisle, on or off the shelf.

The price is always the store's. Master's guide price is for VSS only and is never shown to the store; VSS uses it to message a store whose price looks wrong.

Changing these never makes a product detail the store's own.

Example: Store A, $32.99, 12 in stock, aisle 5A.
- 88.6 [step] The shopper sees | Master's details, the store's price
  Help: Every detail comes from master; price and stock come from the store's listing.

Example: Store B's shopper sees master's name, size and picture, at $32.99.
- 88.99 [objective] Objective: every detail has one owner | Master: the product. The store: price, stock, aisle
  Help: Done when every store item reads its product details from master, and its price, stock and aisle from the store.

Example: Store B's name, size and picture are master's; its price is its own.

Arrows:
- 88.1 > 88.2
- 88.2 > 88.4
- 88.4 > 88.5
- 88.5 > 88.6
- 88.6 > 88.99

Comes from: 4, 71, 91. Leads to: 1, 4, 79.

## Workflow 91: Price check

Status: drawing approved, version 1

Scenario: Store A's Buffalo Trace 750 ml comes in from its POS at $4.99. Master's guide price is about $30, so it is probably a typo for $49.99 or a wrong item. VSS pauses it and asks the store.

Came from: A store price comes in or changes (POS read, Workflow ID 1, or the store's edit, Workflow ID 71)

Done: every store price is either checked, confirmed by the store, or fixed

Objective: No wrong price reaches a shopper by mistake; the store still decides every price

Note: Decided (Cheski, Dec 14, 2026, Workflow ID 88): master keeps a guide price for VSS only, never shown to stores or shoppers. VSS uses it to spot a store price that looks below cost or far off the market, and messages the store. The store's answer wins. T-40 Price check is in the Tool tester (Workflow ID 89) so its limits can be tested and adjusted. A blank, $0 or below-$0 price is never sold: held off the shelf until the store sets a real price (91.1.1, GPT review, Dec 16).

Later:
- Where the guide price comes from (manufacturer lists, the sites we read, or VSS by hand) is still to be decided.

Built in the app: not. Have: -. Missing: Guide price on the master product (VSS only); T-40 Price check on every new or changed store price; Pause for a price half the guide or less; Message with Yes / No buttons, sent to the category manager or store admin, one reminder after 2 days; Remember a confirmed price; ask again only if it changes; List of master products with no guide price

Boxes:
- 91.1 [start] Start: a store price comes in or changes | From the POS read or the store's own edit
  Help: Every new or changed store price is checked once. Example: Store A's Buffalo Trace 750 ml comes in at $4.99.
- 91.1.1 [question] Price blank, $0 or less? | Checked first, for every item
  Help: A blank price, $0, or a price below $0 is never sold (GPT review, Dec 16). This is checked before anything else, even when master has no guide price.

Example: Store A's Tito's 750 ml comes in with no price: yes.
- 91.1.1A [act] Held: no real price | Off the shelf; the store is told
  Help: The item stays off the shelf (shoppers see Currently unavailable) and the store is told on its dashboard and by email, as in 91.6: "Tito's 750 ml has no price." When the store sets a price, it comes in again at 91.1.

Example: the store types $24.99 in its POS; the next read brings it in and it is checked again.
- 91.2 [question] Does master have a guide price? | VSS only; stores never see it
  Help: The guide price is kept on the master product for VSS only (Workflow ID 88). It is never the store's price and never shown to the store or shoppers.
- 91.2A [act] No check; the price shows | Listed for VSS to add a guide price
  Help: Nothing to compare with, so the price goes on the shelf as the store set it. The item goes on a list so VSS can add a guide price.
- 91.3 [question] Does the price look wrong? | Below cost or far off the guide (T-40)
  Help: Two checks: below what the store likely pays, or far above or below the guide (starting at 30% either way). The limits are set and tested in the Tool tester (Workflow ID 89).
- 91.3A [status] Price is fine | Shows on the shelf
  Help: Nothing to do. Most prices end here.
- 91.4 [question] Did the store already say it's right? | Same item, same price
  Help: If the store already told us this exact price is right (91.7A), we don't ask again. We ask again only if the price changes.
- 91.4A [status] No message | We don't ask twice
  Help: The store already confirmed this price.
- 91.5 [question] Half the guide or less? | Looks like a typo, e.g. $4.99 for $49.99
  Help: A price this low is most likely a typo that would cost the store money on every sale, so the item is paused while we ask.
- 91.5A [act] Paused until the store answers | Like Workflow ID 73
  Help: Shoppers see it as Currently unavailable, same as a store pause (Workflow ID 73). It comes back on when the store answers (91.7).
- 91.6 [step] VSS messages the store | Email and dashboard: "Is $4.99 right?"
  Help: The message names the item and its price and says it looks low or high. It never shows the guide price. It goes to the user who manages that category (Workflow ID 93), or the store admin if no one does. No answer in 2 days: one reminder.
- 91.7 [question] Does the store say the price is right? | One click on the dashboard
  Help: Two buttons: "Yes, it's right" or "No, I'll fix it".
- 91.7A [status] Remembered; item back on | No more messages for this price
  Help: The store owns its price. We note its answer and don't ask again unless the price changes.
- 91.8 [step] The store fixes the price | In its POS or on the dashboard
  Help: The new price comes in and is checked again from 91.3. If the store fixes it in the POS, the next POS read brings it in.
- 91.9 [objective] Objective: no wrong price reaches a shopper by mistake | The store still decides every price

Arrows:
- 91.1 > 91.1.1
- 91.2 > 91.2A (No)
- 91.2 > 91.3 (Yes)
- 91.3 > 91.3A (No)
- 91.3 > 91.4 (Yes)
- 91.4 > 91.4A (Yes)
- 91.4 > 91.5 (No)
- 91.5 > 91.5A (Yes)
- 91.5 > 91.6 (No)
- 91.5A > 91.6
- 91.6 > 91.7
- 91.7 > 91.7A (Yes)
- 91.7 > 91.8 (No)
- 91.8 > 91.3
- 91.7A > 91.9
- 91.1.1 > 91.2 (No)
- 91.1.1 > 91.1.1A (Yes)

Comes from: 1, 71, 93, 108. Leads to: 73, 88, 89, 93.

## Workflow 92: Low-stock alerts

Status: drawing approved, version 1

Scenario: Store A sells about 3 bottles of Tito's 1.75 L a day and its POS shows 12 left, about 4 days. VSS puts it on the store's low-stock list and in the morning email. 2 shoppers also wanted Blanton's while it was at 0; that goes on the list too.

Came from: The store's stock is read (POS read, Workflow ID 1; selling by inventory, Workflow ID 76)

Done: the store knows each morning what is running low and what shoppers wanted

Objective: The store reorders before it runs out; VSS tells, the store decides what to buy

Note: Cheski, Dec 14, 2026: tell the store when an item is running low, by email and on its dashboard, based on its stock and how fast it sells online and in the store. Also items shoppers tried to buy while they were out. A way into the store's buying, beyond what its POS shows. T-41 Low-stock check is in the Tool tester (Workflow ID 89) so its limits can be tested and adjusted.

Later:
- Suggest how many to order, from sales and the store's delivery days.
- Send the list straight to the store's supplier.

Built in the app: partly. Have: A reorder number per item; the stock page flags Low stock at or below it; A Low stock count on the store dashboard (needs the POS stock feed). Missing: POS stock counts coming in (feed not connected); Sales a day from our orders plus the store's POS sales; T-41 Low-stock check: days left, 7 days by default, store setting; Tell once; again only at 0 or after a restock; Items shoppers wanted while at 0, with counts; One email a day, by category manager or store admin, with an off switch

Boxes:
- 92.1 [start] Start: the store's stock is read | After each POS read, at least once a day
  Help: Runs for every live store. Example: Store A's POS shows 12 bottles of Tito's 1.75 L.
- 92.2 [question] Do we get stock counts? | From the store's POS
  Help: Some POS systems don't send counts. Without counts we can't tell what is running low.
- 92.2A [status] No low-stock alerts | Shopper requests still listed (92.7)
  Help: The store still gets the list of items shoppers wanted while they were out (92.7), and one email a day with it (92.8).
- 92.3 [step] How fast does each item sell? | Online and in the store (T-41)
  Help: Sales from the last 4 weeks, our orders plus the store's own POS sales. Example: Tito's 1.75 L sells about 3 a day. T-41 Low-stock check is in the Tool tester (Workflow ID 89).
- 92.4 [question] Running low? | Less than 7 days left, or its reorder number
  Help: Days left = count divided by sales a day. 12 bottles at 3 a day is 4 days, so it is low. If the store set its own reorder number for an item, that number wins. The 7 days is the store's setting; it can change it.
- 92.4A [status] Fine | Checked again at the next read
  Help: Nothing to do.
- 92.5 [question] Already told the store? | Same item, still low
  Help: We tell the store once. We tell it again only if the item drops to 0 or the count went up and then came down low again.
- 92.5A [status] No new alert | Stays on the list until it's restocked
- 92.6 [step] On the store's low-stock list | Dashboard, by category / DEPT
  Help: Each item shows its count, sales a day and days left. It comes off the list when the count goes up.
- 92.7 [step] Add what shoppers wanted while out | Items they tried to get at 0
  Help: Items shoppers opened or tried to buy while they were Currently unavailable (Workflow ID 76 and 85), with how many shoppers. Example: 2 shoppers wanted Blanton's this week. Its POS can't show this.
- 92.8 [step] One email a day | To the category manager (WF 93) or store admin
  Help: One morning summary, not one email per item. Each category goes to the user who manages it (Workflow ID 93), else the store admin. The store can turn the email off; the dashboard list stays.
- 92.9 [objective] Objective: the store reorders before it runs out | VSS tells; the store decides what to buy

Arrows:
- 92.1 > 92.2
- 92.2 > 92.2A (No)
- 92.2 > 92.3 (Yes)
- 92.3 > 92.4
- 92.4 > 92.4A (No)
- 92.4 > 92.5 (Yes)
- 92.5 > 92.5A (Yes)
- 92.5 > 92.6 (No)
- 92.6 > 92.7
- 92.7 > 92.8
- 92.8 > 92.9
- 92.2A > 92.7
- 92.4A > 92.7
- 92.5A > 92.7

Comes from: 1, 76, 93. Leads to: 76, 89, 93.

## Workflow 94: Alcohol pickup: age check

Status: drawing approved, version 1

Scenario: A shopper's order with a bottle of Tito's is ready for pickup. Whoever comes to collect it must be 21 or older with a valid ID. If the store already knows the shopper (Known customer, Workflow ID 96), staff just hand it over.

Came from: The order is ready for pickup (shopper buys, Workflow ID 78)

Done: the order is picked up, or the alcohol is refused and goes back to stock

Objective: Alcohol is handed only to someone 21 or older with a valid ID

Note: New York: alcohol never goes to anyone under 21, and the store is responsible. No liquor-store sales midnight to 8 AM, or Sunday 10 PM to 10 AM: the handoff buttons lock in those hours, and pickup and delivery times never fall in them. Only orders with alcohol get the label; other orders hand over as today. At checkout, every alcohol order asks for the date of birth (once per account, every guest order) and "I'm 21 or older"; the confirmation text and email say "Someone 21 or older with a valid ID must be there to receive this order." (VC Funding decisions VCF-CL-2026-12-16-06, via Operations OPS-026 to OPS-029, Dec 16, 2026.) Replaces today's tick box "Buyer is 21+, ID checked, name matches". Refused alcohol (Cheski, Dec 16): refunded in full, automatically; other items still go to the shopper; if the order was only alcohol, it is canceled with a full refund.

Boxes:
- 94.1 [start] Start: an alcohol order is ready | For pickup at the store
  Help: Only orders with alcohol in them. The order screen shows one label: Known customer or Verify age.
- 94.2 [question] Known customer in front of staff? | If not sure: No
  Help: The label is about the person at the counter. If the Known customer (Workflow ID 96) came, hand it over. If anyone else came, or staff aren't sure, check the ID.
- 94.2A [act] Hand it over | Tap "Handed to known customer"
  Help: No scan. Saved: who handed it over and when.
- 94.3 [act] Check the ID | Scan it, or type the birth date
  Help: Staff tap "Scan ID": the phone camera reads the barcode on the back of the license. Or "Type birth date" and check the photo by eye. The screen shows the age, the expiry date, and the name on the ID next to the name on the order. A different name is shown for information only: anyone 21 or older with a valid ID can receive the order.

IDs staff can accept (Cheski, Dec 18): only these, and only if not expired:
1. Driver's license
2. State ID (non-driver)
3. Passport
4. US military ID
Any other card is a No.
- 94.4 [question] 21 or older, with a valid ID? | Not expired
  Help: Hard stop: never hand alcohol to anyone under 21 or without a valid ID. Not sure counts as No.

On a No, the screen tells staff what to do and say (Dec 18): "Do not hand over the alcohol. Say: Sorry, I can't hand over alcohol without a valid ID showing you are 21 or older." It shows the reason: expired ID, under 21, or no valid ID.

Visibly drunk counts as No too (New York law): alcohol is never handed to someone who is visibly intoxicated, even with a valid ID.
- 94.4A [act] Refused: alcohol refunded | In full; back to stock
  Help: The alcohol can't be handed over, so the shopper gets all their money back for it, automatically. If the card was only on hold, that part of the hold comes off. The failed check is saved too.

Example: the person at pickup is 19. Tito's ($30) is refunded; the chips and soda are still handed over. The shopper gets a text and email right away: "The alcohol in your order couldn't be handed over: no valid ID showing 21 or older. It has been refunded." VSS can see every failed check on the order.
- 94.4B [question] Anything else in the order? | Items without alcohol
  Help: Items without alcohol can still be handed over.

1. Yes: the rest is handed over, and the order goes on.
2. No: only alcohol was in the order, so the order is canceled.
- 94.4C [status] Order canceled | Full refund; shopper told
  Help: Only alcohol was in the order, and it can't be handed over. The order is canceled, the shopper gets a full refund (or the hold comes off the card), and gets a text and email saying why.
- 94.5 [act] Tick the box | "Person receiving is 21+ with a valid ID"
  Help: The tick unlocks "Mark picked up".
- 94.6 [step] The check is saved | Who, when, scanned or typed
  Help: Saved: who checked, when, scanned or typed, passed or failed. Never the license number, the address, a selfie or a picture of the license.
- 94.7 [status] Picked up | Order done
- 94.8 [objective] Objective: alcohol only to someone 21 or older | With a valid ID, checked and saved

Arrows:
- 94.1 > 94.2
- 94.2 > 94.2A (Yes)
- 94.2 > 94.3 (No)
- 94.3 > 94.4
- 94.4 > 94.4A (No)
- 94.4 > 94.5 (Yes)
- 94.5 > 94.6
- 94.6 > 94.7
- 94.7 > 94.8
- 94.2A > 94.6
- 94.4A > 94.4B
- 94.4B > 94.6 (Yes)
- 94.4B > 94.4C (No)

Comes from: 78. Leads to: 96.

## Workflow 95: Alcohol delivery: age check

Status: drawing approved, version 1

Scenario: The store's driver brings an order with a bottle of wine to the shopper's door. Whoever answers must be 21 or older with a valid ID. If nobody 21 or older is there, the alcohol goes back to the store.

Came from: The driver marks the order "Out for delivery" (store's own or leased vehicle, or an SLA-permitted delivery company; Workflow ID 97)

Done: the order is delivered, or the alcohol goes back to the store

Objective: Alcohol is handed only to someone 21 or older with a valid ID, at the door

Note: New York: alcohol never goes to anyone under 21, and the store is responsible. No liquor-store sales midnight to 8 AM, or Sunday 10 PM to 10 AM: the handoff buttons lock in those hours, and pickup and delivery times never fall in them. Only orders with alcohol get the label; other orders hand over as today. At checkout, every alcohol order asks for the date of birth (once per account, every guest order) and "I'm 21 or older"; the confirmation text and email say "Someone 21 or older with a valid ID must be there to receive this order." (VC Funding decisions VCF-CL-2026-12-16-06, via Operations OPS-026 to OPS-029, Dec 16, 2026.) Drivers don't need to know the customers: when not sure, they check the ID. Refused alcohol (Cheski, Dec 16): refunded in full, automatically; other items still go to the shopper; if the order was only alcohol, it is canceled with a full refund.

Boxes:
- 95.1 [start] Start: out for delivery | An order with alcohol
  Help: The driver's phone shows the same label as pickup: Known customer or Verify age.
- 95.2 [question] Known customer at the door? | Driver sure it's them; if not, No
  Help: The label is about the person at the door. A driver who doesn't know the customer answers No and checks the ID.
- 95.2A [act] Hand it over | Tap "Handed to known customer"
  Help: No scan. Saved: who handed it over and when.
- 95.3 [act] Check the ID | Scan it, or type the birth date
  Help: Staff tap "Scan ID": the phone camera reads the barcode on the back of the license. Or "Type birth date" and check the photo by eye. The screen shows the age, the expiry date, and the name on the ID next to the name on the order. A different name is shown for information only: anyone 21 or older with a valid ID can receive the order.

IDs staff can accept (Cheski, Dec 18): only these, and only if not expired:
1. Driver's license
2. State ID (non-driver)
3. Passport
4. US military ID
Any other card is a No.
- 95.4 [question] 21 or older, with a valid ID? | Not expired
  Help: Hard stop: never hand alcohol to anyone under 21 or without a valid ID. Nobody 21 or older there counts as No.

On a No, the screen tells staff what to do and say (Dec 18): "Do not hand over the alcohol. Say: Sorry, I can't hand over alcohol without a valid ID showing you are 21 or older." It shows the reason: expired ID, under 21, or no valid ID.

Visibly drunk counts as No too (New York law): alcohol is never handed to someone who is visibly intoxicated, even with a valid ID.
- 95.4A [act] Refused: alcohol refunded | In full; goes back to the store
  Help: The alcohol can't be handed over, so the shopper gets all their money back for it, automatically. If the card was only on hold, that part of the hold comes off. The failed check is saved too.

Example: the person at the door is 19. Tito's ($30) is refunded; the chips and soda are still handed over. The shopper gets a text and email right away: "The alcohol in your order couldn't be handed over: no valid ID showing 21 or older. It has been refunded." VSS can see every failed check on the order.
- 95.4B [question] Anything else in the order? | Items without alcohol
  Help: Items without alcohol can still be handed over.

1. Yes: the rest is left at the door, and the order goes on.
2. No: only alcohol was in the order, so the order is canceled.
- 95.4C [status] Order canceled | Full refund; shopper told
  Help: Only alcohol was in the order, and it can't be handed over. The order is canceled, the shopper gets a full refund (or the hold comes off the card), and gets a text and email saying why.
- 95.5 [act] Tick the box | "Person receiving is 21+ with a valid ID"
  Help: The tick unlocks "Mark delivered".
- 95.6 [step] The check is saved | Who, when, scanned or typed
  Help: Saved: who checked, when, scanned or typed, passed or failed. Never the license number, the address, a selfie or a picture of the license.
- 95.7 [status] Delivered | Order done
- 95.8 [objective] Objective: alcohol only to someone 21 or older | At the door, checked and saved

Arrows:
- 95.1 > 95.2
- 95.2 > 95.2A (Yes)
- 95.2 > 95.3 (No)
- 95.3 > 95.4
- 95.4 > 95.4A (No)
- 95.4 > 95.5 (Yes)
- 95.5 > 95.6
- 95.6 > 95.7
- 95.7 > 95.8
- 95.2A > 95.6
- 95.4A > 95.4B
- 95.4B > 95.6 (Yes)
- 95.4B > 95.4C (No)

Comes from: 97. Leads to: 96.

## Workflow 96: Known customer

Status: drawing approved, version 1

Scenario: Mary picks up her order every Friday. Staff checked her ID once, so the store marks her as a Known customer. From then on, when Mary herself collects or receives an order, nobody scans her ID.

Came from: The store checked a customer's ID once: at pickup (Workflow ID 94), at delivery (Workflow ID 95), or in the store

Done: the customer is marked, or the mark is removed

Objective: Regular customers aren't scanned every time, and every mark is on record

Note: The mark is about that person only. Anyone else who comes for the order is checked (Workflow ID 94 and 95). (VC Funding decisions, via Operations OPS-026 and OPS-027, Dec 16, 2026.) A mark is allowed only after a passed ID check is saved in the app, from 94, 95 or a check done in the store; staff can't mark someone from the customer list without one (Cheski, Dec 16). How long a mark lasts (Cheski, Dec 18): it is for this store only, and it ends by itself when the ID it was checked with expires. Only the ID's expiry date is kept, never the license number. After that the order shows "Verify age" again, and a new passed check can renew the mark. Every time the mark is used, who handed the order over and when is saved (94.2A, 95.2A).

Boxes:
- 96.1 [start] Start: the ID was checked once | Pickup, delivery or in the store
  Help: Example: staff scanned Mary's license at her first pickup and she is 21 or older.
- 96.2 [act] Store marks a Known customer | Only after a passed check is saved
  Help: Staff can mark a customer only if a passed ID check for that person is saved in the app: from pickup (94), delivery (95), or a check done in the store and entered in the app.

No saved check, no mark. Staff can't mark someone from the customer list just because they know them.

The mark shows as "Known customer (21+ verified)".
- 96.3 [step] The mark is saved | Who, when, how the ID was checked
  Help: Never the license number, the address or a picture. The ID's expiry date is kept, so the mark ends by itself on that date.
- 96.4 [status] Orders show "Known customer" | At pickup and delivery (94, 95)
  Help: Her alcohol orders show the Known customer label instead of Verify age.
- 96.5 [question] Store removes the mark? | Any time
  Help: For example, staff are no longer sure, or the customer asks.
- 96.5A [act] Mark removed | Orders show "Verify age" again
  Help: Saved: who removed it and when.
- 96.6 [objective] Objective: regulars aren't scanned every time | Every mark and removal on record

Arrows:
- 96.1 > 96.2
- 96.2 > 96.3
- 96.3 > 96.4
- 96.4 > 96.5
- 96.5 > 96.5A (Yes)
- 96.5 > 96.6 (No)

Comes from: 94, 95. Leads to: -.

## Workflow 97: Turning on delivery

Status: drawing approved, version 1

Scenario: Store A wants to deliver. Delivery is off until the store says how it delivers, as New York allows, and accepts that the alcohol laws and ID checks are its own responsibility.

Came from: The store's settings: the store turns on Local delivery

Done: delivery is on, or it stays off

Objective: A store delivers only the way the law allows, and knows the ID check is its job

Note: Delivery is optional for each store and off by default. New York allows delivery only in the store's own or leased vehicle with a copy of its license inside, or through a delivery company with an SLA permit. (VC Funding VCF-CL-2026-12-16-02 and -06, via Operations OPS-026 and OPS-027, Dec 16, 2026.) Zip codes and the delivery fee are set when delivery is turned on (Cheski, Dec 17).

Boxes:
- 97.1 [start] Start: store turns on delivery | Off by default
  Help: From the store's settings.
- 97.2 [act] Store says how it delivers | Own vehicle, or SLA-permitted company
  Help: Tick one: "We deliver only in a vehicle owned or leased and run by our licensed business, with a copy of our license in it", or "We use a delivery company with an SLA trucking permit" and name it.
- 97.3 [act] Store accepts the responsibility | Alcohol laws and ID checks are the store's (waiting on information)
  Help: "We alone are responsible for following alcohol laws and checking ID. VSS provides the tools only." Lawyer wording to come.
- 97.3.1 [act] Store sets zip codes and the fee | Where it delivers, and what it costs
  Help: 1. The zip codes the store delivers to.
Why: shoppers outside those zip codes don't see delivery as an option.

2. The delivery fee.
Why: shoppers see it before they check out, so nothing is a surprise.

One delivery fee per order (Workflow ID 85).

Example: zip codes 11230, 11210 and 11229; $5 delivery.
- 97.4 [question] All done? | 97.2, 97.3 and 97.3.1
  Help: Delivery can't be turned on until all three are done.
- 97.4A [status] Delivery stays off | Until all three are done
- 97.5 [step] Saved | Who, when, which option
- 97.6 [status] Delivery is on | Never in the no-sale hours
  Help: Delivery times never fall midnight to 8 AM, or Sunday 10 PM to 10 AM.
- 97.7 [objective] Objective: delivery only the way the law allows | The store knows the ID check is its job

Arrows:
- 97.1 > 97.2
- 97.2 > 97.3
- 97.3 > 97.3.1
- 97.4 > 97.4A (No)
- 97.4 > 97.5 (Yes)
- 97.5 > 97.6
- 97.6 > 97.7
- 97.3.1 > 97.4

Comes from: -. Leads to: 85, 95.

## Workflow 98: Store insights: weekly report

Status: drawing approved, version 1

Scenario: This week 14 shoppers searched Store A for "Casamigos" and found nothing, and Tito's 1.75 L was its top seller. Every Monday morning a notice on the dashboard says the week's report is ready: visitors, new sign-ups, what shoppers looked for and the top sellers.

Came from: Shoppers search, view and buy on the store's site (shopper buys, Workflow ID 78)

Done: the week's report is on the store's dashboard

Objective: Each store owner learns, every week, how to sell more

Note: Cheski approved Store insights V1 (VC Funding VCF-CL-2026-12-16-08, via Operations OPS-030, Dec 16, 2026). Recording starts on day one for every store; nothing is shown to shoppers. Counts only: the report never shows who searched or viewed. Cheski, Dec 17: the report also shows total visitors and new sign-ups; the admin lists each new sign-up's name and how much they bought. Where visitors went on the site is for later. No email (Cheski, Dec 17): the report lives on the store's dashboard; on Monday a notice there says "Your weekly report is ready".

Later:
- V2: price comparison with nearby stores.
- V2: items viewed a lot but rarely bought.
- V2: stock-up tips before holidays.

Boxes:
- 98.1 [start] Start: shoppers search, view and buy | Recorded for each store from day one
  Help: Every search and what it found, every product view, every search with no match in that store, and every order. Never shown to shoppers.
- 98.2 [step] The week is added up | Monday 8 AM, store's time
  Help: Monday morning, so the owner can order that week. Covers Monday to Sunday.
- 98.3 [question] Any visitors or orders this week?
  Help: A brand-new or quiet store may have none.
- 98.3A [status] No report this week | Nothing to show yet
  Help: A brand-new or quiet store may have no visitors or orders. No notice is shown that week.
- 98.3.1 [step] "This week at a glance" | Visitors and new sign-ups
  Help: Part 1, at the top of the report:
1. Visitors: how many people came to the store's site this week.
2. New sign-ups: how many shoppers made an account.

In the store's admin, the owner can open the list of new sign-ups: each one's name and how much they bought.

We don't show where on the site visitors went. That can come later.

Example: 212 visitors, 9 new sign-ups.
- 98.4 [step] "Shoppers looked for these" | Top 10 searches with no match, and counts
  Help: Part 2: "Shoppers looked for these, you don't carry them." Example: Casamigos, 14 times. The same words count together, whatever the capitals.
- 98.5 [step] Matched to VSS master | Product and picture, else the words typed
  Help: If our master list has the product, the report shows it with its picture, so the owner sees exactly what was wanted. If not, it shows the words the shopper typed.
- 98.6 [step] "Your top sellers this week" | Top 10 by units sold
  Help: Part 3. Example: Tito's 1.75 L, 21 sold.
- 98.7 [step] Notice on the dashboard | "Your weekly report is ready"
  Help: No email. On Monday morning the store's dashboard shows a notice: "Your weekly report is ready." Clicking it opens the report.

Old reports stay on the dashboard, one per week.
- 98.8 [objective] Objective: the owner learns how to sell more | Never who searched or what they viewed

Arrows:
- 98.1 > 98.2
- 98.2 > 98.3
- 98.3 > 98.3A (No)
- 98.3 > 98.3.1 (Yes)
- 98.4 > 98.5
- 98.5 > 98.6
- 98.6 > 98.7
- 98.7 > 98.8
- 98.3.1 > 98.4

Comes from: 78. Leads to: -.

## Workflow 99: Scheduled orders

Status: drawing approved, version 1

Scenario: On Monday a shopper orders wine for Saturday's party, for delivery between 2 and 4 PM. The store's limit is 14 days ahead. The card is saved, the shopper gets a reminder on Friday, and on Saturday the store packs it, charges the card and delivers.

Came from: Checkout: the shopper picks a later pickup or delivery date (shopper buys, Workflow ID 78)

Done: the order is handed over on the chosen day, or changed, cancelled or refused

Objective: Shoppers can order ahead, and the store is paid on the day

Note: Cheski approved Scheduled orders V1 (VC Funding VCF-CL-2026-12-16-10, via Operations OPS-031, Dec 16, 2026). Store setting: how far ahead (7, 14 or 30 days, 30 at most). Price at order only (Cheski, Dec 17): the shopper pays the price they saw at checkout; no "price at delivery" setting. The card is charged on the day, after packing: a card hold lasts only about 7 days, and charging after packing means a missing item never needs a refund. Today: checkout has a pickup date and time (Order.pickupAt); delivery has only a free-text "when" box (Order.deliveryWindow); no store limit on how far ahead; card charging isn't live yet. Day-before notice (Cheski, Dec 17): says the order is ready tomorrow and includes the invoice (items, prices, total to be charged), with change, cancel and reply-to-the-store.

Later:
- V2: repeat orders.
- V2: suggestions from past orders.

Boxes:
- 99.1 [start] Start: shopper picks a later day | Pickup or delivery, within the store's limit
  Help: The store sets how far ahead: 7, 14 or 30 days.
- 99.2 [step] Date and time window | Only the store's open days
  Help: Store hours and holidays come from Workflow ID 83. Never in the hours alcohol can't be sold. Example: Saturday, 2 to 4 PM.
- 99.3 [step] Price locked at order | The shopper pays the price they saw
  Help: The price at checkout is the price the shopper pays on the day, even if the store's price changes before then (Cheski, Dec 17).

The longest wait is 30 days, so the store's risk is small.

Example: Tito's is $29.99 on Monday; the price goes to $32.99 on Thursday; the Saturday order is charged $29.99.
- 99.4 [step] Card saved, not charged | Charged on the day, after packing
  Help: A card hold lasts only about 7 days, so a later order saves the card and charges it on the day. At checkout the shopper ticks: "Charge this card on the day for the invoice total." The day-before notice shows that total (99.5). If the total goes up, for example a swap that costs more, the shopper OKs it first (Workflow ID 85). A saved card is never used for anything else.
- 99.5 [step] Notice the day before, with the invoice | Items, prices, total; change or reply
  Help: The day before, the shopper gets a text and email:
1. "Your order from Store A will be ready tomorrow, Saturday 2 to 4 PM."
2. The invoice: every item, its price, the delivery fee if any, and the total that will be charged.
3. Buttons to change or cancel the order, or to reply to the store (Workflow ID 84).

Changes and cancels online are open until 6 PM that day (99.6).

Example: "3 items, $74.97, delivery $5, total $79.97. Change, cancel or message the store by 6 PM today."
- 99.6 [question] Shopper changes or cancels? | Until 6 PM the day before
  Help: After that the store may already be packing, so it can't be changed online; the shopper calls the store.
- 99.6A [status] Changed: checked again | Then back to 99.2
  Help: A change goes back through the same checks: the day and time window, what is in stock, the price, and the invoice total. Nothing was charged yet. Example: the shopper adds a bottle of wine; the new total is shown and the order goes on.
- 99.6B [status] Cancelled: order ends | Nothing charged; store told
  Help: The order ends. Nothing was charged and no hold was on the card, so there is nothing to give back. The store sees it as cancelled. Example: the shopper cancels Friday night; nothing is charged.
- 99.7 [question] Everything in stock on the day? | The store packs it
- 99.7A [act] Swap or take it off | Shopper says yes (Workflow 85)
  Help: The store offers a swap; if the shopper says no, the item comes off. Nothing to refund: the card isn't charged yet.
- 99.8 [step] Charge the card | At the price locked at order
- 99.9 [question] Did the charge go through? | Expired card, not enough money
- 99.9A [act] Payment failed | Shopper gets a pay link; order waits
  Help: The shopper gets a text and email with a link to pay with another card. The store sees "Payment failed" on the order and doesn't hand it over until it is paid. Once paid, it goes on to the handoff.
- 99.10 [step] Handoff on the day | Alcohol: age check (94, 95)
  Help: Pickup or delivery as usual. Orders with alcohol always get the age check.
- 99.11 [objective] Objective: order ahead, store paid on the day | Nothing charged until it is packed

Arrows:
- 99.1 > 99.2
- 99.2 > 99.3
- 99.3 > 99.4
- 99.4 > 99.5
- 99.5 > 99.6
- 99.6 > 99.6A (Change)
- 99.6 > 99.7 (No)
- 99.7 > 99.7A (No)
- 99.7 > 99.8 (Yes)
- 99.7A > 99.8
- 99.8 > 99.9
- 99.9 > 99.9A (No)
- 99.9 > 99.10 (Yes)
- 99.9A > 99.10 (Once paid)
- 99.10 > 99.11
- 99.6A > 99.2
- 99.6 > 99.6B (Cancel)

Comes from: 78, 104. Leads to: 83, 84, 85.

## Workflow 100: Store downloads its customers

Status: drawing approved, version 1

Scenario: Store A wants to send its own holiday flyer. Its owner presses "Download my customers" and gets a spreadsheet of everyone who ordered from or signed up with Store A, how much each one bought, and whether each one said yes to emails or texts.

Came from: The store's admin: the owner presses "Download my customers"

Done: the owner has the spreadsheet, and the download is on record

Objective: The store has its own customer list any time it wants it

Note: Cheski: shopper data is shared, and the store may use its own customers' data however it wants (VC Funding, via Operations OPS-032, Dec 16, 2026). Only this store's shoppers are in it: everyone who ordered from it or signed up on its site, never another store's shoppers. One row per customer (Cheski, Dec 17). Shopper accounts (Cheski, Dec 18): in V1 each store has its own shopper accounts; one login for every store is for V2. A shopper can delete their own account: the login and personal details go, but the store's order records and age checks are kept, for the store's books and as proof of the age check. The full rules for deleting are for V2.

Boxes:
- 100.1 [start] Start: "Download my customers" | In the store's admin
  Help: Any time, as often as the store wants.
- 100.2 [question] Is it the store admin? | Owner or store admin login
  Help: Why: the list has names, phones and emails. Category managers and staff don't see the button. The server checks it too, not just the button: anyone else who tries to download gets nothing.
- 100.2A [status] Button not shown | Only the store admin can download
- 100.3 [step] The spreadsheet is made | One row per customer, sign-ups too
  Help: One row per customer: name, email, phone, the date they signed up, how many orders, total spent, last order date, and whether they said yes to emails and texts.

Shoppers who signed up on this store's site but haven't ordered yet are included too, with 0 orders.

Only this store's shoppers, never another store's.
- 100.4 [step] The download is recorded | Who, when, how many rows
  Help: So the store can see who took its customer list and when.
- 100.5 [status] The file downloads | Opens in Excel or Google Sheets
  Help: The file name has the date and time it was made, so the store knows it is a snapshot from that moment, not a live list. Example: "Main Street Liquors customers 2026-12-18 14-05.xlsx".
- 100.6 [objective] Objective: the store has its own customer list | Any time, on record

Arrows:
- 100.1 > 100.2
- 100.2 > 100.2A (No)
- 100.2 > 100.3 (Yes)
- 100.3 > 100.4
- 100.4 > 100.5
- 100.5 > 100.6

Comes from: -. Leads to: -.

## Workflow 101: Powered by VSS

Status: drawing approved, version 1

Scenario: A shopper orders from Store A's online shelf, gets an order email, a pickup text and a receipt. Each one ends with "Powered by VSS" and a link to VSS, so every shopper and store owner who sees it learns who built it.

Came from: Anything a shopper sees from a store's VSS service

Done: it carries "Powered by VSS"

Objective: Every shopper who sees a store's VSS service sees "Powered by VSS"

Note: Cheski approved (VC Funding VCF-CL-2026-12-16-11, via Operations OPS-033, Dec 16, 2026). Where: every page of every store's online shelf, emails, texts, receipts, pickup and delivery messages; flyers when they exist (V2). Today the footer (components/PoweredByVSS.tsx) shows only on shopper account pages, the Orlanders shop and the sample store, not on real stores' shelves, and not in emails, texts or receipts.

Later:
- Flyers (V2 marketing).

Boxes:
- 101.1 [start] Start: a shopper sees the store | Shelf, email, text, receipt, pickup or delivery
  Help: Every page of the store's online shelf, every email, text and receipt, and every pickup and delivery message.
- 101.2 [question] Is it a text message? | Every letter counts
  Help: A text over 160 characters costs twice, so texts get the short form.
- 101.2A [step] Short form | "Powered by VSS vsstechnology.com"
  Help: At the end of the text, after the order details and any "Reply STOP" line. If it would push the text over 160 characters, that text goes without it (Cheski, Dec 18): the order details and "Reply STOP" are never cut to fit it.
- 101.3 [step] "Powered by VSS" | Linked to vsstechnology.com
  Help: At the bottom of the page, email or receipt, small and plain. The link opens https://vsstechnology.com.
- 101.4 [step] The store can't hide it | Part of the store terms
  Help: Why: it's part of what the store agrees to when it signs up.
- 101.5 [objective] Objective: every shopper sees "Powered by VSS" | On everything the store sends through VSS

Arrows:
- 101.1 > 101.2
- 101.2 > 101.2A (Yes)
- 101.2 > 101.3 (No)
- 101.3 > 101.4
- 101.2A > 101.4
- 101.4 > 101.5

Comes from: -. Leads to: -.

## Workflow 103: Every message to VSS lands in super admin Messages

Status: drawing approved, version 1

Scenario: A shopper reports a wrong picture, a store sends an application, and someone fills in the contact form, all on the same night. In the morning VSS sees "Messages: 3 new" on the super admin dashboard, opens each one, and handles it.

Came from: Anyone: the contact form, a store application, a shopper message, or a report

Done: A message came in to VSS

Objective: Nothing sent to VSS is lost: every message is saved, seen and handled

Note: Cheski, Dec 16, 2026: "everything should go to VSS. It should go onto the dashboard. You can just categorize them individually." (OPS-037; mock-up approved, OPS-038). Nothing here is ever deleted. The emails to VSS still go out as today. In V1, VSS answers by email or phone, not from inside Messages.

Built in the app: partly. Have: Shopper messages, product mistake reports and picture reports are saved and emailed; The contact form is emailed only. Missing: Saving the contact form; The Messages page with tabs, the new count, opened and done

Boxes:
- 103.1 [start] Start: a message comes in to VSS | Any of 5 kinds
  Help: Everything sent to VSS lands in one place. The 5 kinds:
1. Contact form
2. Store applications (Workflow ID 102)
3. Shopper messages to a store, copied to VSS (Workflow ID 84)
4. Product mistake reports
5. Picture reports

Store mistake reports (Workflow ID 79) land here too, once built. Example: a shopper reports a wrong picture of Tito's Vodka.
- 103.2 [step] Saved, never deleted | The contact form too, from now on
  Help: Every message is saved. Today the contact form is only emailed and not saved; from now on it is saved like the rest. Nothing here is ever deleted. Example: a contact form question about prices is saved.
- 103.3 [step] Sorted by kind | Super admin, Messages: a tab for each
  Help: Tabs: All, Contact form, Store applications, Shopper messages, Product mistake reports, Picture reports. Newest first. Example: the picture report shows under Picture reports and under All.
- 103.4 [step] VSS is told | A count of new ones on the dashboard
  Help: The super admin dashboard shows how many messages are not opened yet. The email to VSS still goes out, as it does today. Example: "Messages: 3 new".
- 103.5 [act] VSS opens it | Marked opened
  Help: Opening a message marks it opened, with who opened it and when. The new count goes down. Example: VSS opens the picture report; the count goes from 3 to 2.
- 103.6 [question] Does VSS need to act?
  Help: Some messages only need reading. A shopper's message to a store is for the store to answer; VSS just gets a copy. Example: a picture report: yes. A shopper asking a store about pickup: no.
- 103.6A [status] Nothing to do | Stays in Messages, opened
  Help: The message stays, opened, so VSS can find it later. Example: the pickup question stays under Shopper messages.
- 103.7 [act] VSS handles it | In its own workflow
  Help: Each kind goes to the workflow that handles it:
1. Store application: VSS calls (Workflow ID 102)
2. Product mistake: VSS checks master (Workflow ID 79)
3. Picture report: VSS fixes or replaces the picture (Workflow ID 90)
4. Contact form: VSS answers by email or phone

Example: VSS replaces the Tito's picture.
- 103.8 [step] Marked done | Who and when
  Help: VSS marks the message done, so the team knows it was handled. Example: "Done: picture replaced, Dec 18."
- 103.9 [objective] Objective: nothing sent to VSS is lost | Every message saved, seen and handled
  Help: Done. Every message to VSS is saved in one place, counted until it is opened, and marked done when it is handled. Example: Messages shows 0 new.

Arrows:
- 103.1 > 103.2
- 103.2 > 103.3
- 103.3 > 103.4
- 103.4 > 103.5
- 103.5 > 103.6
- 103.6 > 103.7 (Yes)
- 103.6 > 103.6A (No)
- 103.7 > 103.8
- 103.8 > 103.9

Comes from: -. Leads to: 79, 84, 90, 102.

## Workflow 107: Shelf refresh

Status: drawing approved, version 1

Scenario: On Tuesday at Main Street Liquors, Tito's sells out, the price of Jameson changes, and a new bourbon comes in. Tito's and Jameson change on the site at once. The Bourbon shelf is redone right away, and the new bourbon is on it the same day.

Came from: A live store: any change to an item on its shelves

Done: The store is live (Workflow ID 104)

Objective: The shelves match what the store sells, every day

Note: Cheski, Dec 16, 2026: when a shelf is refreshed, and when it is not. Price, sold out and paused never need a new picture; they show on top of it at once. A new item, an item taken off for good, or a new picture means the shelf is redone right away, the same day (Cheski, Dec 18: not overnight), only for the shelf that changed. Until the new picture passes, shoppers see the old one. Items VSS placed by hand stay where they are. Cost (Cheski, Dec 18): each redo is done as it comes in; if redos start to cost too much, a charge for them is added later.

Built in the app: partly. Have: Making shelf pictures from the shelf editor; Currently unavailable on top of a picture. Missing: Redoing a shelf as soon as it changes; The machine check of each new picture; Telling the store what changed

Boxes:
- 107.1 [start] Start: an item on a live shelf changes | Price, stock, pause, new, gone, picture
  Help: Things change every day on a live store's shelves:
1. A price changes
2. An item sells out or comes back
3. The store pauses an item (Workflow ID 73)
4. A new item comes in
5. An item is taken off for good
6. VSS fixes an item's picture

Example: Main Street Liquors gets a new bourbon.
- 107.2 [question] Does the shelf picture change? | Only if an item is added, removed or re-pictured
  Help: Price, sold out and paused don't change the picture. A new item, an item taken off for good, or a new picture for an item does. Example: the new bourbon: yes. Tito's sold out: no.
- 107.2A [status] Shown on top of the picture | Right away, no new picture
  Help: The change shows at once, on top of the shelf picture: the new price, or "Currently unavailable" with no Add to cart. Example: Tito's shows Currently unavailable within the hour.
- 107.3 [step] Shelf redo starts right away | The item can't be bought meanwhile
  Help: The shelf is redone the same day, as soon as the change comes in (Cheski, Dec 18). An item taken off for good shows Currently unavailable, with no Add to cart, until its shelf is redone (Workflow ID 108). Example: the new bourbon comes in at 2 PM; the Bourbon shelf is redone at once.
- 107.4 [step] The machine redoes the shelf | Same rules as Workflow ID 106
  Help: Only the shelf with the change is redone. Items are placed by type, then brand, then size. Items VSS placed by hand for the store stay where they are. Example: the new bourbon goes next to its brand.
- 107.5 [step] New shelf pictures made | Only for shelves that changed
  Help: The machine makes the new pictures and marks where each item is. Example: 1 new picture for the Bourbon aisle.
- 107.6 [question] Picture passes the check? | The machine checks every new picture
  Help: The machine checks the new picture: every item there, nothing cut off, tap spots right. Example: yes. Or: no, a bottle is missing.
- 107.6A [act] Old picture stays; VSS fixes it | Then back to 107.5
  Help: The shopper keeps seeing the old picture until the new one passes. VSS gets it on a list to fix. Example: VSS moves the missing bottle and the picture is made again.
- 107.7 [step] New pictures go live | As soon as they pass
  Help: The new picture replaces the old one as soon as it passes the check, the same day. The store sees what changed on its dashboard. Example: "Bourbon aisle updated: 1 new item."
- 107.8 [objective] Objective: shelves match the store | Every day, without a new design
  Help: Done. The shelves show the store's items as they are: small changes show at once, and a changed shelf is redone the same day. Example: the new bourbon is on the shelf that afternoon.

Arrows:
- 107.2 > 107.3 (Yes)
- 107.2 > 107.2A (No)
- 107.1 > 107.2
- 107.3 > 107.4
- 107.4 > 107.5
- 107.5 > 107.6
- 107.6 > 107.7 (Yes)
- 107.6 > 107.6A (No)
- 107.6A > 107.5
- 107.7 > 107.8

Comes from: 106, 108. Leads to: 73, 106, 108.

## Workflow 108: Taking a product off the shelf

Status: drawing approved, version 1

Scenario: A vodka is recalled. VSS takes it off for every store that sells it. It shows as Currently unavailable at once, a shopper with a pre-order for Saturday gets that bottle refunded, and each Vodka shelf is redone the same day. The item and our work on it are kept, in case it comes back.

Came from: A live store: the store, its POS file, or VSS

Done: An item has to stop being sold

Objective: The item is off the shelf, shoppers are looked after, and nothing is lost

Note: Cheski, Dec 16, 2026: every reason an item comes off the shelf, and what happens, in one place. Three kinds: for a short time (Currently unavailable), until a fix (Currently unavailable, then back), and for good (Currently unavailable at once, then the shelf is redone the same day, Cheski, Dec 18). Nothing is ever deleted. Only VSS can take an item off for every store at once.

Built in the app: partly. Have: Pause and Currently unavailable; Inactive items set aside on a POS read. Missing: VSS taking an item off for every store at once; Refunding that item on open orders; Redoing the shelf the same day (Workflow ID 107)

Boxes:
- 108.1 [start] Start: an item has to come off | From the store, its POS file, or VSS
  Help: Every reason an item stops being sold, in one place:
1. The store pauses it (Workflow ID 73)
2. It sells out (Workflow ID 76)
3. The store says our record is wrong (Workflow ID 22)
4. It has no real price (Workflow ID 91)
5. It goes inactive in the store's POS (Workflow ID 9)
6. VSS takes it off: a recall, or not legal to sell

Example: a vodka is recalled.
- 108.2 [question] Only for a short time? | Paused or sold out
  Help: A paused or sold out item comes back by itself, so it stays where it is. Example: Tito's sold out: yes. A recall: no.
- 108.2A [status] Stays on the shelf | Currently unavailable: IDs 73, 76
  Help: The item stays on the shelf picture, marked Currently unavailable, with no Add to cart. It comes back when the store resumes it or stock is back. Example: Tito's is back on Friday.
- 108.3 [question] Off until something is fixed? | A wrong record, or no real price
  Help: Some items come off only until a fix: the store says our record is wrong and VSS is checking (22), or the price is blank or $0 (91). Example: a wine with a $0 price: yes.
- 108.3A [status] Unavailable until it is fixed | Then back on; Workflow IDs 22 and 91
  Help: The item shows Currently unavailable, with no Add to cart, until the fix is in, then it can be bought again. Nothing comes back by itself. Example: the store sets the price to $18.99 and the wine can be bought again.
- 108.4 [step] Off for good | Inactive in the POS, or VSS takes it off
  Help: The store stopped selling it (inactive in its POS, Workflow ID 9), or VSS took it off for every store: a recall, or not legal to sell. Example: the recalled vodka, at every store that sells it.
- 108.5 [step] Unavailable right away | No Add to cart; not in search
  Help: From that moment it shows Currently unavailable on the shelf, with no Add to cart, and it no longer comes up in search. Example: the recalled vodka can't be bought within a minute.
- 108.6 [step] Open orders: the store is told | Hold lowered; refund only if charged
  Help: If an open order, pre-order or back order has the item, the store is told and that item comes off the order, the same as an item that can't be filled (Workflow ID 85). What happens to the money depends on the order:
1. Card on hold: the hold is lowered.
2. Not charged yet (a scheduled order): nothing to give back.
3. Already charged: that item is refunded.

The rest of the order goes on. Example: one bottle comes off a pre-order for Saturday; nothing was charged yet.
- 108.7 [step] Shelf redone the same day | Workflow ID 107
  Help: The shelf is redone right away, so the bottle is gone from the picture the same day (Workflow ID 107). Example: the Vodka shelf is redone that afternoon.
- 108.8 [step] Kept, never deleted | Our work on it is kept
  Help: The item and our work on it (the master match, its picture) are kept. If the store sells it again, it comes back without starting over. Example: the store turns it active again in March and it goes back on the shelf.
- 108.9 [objective] Objective: off the shelf, nothing lost | Can come back any time
  Help: Done. The item can't be bought, shoppers with open orders are looked after, and nothing about it is lost. Example: the recall is handled at every store in one step.

Arrows:
- 108.1 > 108.2
- 108.2 > 108.3 (No)
- 108.2 > 108.2A (Yes)
- 108.3 > 108.4 (No)
- 108.3 > 108.3A (Yes)
- 108.4 > 108.5
- 108.5 > 108.6
- 108.6 > 108.7
- 108.7 > 108.8
- 108.8 > 108.9

Comes from: 107. Leads to: 9, 22, 73, 76, 85, 91, 107.
