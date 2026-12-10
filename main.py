# Minimum Spanning Tree solver — fast exact Kruskal in pure Python 3.13 stdlib.
#
# Reads the graph from /input/<id>.in (the only file in /input) and writes the
# total weight of a minimum spanning tree, or -1 if the graph is not
# connected, to /output/<id>.out. Standard input is closed and standard
# output is not read, so this program never touches either.
#
# Weights are exact Python integers (up to 2**62 - 1 per edge, totals past
# 2**63), never floats. Loops and repeated edges are handled: a loop can
# never join a tree, and repeated edges compete on weight like any other.

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    # The harness mounts exactly one <id>.in file here; pick it by name
    # (sorted, so the choice is deterministic) rather than whatever
    # listdir happens to return first.
    in_names = sorted(n for n in names if n.endswith(".in"))
    name = in_names[0] if in_names else sorted(names)[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    # A connected graph on n vertices needs at least n - 1 edges, and a
    # single vertex with no edges is connected with total weight 0.
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        # Triples (u, v, w) start at index 2; regroup into (w, u, v) so a
        # plain tuple sort orders edges by weight.
        edges = sorted(
            zip(nums[4::3], nums[2::3], nums[3::3])
        )

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            if u == v:
                continue
            # find(u) with path halving, inlined
            ru = u
            p = parent[ru]
            while p != ru:
                parent[ru] = parent[p]
                ru = p
                p = parent[ru]
            # find(v) with path halving, inlined
            rv = v
            p = parent[rv]
            while p != rv:
                parent[rv] = parent[p]
                rv = p
                p = parent[rv]
            if ru != rv:
                # union by size
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
