"""Deterministic finite checks of time, query and sampling examples."""
from fractions import Fraction as F
from itertools import product, permutations

def slots():
    cases = 0
    for tau in range(6):
        for i, life, bound, lag in product(range(tau+1),range(6),range(6),range(4)):
            e = i + life
            for delay in range(bound+1):
                times = [t for t in range(tau, tau+bound+2)
                         if t < tau+delay and t-lag < e]
                cap = max(0, min(bound, e+lag-tau))
                assert len(times) <= cap
                if delay == bound:
                    assert len(times) == cap
                if lag == 0:
                    assert all(t < tau + min(bound,life) for t in times)
                cases += 1
    print("Integer timing cases",cases)

def orders():
    bad = []
    for order in permutations(("read","revoke","use")):
        if order.index("read") > order.index("use"):
            continue
        permitted = True
        for event in order:
            if event == "revoke":
                permitted = False
            if event == "read":
                cached = permitted
            if event == "use" and cached and not permitted:
                bad.append(order)
    assert bad == [("read","revoke","use")]
    print("Stale grant in split model",bad)
    for order in permutations(("revoke","use")):
        allowed = True
        for event in order:
            if event == "revoke":
                allowed = False
            else:
                granted = allowed
        assert granted == (order[0]=="use")
    print("Atomic serial orders checked",2)

def prices():
    for k,q in product((F(0),F(3,10),F(1),F(2)),(F(0),F(3,10),F(4,5),F(1))):
        # Ten equally weighted update outcomes for each state of the mixed pair.
        outcomes = [F(i,10)<q for i in range(10)]
        cost = sum(k + int(not success) for success in outcomes)/30
        coverage = F(40+2*sum(outcomes),60)
        assert min(cost,F(1,3)) == min(F(1),k+1-q)/3
        assert (cost < F(1,3)) == (k<q)
        assert coverage == (2+q)/3
        if k==F(3,10) and q==F(4,5):
            print("Query cost and coverage",cost,coverage)
    print("Session endpoint",1-0.05**(1/30))

if __name__=="__main__":
    slots()
    orders()
    prices()
