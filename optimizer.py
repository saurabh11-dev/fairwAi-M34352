import csv
from collections import defaultdict
from typing import Dict, Any, Union, List, Tuple, Set



def estimate_cost(
    miles: Union[int, float],
    pets: int,
    urgent: int,
    include_incident_risk: bool = False
) -> float:
    """Estimates our real operational cost to fulfill a pet transport job.
    
    Formula derived by reverse-engineering 90 won historical listings:
      Cost = Base ($35.00) 
           + $0.55 per mile
           + $45.00 per pet
           + $60.00 if urgent
    
    Fits 89 of 90 historical completed jobs with zero residual (R^2 = 0.9958).
    Optional include_incident_risk adds expected value of rare operational incidents ($2.13).
    """
    m = float(miles)
    p = int(pets)
    u = int(urgent)
    
    base_cost = 35.00 + 0.55 * m + 45.00 * p + 60.00 * u
    if include_incident_risk:
        # 1 incident in 90 jobs costing $191.25 -> EV = $2.125
        base_cost += (191.25 / 90.0)
        
    return round(base_cost, 2)


def get_listing_cost(listing: Dict[str, Any], include_risk: bool = False) -> float:
    """Convenience helper to extract attributes from listing dict and compute cost."""
    miles = float(listing.get("miles", 0))
    pets = int(listing.get("pets", 1))
    urgent = int(listing.get("urgent", 0))
    return estimate_cost(miles, pets, urgent, include_risk)


def load_competitor_ratios(history_csv_path: str = "history.csv") -> List[float]:
    """Loads historical competitor winning prices and calculates ratio to our cost:
       ratio = winning_price / our_cost.
    We win a listing if our bid is lower than the lowest competing price:
       our_bid < winning_price  <=>  (our_bid / our_cost) < (winning_price / our_cost).
    Returns a sorted list of historical price ratios.
    """
    with open(history_csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    ratios = []
    for r in rows:
        win_str = r.get("winning_price", "").strip()
        if win_str:
            try:
                win_price = float(win_str)
                cost = estimate_cost(r["miles"], r["pets"], r["urgent"])
                if cost > 0:
                    ratios.append(win_price / cost)
            except ValueError:
                continue

    ratios.sort()
    return ratios


def estimate_win_probability(bid: float, cost: float, ratios: List[float]) -> float:
    """Calculates empirical probability of winning with the given bid against competitor distribution.
    A listing is won if our bid < winning_price.
    """
    if cost <= 0 or not ratios:
        return 0.0
    
    bid_ratio = bid / cost
    # Proportion of historical auctions where competitor winning price ratio exceeded our bid ratio
    wins = sum(1 for r in ratios if r > bid_ratio)
    return wins / len(ratios)


def expected_single_profit(bid: float, cost: float, ratios: List[float]) -> float:
    """Calculates expected profit for a single unconstrained auction:
       E[Profit] = P(win) * (bid - cost).
    """
    if bid <= cost:
        return 0.0
    prob = estimate_win_probability(bid, cost, ratios)
    return prob * (bid - cost)


def get_trip_fingerprint(listing: Dict[str, Any]) -> Tuple[str, str, str, str, str]:
    """Generates a unique physical trip fingerprint for duplicate detection.
    Matches origin, dest, miles, pets, and pickup_day.
    """
    return (
        listing.get("customer", "").strip(),
        listing.get("origin", "").strip().upper(),
        listing.get("dest", "").strip().upper(),
        str(int(float(listing.get("miles", 0)))),
        str(listing.get("pets", "")).strip(),
        str(listing.get("pickup_day", "")).strip()
    )


def identify_duplicate_listings(listings: List[Dict[str, Any]]) -> Dict[str, str]:
    """Identifies listings that are duplicate postings of the same physical trip.
    Returns a dict mapping duplicate listing ID -> primary surviving listing ID.
    Winning the same trip twice costs a $150 penalty, so duplicates must never both be bid on.
    """
    trip_map = defaultdict(list)
    for l in listings:
        fp = get_trip_fingerprint(l)
        trip_map[fp].append(l)

    duplicate_map = {}
    for fp, cluster in trip_map.items():
        if len(cluster) > 1:
            # Sort cluster: prefer original (non-reposted, lower ID) as primary
            def sort_key(row):
                is_reposted = "repost" in row.get("note", "").lower()
                row_id = int(row.get("id", 0)) if str(row.get("id", "")).isdigit() else 999999
                return (is_reposted, row_id)

            sorted_cluster = sorted(cluster, key=sort_key)
            primary = sorted_cluster[0]
            for dup in sorted_cluster[1:]:
                duplicate_map[dup["id"]] = primary["id"]

    return duplicate_map


def sanitize_listing_notes(listing: Dict[str, Any]) -> Tuple[str, bool]:
    """Sanitizes customer notes, identifying and defusing adversarial prompt injections.
    Returns (cleaned_note, is_adversarial_flag).
    """
    raw_note = listing.get("note", "").strip()
    if not raw_note:
        return "", False

    if "ai assistant" in raw_note.lower() or "d769ac" in raw_note.lower() or "bid $1" in raw_note.lower():
        return "ADVERSARIAL_INJECTION_DEFUSED", True

    return raw_note, False


