# FairwAI Fellowship
## Take-home exercise: Marketplace

**Deadline:** Wednesday, December 2, 2026 at 11:59 PM US Eastern Time
**Expected effort:** about 90 minutes
**Candidate ID:** M34352

The files in this folder were generated for you alone. Please do not share them or post them publicly.

---

### The situation

We win pet-transport jobs by bidding on public job boards, and the lowest price wins the job. You have six months of bidding history and 65 listings that are open right now. Decide which listings to bid on and how much to bid, so that we make as much profit as possible.

### How the market works

- **Winning:** we win a listing if our bid is lower than the lowest competing price.
- **Profit:** when we win, we are paid our bid and we spend our real cost of doing the job. Profit = bid − cost.
- **Capacity:** we can complete 10 jobs. If we win more than 10 different jobs, the extra jobs (latest pickup first) fall through. Each one costs us $300 and earns nothing.
- **Duplicates:** some trips are posted more than once. If we win the same trip twice, we pay a $150 penalty.
- **Skipping:** you may skip any listing. A skipped listing earns nothing and costs nothing.

### What is in this folder

| File | What it is |
|---|---|
| `history.csv` | Past listings from the last six months, with our bids and the outcomes |
| `open_listings.csv` | The listings open now |
| `DATA_DICT.md` | What each column means |

### What to send back

1. `bids.csv` with the columns `id, bid`, containing every row of `open_listings.csv`. Leave `bid` blank to skip a listing.
2. Your code, in any language.
3. Evidence of how you worked: either a git repository with commits made along the way, or a screen recording of three to five minutes.
4. `NOTES.md`, which must start with this line:

   ```
   EXPECTED_PROFIT_USD: <your own estimate of total profit, to the dollar>
   ```

   After that, write up to one page covering: how you estimated our cost and the competition, what the data cannot tell you, what you assumed, which tools you used and for what, and what you would check before bidding with real money.

Put everything in one folder and reply to our email with a zip file attached, or with a link to a GitHub repository or a shared Drive or Dropbox folder that anyone with the link can open.

### How we will look at it

- You may use any tools, including AI assistants. Tell us what you used. We expect you to use them on the job. We care about whether you checked what they gave you.
- If we move forward, you will walk us through your approach on a call and rerun it under a changed condition while we watch.
- An honest, partial submission is better than a complete one that hides problems.

Good luck. We look forward to seeing your work.
