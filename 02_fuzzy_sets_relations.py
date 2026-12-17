# Practical 2: Operations on fuzzy sets and fuzzy relations


def union(A, B):
    return {x: max(A[x], B[x]) for x in A}


def intersection(A, B):
    return {x: min(A[x], B[x]) for x in A}


def complement(A):
    return {x: round(1 - A[x], 2) for x in A}


def difference(A, B):
    # A - B = A AND (NOT B)
    return {x: round(min(A[x], 1 - B[x]), 2) for x in A}


def cartesian_product(A, B):
    # R(a, b) = min(A(a), B(b))
    return [[min(a, b) for b in B.values()] for a in A.values()]


def max_min_composition(R, S):
    # T(i, k) = max over j of min(R(i, j), S(j, k))
    T = []
    for i in range(len(R)):
        row = []
        for k in range(len(S[0])):
            row.append(max(min(R[i][j], S[j][k]) for j in range(len(S))))
        T.append(row)
    return T


def show_set(name, s):
    print(f"{name:<8} = " + " + ".join(f"{m}/{x}" for x, m in s.items()))


def show_relation(name, R):
    print(f"{name}:")
    for row in R:
        print("   ", "  ".join(f"{v:.1f}" for v in row))


print("Name: Balkrishan Singh")
print("URN: 2302492\n")

A = {"x1": 0.4, "x2": 0.5, "x3": 0.7}
B = {"x1": 0.7, "x2": 0.3, "x3": 0.6}
C = {"z1": 0.2, "z2": 0.9}

print("Fuzzy Sets:")
show_set("A", A)
show_set("B", B)
show_set("C", C)

print("\nFuzzy Set Operations:")
show_set("A u B", union(A, B))
show_set("A n B", intersection(A, B))
show_set("A'", complement(A))
show_set("B'", complement(B))
show_set("A - B", difference(A, B))

print("\nFuzzy Relations (Cartesian Product):")
R = cartesian_product(A, B)
S = cartesian_product(B, C)
show_relation("R = A x B", R)
show_relation("S = B x C", S)

print("\nMax-Min Composition:")
show_relation("T = R o S", max_min_composition(R, S))
