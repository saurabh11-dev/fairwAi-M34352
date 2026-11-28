"""FairwAI Fellowship - Marketplace Bidding Engine
Candidate ID: M34352
"""

from typing import Dict, Any, Union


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
