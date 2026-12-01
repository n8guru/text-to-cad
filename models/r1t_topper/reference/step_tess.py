"""Read a tessellated STEP (AP242 TESSELLATED_SOLID/SHELL of COMPLEX_TRIANGULATED_FACE, e.g. an Onshape
export) into {part_name: (verts Nx3 float, tris Mx3 int)}. Pure numpy/re; coordinates stay in file units.

Face record: (name, coords_list, pnmax, normals, geometric_link, pnindex, triangle_strips, triangle_fans);
strip/fan indices are 1-based point-normal indices, mapped to coordinates through pnindex."""
import re
import numpy as np

_NUM = re.compile(r"-?\d+\.?\d*(?:[eE][-+]?\d+)?")
_TOK = re.compile(r"'[^']*'|\(|\)|[^,()]+")


def _args(s):
    s = re.sub(r"\s+", "", s)
    s = s[s.index("(") + 1:-1]
    root = [[]]
    stack = [root[0]]
    for t in _TOK.findall(s):
        if t == "(":
            n = []
            stack[-1].append(n)
            stack.append(n)
        elif t == ")":
            stack.pop()
        else:
            stack[-1].append(t)
    return root[0]


def load(path):
    d = open(path, "rb").read().decode("latin1")
    d = d[d.index("DATA;"):]
    stm = {int(m.group(1)): m.group(2) for m in re.finditer(r"#(\d+)=(.*?);\n", d, re.S)}
    coords = {k: np.array(_NUM.findall(v[v.index("(("):]), float).reshape(-1, 3)
              for k, v in stm.items() if v.startswith("COORDINATES_LIST")}
    faces = {}
    for k, v in stm.items():
        if not v.startswith("COMPLEX_TRIANGULATED_FACE"):
            continue
        a = _args(v)
        P = coords[int(a[1][1:])]
        pni = [int(y) - 1 for y in a[5]]
        tris = []
        for st in a[6]:                                   # triangle strips
            i = [pni[int(y) - 1] for y in st]
            tris += [(i[j], i[j + 1], i[j + 2]) if j % 2 == 0 else (i[j + 1], i[j], i[j + 2])
                     for j in range(len(i) - 2)]
        for fa in a[7]:                                   # triangle fans
            i = [pni[int(y) - 1] for y in fa]
            tris += [(i[0], i[j], i[j + 1]) for j in range(1, len(i) - 1)]
        faces[k] = (P, np.array(tris, int))
    parts = {}
    for k, v in stm.items():
        if v.startswith(("TESSELLATED_SOLID", "TESSELLATED_SHELL")):
            a = _args(v)
            V, T, o = [], [], 0
            for r in a[1]:
                P, t = faces[int(r[1:])]
                V.append(P)
                T.append(t + o)
                o += len(P)
            parts[a[0].strip("'")] = (np.vstack(V), np.vstack(T))
    return parts
