"""datacloud-py-vector-clock-causal — Lamport & Vector Clock happens-before causal ordering comparator for distributed state."""
def happens_before(vc_a, vc_b):
    keys = set(vc_a) | set(vc_b)
    le = all(vc_a.get(k, 0) <= vc_b.get(k, 0) for k in keys)
    lt = any(vc_a.get(k, 0) < vc_b.get(k, 0) for k in keys)
    return le and lt
