for xod in range(100, 334):
    mat = xod * 3

    s1 = str(xod)
    s2 = str(mat)

    if len(s2) != 3:
        continue

    h, o, d = s1
    m, a, t = s2

    if len({h, o, d, m, a, t}) == 6:
        print(f"{xod}+{xod}+{xod}={mat}")