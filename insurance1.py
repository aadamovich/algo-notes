# Example: basic insurance data processing without external libraries

# --- Sample data -----------------------------------------------------------

# List of policyholders
customers = [
    {"id": 1, "name": "Alice",   "age": 28, "segment": "retail"},
    {"id": 2, "name": "Bob",     "age": 52, "segment": "retail"},
    {"id": 3, "name": "Charlie", "age": 41, "segment": "corporate"},
]

# List of insurance policies
policies = [
    {"policy_id": "P-100", "customer_id": 1, "type": "car",    "base_premium": 300.0, "status": "active"},
    {"policy_id": "P-101", "customer_id": 1, "type": "health", "base_premium": 450.0, "status": "active"},
    {"policy_id": "P-200", "customer_id": 2, "type": "home",   "base_premium": 500.0, "status": "lapsed"},
    {"policy_id": "P-300", "customer_id": 3, "type": "car",    "base_premium": 280.0, "status": "active"},
]

# List of claims
claims = [
    {"claim_id": "C-1", "policy_id": "P-100", "amount": 1500.0, "fraud_flag": False},
    {"claim_id": "C-2", "policy_id": "P-100", "amount":  700.0, "fraud_flag": False},
    {"claim_id": "C-3", "policy_id": "P-101", "amount": 3000.0, "fraud_flag": True},
    {"claim_id": "C-4", "policy_id": "P-300", "amount":  400.0, "fraud_flag": False},
]

# --- Helper lookups -------------------------------------------------------

def get_customer_by_id(customer_id):
    for c in customers:
        if c["id"] == customer_id:
            return c
    return None

def get_claims_for_policy(policy_id):
    result = []
    for cl in claims:
        if cl["policy_id"] == policy_id:
            result.append(cl)
    return result

# --- Risk scoring / premium calculation -----------------------------------

def compute_policy_risk_score(policy):
    """
    Very naive risk scoring:
      - base 1.0
      - +0.2 if car insurance
      - +0.3 if health insurance
      - +0.1 if customer older than 45
      - +0.5 if there is any fraudulent claim on the policy
    """
    risk = 1.0

    if policy["type"] == "car":
        risk += 0.2
    elif policy["type"] == "health":
        risk += 0.3

    customer = get_customer_by_id(policy["customer_id"])
    if customer and customer["age"] > 45:
        risk += 0.1

    # Fraudulent claim check
    for cl in get_claims_for_policy(policy["policy_id"]):
        if cl["fraud_flag"]:
            risk += 0.5
            break

    return risk


def compute_adjusted_premium(policy):
    """
    Adjust premium based on risk score.
    Rule of thumb:
       adjusted = base_premium * risk_score
    """
    risk = compute_policy_risk_score(policy)
    return policy["base_premium"] * risk

# --- Aggregations / reporting ---------------------------------------------

def total_claims_paid_for_customer(customer_id):
    """
    Sum all claim amounts linked to customer’s policies
    (ignoring fraud checks, just paid amounts).
    """
    total = 0.0
    for policy in policies:
        if policy["customer_id"] != customer_id:
            continue
        for cl in get_claims_for_policy(policy["policy_id"]):
            total += cl["amount"]
    return total


def summarize_customer(customer_id):
    """
    Build a simple summary for one customer:
      - list policies with risk and adjusted premium
      - total claims paid
    """
    customer = get_customer_by_id(customer_id)
    if not customer:
        return None

    summary = {
        "customer": customer["name"],
        "segment": customer["segment"],
        "policies": [],
        "total_claims_paid": total_claims_paid_for_customer(customer_id),
    }

    for policy in policies:
        if policy["customer_id"] != customer_id:
            continue
        if policy["status"] != "active":
            continue  # only include active policies

        risk = compute_policy_risk_score(policy)
        adjusted_premium = compute_adjusted_premium(policy)

        summary["policies"].append({
            "policy_id": policy["policy_id"],
            "type": policy["type"],
            "status": policy["status"],
            "base_premium": policy["base_premium"],
            "risk_score": round(risk, 2),
            "adjusted_premium": round(adjusted_premium, 2),
        })

    return summary


def segment_loss_ratio(segment_name):
    """
    Very rough 'loss ratio' per segment:
      loss_ratio = total_claims / total_base_premium
    for all active policies in that segment.
    """
    total_claims = 0.0
    total_premiums = 0.0

    for policy in policies:
        if policy["status"] != "active":
            continue

        cust = get_customer_by_id(policy["customer_id"])
        if not cust or cust["segment"] != segment_name:
            continue

        total_premiums += policy["base_premium"]

        for cl in get_claims_for_policy(policy["policy_id"]):
            total_claims += cl["amount"]

    if total_premiums == 0:
        return 0.0

    return total_claims / total_premiums

# --- Demo run -------------------------------------------------------------

if __name__ == "__main__":
    # 1) Per-customer summaries
    for c in customers:
        s = summarize_customer(c["id"])
        print("==== Customer Summary ====")
        print("Name:", s["customer"])
        print("Segment:", s["segment"])
        print("Total claims paid:", s["total_claims_paid"])
        print("Policies:")
        for p in s["policies"]:
            print(
                "  - {id} [{type}] base={base} risk={risk} adjusted={adj}".format(
                    id=p["policy_id"],
                    type=p["type"],
                    base=p["base_premium"],
                    risk=p["risk_score"],
                    adj=p["adjusted_premium"],
                )
            )
        print()

    # 2) Segment-level loss ratios
    for segment in ("retail", "corporate"):
        ratio = segment_loss_ratio(segment)
        print(
            "Segment {seg} loss ratio: {ratio:.2f}".format(
                seg=segment, ratio=ratio
            )
        )