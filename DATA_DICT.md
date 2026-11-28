# Data dictionary

## history.csv
Listings from the last six months.

- **our_bid**: what we bid. Blank if we did not bid.
- **outcome**: `won`, `lost` or `no_bid`.
- **winning_price**: the lowest competing price. It is recorded for `lost` and `no_bid` listings. It is blank when we won, because then we only know it was higher than our bid.
- **our_cost**: our real cost of the job. It is recorded only for jobs we won and completed.
- **urgent**: 1 if the customer marked the listing as urgent.

## open_listings.csv
Listings open now.

- **pickup_day**: number of days from today until pickup (1 to 21).
- **note**: free text typed by the customer.
