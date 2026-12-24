# Kraken L2 Order Book: Notes

## Order book basics
- **Bids** = buy orders. **Asks** = sell orders.
- **Best bid** = highest bid. **Best ask** = lowest ask.
- **Spread** = best ask − best bid.
- A bid at or above the best ask trades immediately (taker hits maker), so a real book is never crossed. If my local book is crossed (best bid >= best ask), my code has a bug.
- **L2** = total quantity per price level. **L3** = individual orders.
- **Depth** = number of levels tracked per side. Mine: 10.

## Kraken feed (WebSocket v2, `book` channel)
- Endpoint: `wss://ws.kraken.com/v2`
- Subscribe: `method: subscribe`, `params: {channel: book, symbol: [BTC/USD], depth: 10}`
- Message types seen (from `data.json`):
  - `status`: system online/version info
  - subscribe ack: `method: subscribe, success: true`
  - `heartbeat`: keep-alive
  - `book` / `snapshot`: full top 10 bids + asks, plus checksum
  - `book` / `update`: only the levels that changed, plus checksum

## Update rules
1. Price not in book → add it.
2. Price already in book → replace its quantity.
3. Quantity 0 → remove that level.
4. After every update → truncate to depth 10 myself. Kraken does **not** send a removal for levels pushed out of the top 10.
   - Seen in data: adding 45499.9 pushed 45494.3 out with no message. When 45499.9 was later removed, Kraken re-sent 45494.7 to fill the open slot.
- Best price is always closest to the spread; the worst level is the one that falls off.
  - Bids: drop the lowest. Asks: drop the highest.

## Checksum
- Fingerprint of the top 10 bids and asks (CRC32), like a receipt total.
- If my checksum matches Kraken's, my book is identical to theirs.
- If I miss or misapply one update, every checksum after fails until I resubscribe and rebuild from a fresh snapshot.
- Built from exact price/qty digits, so floats will break it.
- Docs example should produce: 3310070434

## Design (Step 2)
**Structure:** one sorted array per side, searched with binary search.
- Bids sorted **highest → lowest** (best bid at index 0, worst at the end)
- Asks sorted **lowest → highest** (best ask at index 0, worst at the end)

**Why not the alternatives:**
- Heap: easy to drop the worst, but best price isn't at the root, finding a specific price is O(n), and it isn't fully sorted (bad for the checksum).
- Dict (price → qty): O(1) lookup/update/delete, but no order, so best price, truncation, and checksum all need sorting.

**Costs (n = levels per side):**
| Operation | Cost |
|---|---|
| Find a price / where it goes | O(log n) |
| Change qty of an existing price | O(log n) |
| Insert a new price | O(n) (shift) |
| Delete a price (qty 0) | O(n) (shift) |
| Best price | O(1) (index 0) |
| Drop worst level | O(1) (last index) |
| Top 10 in order | no extra work (already sorted) |

**Why it's fine:** n = 10, so O(n) shifting is about 10 steps.
**At depth 1,000 with high update rates:** O(n) inserts/deletes would start to matter; revisit (e.g. a sorted container or dict + sorted structure).

**Number type:** prices and quantities as `Decimal` (created from strings), not float.
- Floats can't store most decimals exactly (`0.1 + 0.2 != 0.3`) and display differently than Kraken sends (`6e-05`).

## Open issues
- `data.json` was saved after `json.loads`, so prices became floats and may not match Kraken's exact digits. Fix before Step 4.
- Try the `asyncio.gather` version of the async toy.

## Status
- Step 1: done
- Step 2: done
- Next: Step 3, build the book logic and test it against `data.json` (no network)