# Product data and picture sources

Written Dec 22, 2026 by VSS Operations, from Cheski's review of Gregg London's offer.

**Status (Dec 22, 2026, 10:45 PM):** parked. Cheski will come back to this later. Open items: full file link from Gregg, rights in writing, the reference catalog table OK through Workflow, and a storage plan check.
Purpose: one place to find this again when it is time to reach out.

## 1. Gregg London (data broker) - BOUGHT

- **Who:** Gregg London, data broker. Site: upcdata4bevalc.com.
- **Deal (Dec 22, 2026):** $1,000 for about 365,000 products with pictures.
  - About 165,000 beer, wine and liquor products.
  - Over 200,000 supermarket products: perishables, shelf-stable and the rest.
- **Updates:** he says he gets new products every day. Earlier emails mentioned quarterly updates "in perpetuity". Get the update terms in writing.
- **Still to get in writing:** that VSS may show the data and pictures on store websites.
- **Delivery:** to be confirmed. Plan: Dropbox link, copied cloud to cloud into our storage. See section 5.

### What his sample showed (454 products, 149 columns)

- **Good:**
  - UPC on 451 of 454 rows. 433 pass the check digit. No UPC appears twice.
  - Brand, maker, category, container and country on every row.
  - Size on about 70% of rows. ABV and full product name on about 67%.
  - Kosher marks (OU, OK, Passover, Mevushal) on 41 wine rows.
- **Weak:**
  - Wine rows often have no full name and no ABV.
  - The nutrition and allergen columns are almost all empty. Liquor doesn't need them.
  - No dimensions or weight in the sample. Ask whether the full file has them.
  - Case pack is on only 9 rows.
- **Leading zero:** Excel dropped it on most UPCs. Pad to 12 digits before matching.
- **Overlap:** only 52 of his 451 UPCs were already in our database, 20 of them as master products. Almost 9 in 10 were new to us.

### His pictures (15 checked by eye, then the folder in Google Drive)

- 2000 x 2000 pixels, pure white background, straight-on front, whole product, sharp labels.
- Each size of a product has its own picture.
- File names are the 14-digit UPC plus a view code, for example `00080480275303_A1C1.jpg`. This is the GS1 Product Image Specification naming, so each picture matches its UPC with no guessing.
- Cheski's copy: Google Drive > Projects > VSS > VSS Images.

## 2. Where product data comes from (industry)

1. **GS1 US:** issues every UPC. Brands enter basic facts in "Verified by GS1": brand, name, size and a picture link. Paid. Tells you who owns a UPC.
2. **GDSN (Global Data Synchronization Network):** where manufacturers send full product data to retailers. Big retailers require it. Run by data pools such as Syndigo, 1WorldSync and Salsify. Expensive.
3. **TTB COLA public registry (alcohol only):** every US alcohol label must be federally approved. Updated daily and free. Has brand, type, ABV, label scans and the approval date. Label scans are flat, so they aren't shelf pictures. Good for finding new liquor products.
4. **Distributors and states:** catalogs from distributors such as Southern Glazer's and RNDC, and monthly state liquor price lists with UPCs.

## 3. Where product pictures come from (industry)

1. **Photo studios that brands pay.** Gladson and ItemMaster are well-known examples, both now part of Syndigo. They shoot on white from set angles, name files by UPC and view code, and send them to retailers.
2. **The brand's own picture link** in GS1 or GDSN.
3. **Retailer websites.** Usually the same studio pictures, but smaller and renamed.
4. **TTB label scans** for alcohol: flat labels only.

**What we know about Gregg's pictures:** his file names follow the GS1 standard. That points to the normal industry picture supply rather than pictures copied from websites. Which company is behind them is not known. Ask him.

**Not confirmed:** the exact meaning of each letter in "A1C1". It is believed to be the main front view.

## 4. How we use it (Cheski, Dec 22, 2026)

- **Do not load everything into Master Data.** Only take what we need.
- Keep the full list as a **reference catalog**, by UPC.
- When a store's POS shows a UPC we don't have, pull that product and its picture from the catalog into Master Data.
- The reference catalog is a new table, so it needs Cheski's OK through Workflow first.
- **Required to go live:** UPC, brand, name, size, type and picture. The detail attributes (wine sweetness, mash bill and so on) and case pack are extras.

## 5. Storage and moving the files

