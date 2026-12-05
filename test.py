# test.py
from filter import FilterFactory
from rate_limiter import RateLimiter
from request import Request

results = []

def run(name, fn, expected):
    try:
        actual = fn()
    except Exception as e:
        actual = type(e).__name__
    ok = actual == expected
    results.append(ok)
    print(f"PASS | {name}" if ok else f"FAIL | {name} | expected={expected} actual={actual}")

def req(t, first="john", last="doe", country="us", ip="1.1.1.1"):
    return Request(first_name=first, last_name=last, country=country, ip=ip, timestamp=t)

def limiter(window, *specs):  # spec = (type, limit, operator, value)
    rl = RateLimiter(window)
    for typ, limit, op, value in specs:
        rl.upsertFilter(FilterFactory(typ, limit, op, value), typ)
    return rl

# ---- factory ----
for typ, cls in [("first_name", "FirstNameFilter"), ("last_name", "LastNameFilter"),
                 ("country", "CountryFilter"), ("ip", "IPFilter")]:
    run(f"factory: {typ}", lambda t=typ: type(FilterFactory(t, 1, "AND", "x")).__name__, cls)
run("factory: invalid type", lambda: FilterFactory("bogus", 1, "AND", "x"), "ValueError")

# ---- basics ----
run("no filters raises", lambda: RateLimiter(10).canServe(req(1)), "Exception")

def sliding_window():
    rl = limiter(10, ("first_name", 2, "AND", "john"))
    return [rl.canServe(req(t)) for t in (1, 2, 3, 11, 11, 12)]
run("sliding window", sliding_window, [True, True, False, True, False, True])

def boundary():
    rl = limiter(10, ("first_name", 1, "AND", "john"))
    return [rl.canServe(req(t)) for t in (0, 9, 10)]
run("boundary: request at t-window is evicted", boundary, [True, False, True])

def rejected_not_recorded():
    rl = limiter(10, ("first_name", 1, "AND", "john"))
    return [rl.canServe(req(t)) for t in (1, 2, 11)]
run("rejected request is not recorded", rejected_not_recorded, [True, False, True])

# ---- filter value matching ----
def non_matching_skips():
    rl = limiter(10, ("first_name", 1, "AND", "prashar"))
    return [rl.canServe(req(t, first="panda")) for t in (1, 2, 3)]
run("non-matching request is not limited", non_matching_skips, [True, True, True])

def only_matching_counts():
    rl = limiter(10, ("first_name", 1, "AND", "prashar"))
    return [rl.canServe(req(1, first="prashar")), rl.canServe(req(2, first="panda")),
            rl.canServe(req(3, first="prashar"))]
run("only matching requests count", only_matching_counts, [True, True, False])

def attr_test(attr, kw):
    rl = limiter(10, (attr, 1, "AND", "x"))
    return [rl.canServe(req(1, **{kw: "x"})), rl.canServe(req(2, **{kw: "x"})),
            rl.canServe(req(3))]
for attr, kw in [("first_name", "first"), ("last_name", "last"), ("country", "country"), ("ip", "ip")]:
    run(f"{attr} filter uses its own attribute", lambda a=attr, k=kw: attr_test(a, k), [True, False, True])

run("None attribute is not applicable",
    lambda: [limiter(10, ("ip", 1, "AND", "1.1.1.1")).canServe(req(1, ip=None))], [True])

# ---- AND ----
def and_quota():
    rl = limiter(10, ("first_name", 2, "AND", "john"), ("country", 1, "AND", "us"))
    return [rl.canServe(req(1, country="us")), rl.canServe(req(2, country="us")),
            rl.canServe(req(3, country="uk"))]
run("AND: rejected request doesn't consume quota", and_quota, [True, False, True])

def and_both():
    rl = limiter(10, ("first_name", 1, "AND", "john"), ("country", 5, "AND", "us"))
    return [rl.canServe(req(1, first="john")), rl.canServe(req(2, first="john")),
            rl.canServe(req(3, first="mary"))]
run("AND: every matching filter must pass", and_both, [True, False, True])

# ---- OR ----
def or_any():
    rl = limiter(10, ("first_name", 1, "OR", "john"), ("country", 2, "OR", "us"))
    return [rl.canServe(req(t)) for t in (1, 2, 3)]
run("OR: any matching filter with room allows", or_any, [True, True, False])

def or_skip_neutral():
    rl = limiter(10, ("first_name", 1, "OR", "john"), ("country", 1, "OR", "us"))
    return [rl.canServe(req(1, first="john", country="us")),
            rl.canServe(req(2, first="john", country="us")),
            rl.canServe(req(3, first="john", country="uk")),
            rl.canServe(req(4, first="mary", country="us")),
            rl.canServe(req(5, first="mary", country="uk"))]
run("OR: skipped filter is neutral, none matching = allow", or_skip_neutral,
    [True, False, False, False, True])

# ---- upsert ----
def upsert_replaces():
    rl = limiter(10, ("first_name", 1, "AND", "john"))
    a, b = rl.canServe(req(1)), rl.canServe(req(2))
    rl.upsertFilter(FilterFactory("first_name", 2, "AND", "john"), "first_name")
    return [a, b, rl.canServe(req(3))]
run("upsert replaces filter (state lives in limiter)", upsert_replaces, [True, False, True])

print(f"\n{sum(results)}/{len(results)} passed")