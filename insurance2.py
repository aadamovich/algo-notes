# --- Existing raw data (from previous example) -----------------------------

customers = [
    {"id": 1, "name": "Alice",   "age": 28, "segment": "retail"},
    {"id": 2, "name": "Bob",     "age": 52, "segment": "retail"},
    {"id": 3, "name": "Charlie", "age": 41, "segment": "corporate"},
]

policies = [
    {"policy_id": "P-100", "customer_id": 1, "type": "car",    "base_premium": 300.0, "status": "active"},
    {"policy_id": "P-101", "customer_id": 1, "type": "health", "base_premium": 450.0, "status": "active"},
    {"policy_id": "P-200", "customer_id": 2, "type": "home",   "base_premium": 500.0, "status": "lapsed"},
    {"policy_id": "P-300", "customer_id": 3, "type": "car",    "base_premium": 280.0, "status": "active"},
]

claims = [
    {"claim_id": "C-1", "policy_id": "P-100", "amount": 1500.0, "fraud_flag": False},
    {"claim_id": "C-2", "policy_id": "P-100", "amount":  700.0, "fraud_flag": False},
    {"claim_id": "C-3", "policy_id": "P-101", "amount": 3000.0, "fraud_flag": True},
    {"claim_id": "C-4", "policy_id": "P-300", "amount":  400.0, "fraud_flag": False},
]

# --- Index building --------------------------------------------------------

# 1) Direct access to a policy by its ID
policy_by_id = {}
for p in policies:
    policy_by_id[p["policy_id"]] = p

# 2) All policies of a given customer
policies_by_customer = {}
for p in policies:
    cid = p["customer_id"]
    if cid not in policies_by_customer:
        policies_by_customer[cid] = []
    policies_by_customer[cid].append(p)

# 3) All claims for a given policy
claims_by_policy = {}
for cl in claims:
    pid = cl["policy_id"]
    if pid not in claims_by_policy:
        claims_by_policy[pid] = []
    claims_by_policy[pid].append(cl)

# --- Matching functions using indexes -------------------------------------

def get_policy_by_id_fast(policy_id):
    """
    O(1) lookup using dict instead of scanning policies list.
    """
    return policy_by_id.get(policy_id)


def get_policies_for_customer_fast(customer_id):
    """
    O(1) to get the list reference (plus O(k) to iterate over
    that customer’s policies), instead of O(N) scan over all policies.
    """
    return policies_by_customer.get(customer_id, [])


def get_claims_for_policy_fast(policy_id):
    """
    O(1) to get list of claims (plus O(k) to iterate),
    instead of O(M) scan over all claims.
    """
    return claims_by_policy.get(policy_id, [])


def get_claims_for_customer_fast(customer_id):
    """
    Example: all claims for a customer, using both indexes.
      - First get customer policies via policies_by_customer
      - Then for each, get claims via claims_by_policy
    """
    result = []
    customer_policies = policies_by_customer.get(customer_id, [])
    for p in customer_policies:
        pid = p["policy_id"]
        for cl in claims_by_policy.get(pid, []):
            result.append(cl)
    return result

# --- Example usage / comparison -------------------------------------------

def get_policies_for_customer_naive(customer_id):
    """
    Older O(N) version for comparison.
    """
    result = []
    for p in policies:
        if p["customer_id"] == customer_id:
            result.append(p)
    return result


def demo():
    cid = 1

    print("Naive policies for customer", cid)
    for p in get_policies_for_customer_naive(cid):
        print("  ", p)

    print("\nIndexed policies for customer", cid)
    for p in get_policies_for_customer_fast(cid):
        print("  ", p)

    print("\nIndexed claims for customer", cid)
    for cl in get_claims_for_customer_fast(cid):
        print("  ", cl)


if __name__ == "__main__":
    demo()