- **Data:** under 1 GB. Fine in our database.
- **Pictures:** about 1.2 MB each, so roughly 440 GB for 365,000. Copies for the shelf at about 600 px are around 80 KB each, about 30 GB in all.
- **Where:** Supabase Storage, which already holds our 11,114 pictures, costs about $9 a month for 440 GB. Cloudflare R2 would be about $7 a month. Check our Supabase plan's limit first.
- **How:** cloud to cloud from Dropbox through Dropbox's official connection (api.dropboxapi.com and content.dropboxapi.com), with a Dropbox key Cheski makes once. Copy one file at a time, keep a done list, and resume if stopped. Expect one or more nights.

## 6. Related gap found

- Products store height, width, length and weight, but these were never on the attribute list. That was sent to Workflow in OPS-093 to add as basic attributes.

## 7. Open-market prices (looked up Dec 22, 2026; confirm with each seller)

| Source | What you get | Price found |
| --- | --- | --- |
| Go-UPC | Lookup by UPC: name, picture, description | From $74.95/month for 5,000 lookups; up to 450,000/month on higher plans |
| Barcode Lookup | Lookup by UPC, with pictures | $99/month (5,000 lookups) to $949/month (500,000 lookups) |
| UPCitemdb | Lookup by UPC | $99/month (20,000 a day) or $699/month (150,000 a day); pictures not confirmed |
| 1WorldSync | Full GDSN product data | Quote only. Estimates: $500 to $2,000/month mid-size; $25,000 to $90,000+/year large |
| Syndigo | Full product data and studio pictures | Quote only. One estimate: about $46,000/year small business, $252,000/year enterprise |
| SevenFifty | Alcohol data with label pictures and bottle shots | Quote only |
| GS1 US (Verified by GS1) | Basic UPC facts | US retailer price not found |
| State price books (for example Iowa, NC) | UPCs and wholesale cost, no pictures | Free |

**Notes:**
- Lookup services charge per lookup and are meant for looking up one product at a time. Check whether their terms allow keeping a copy before using one to build a database.
- Gregg's $1,000 for about 365,000 products with full-size pictures is far below anything listed here.

## 8. Package 1 from Gregg (received Dec 23, 2026, data only, no pictures)

7 Excel files, 35 columns each (the perishable file has 150, with nutrition).

| File | Products | Valid UPCs | Full name | Maker | Size | ABV | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Wine | 84,353 | 83,697 | 0 | 84,338 | 84,342 | 2 | Grape on almost all; region and appellation; 6,598 case UPCs |
| Liquor | 56,326 | 55,902 | 56,326 | 55,629 | 56,323 | 56,309 | Very complete |
| Beer | 8,904 | 8,715 | 8,904 | 8,904 | 7,799 | 4,799 | Pack and size in Container |
| Ready-to-drink | 6,210 | 6,181 | 6,210 | 6,210 | 5,506 | 6,209 | |
| Mixers | 2,629 | 2,614 | 2,629 | 2,601 | 2,319 | 2,628 | |
| Gift sets | 2,318 | 2,315 | 2,318 | 2,318 | 2,316 | 2,318 | |
| Perishable food | 7,143 | 3,391 | 3,752 | 1 | 0 | n/a | Deli and bulk; UPCs are store-made "2..." weight codes, not national UPCs; nutrition filled |

- **Total:** 162,805 unique valid UPCs. No UPC appears twice within a file.
- **Overlap:** we have 1,828 master UPCs in all, so at most about 1% of these are already ours.
- **Wine has no full product name and no ABV.** Build the name from brand + grape + type (for example "Lini 910 Lambrusco Sparkling Wine").
- **No dimensions or weight** in any file.
- **Perishable file:** the "2..." codes are random-weight codes that change by store, so they can't be matched to a store's POS the way real UPCs can. Use it for names and nutrition only.
- **Raw files:** stored in Supabase Storage, bucket `reference-data` (private), file `package 1.zip`, 18,031,024 bytes (checked: same size as the original). Uploaded Dec 23, 2026.

## 9. First test: Midwood Wine POS vs Gregg package 1 (Dec 23, 2026)

Read-only FirstChoice read (report API_Items): 7,772 active items. Saved as `reference-data/pos-reads/midwood-firstchoice-2026-12-23.json`.

| Result | Items (unique UPCs) |
| --- | --- |
| No usable UPC | 470 items |
| Usable UPCs | 6,969 |
| Already in Master Data | 873 (13%) |
| New, found in Gregg's data | 2,029 (29%) |
| Found in neither | 4,067 (58%) |

- In all, Gregg's data has 2,674 of Midwood's UPCs (38%).
- Master + Gregg covers 2,902 of 6,969 (42%).
- The "neither" list is mostly real national products (for example El Dorado 21, Willet 8 Year), not store codes. Package 1 is the first file; later files may fill more.
