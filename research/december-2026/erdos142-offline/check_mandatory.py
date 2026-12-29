"""Exact coefficient checks for adding labelled copies of progressions."""


def check(n, k, copies):
    edges = [sum(1 << (x+i*d) for i in range(k))
             for d in range(1, n) for x in range(n-(k-1)*d)] * copies
    size = len(edges)
    profile = [0]*(size+1)
    losses = [0]*size
    # Coefficients in p^j (1-p)^(size-j), before dividing by copies.
    union = [0]*(size+1)
    common = [0]*(size+1)
    all_core = [0]*(size+1)
    states = []
    for mask in range(1 << size):
        scores = [copies*y.bit_count()-sum((mask >> j) & 1
                  for j,e in enumerate(edges) if y & e == e)
                  for y in range(1 << n)]
        best = max(scores)
        possible = 0
        core = (1 << n)-1
        for y,v in enumerate(scores):
            if v == best:
                core &= y
                possible |= sum(1 << j for j,e in enumerate(edges) if y & e == e)
        j = mask.bit_count()
        contained = sum(1 << i for i,e in enumerate(edges) if core & e == e)
        union[j] += (mask & possible).bit_count()
        common[j] += (mask & contained).bit_count()
        all_core[j] += contained.bit_count()
        states.append((best,core,possible))
        profile[mask.bit_count()] += best
    for mask,(value, core, possible) in enumerate(states):
        for j,e in enumerate(edges):
            if mask >> j & 1:
                continue
            loss = value - states[mask | (1 << j)][0]
            assert loss == int(core & e == e)
            assert loss == ((states[mask | (1 << j)][2] >> j) & 1)
            losses[mask.bit_count()] += loss
    for j in range(size):
        assert losses[j] == (size-j)*profile[j] - (j+1)*profile[j+1]
    # (1-p) U = p E[e(K)-t(K)]. Elevate U by p+(1-p).
    for j in range(size+1):
        assert common[j] <= union[j]
        assert union[j] == (losses[j-1] if j else 0)
        assert union[j] + (union[j-1] if j else 0) == (
            all_core[j-1] + union[j-1] - common[j-1] if j else 0)
    print(n,k,copies,len(states),size*2**(size-1),sum(losses))


if __name__ == '__main__':
    for case in [(5,3,2),(6,3,2),(7,4,2),(8,5,2),(5,3,3)]:
        check(*case)
