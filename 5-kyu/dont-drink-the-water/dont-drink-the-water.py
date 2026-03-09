def separate_liquids(glass):
    hight = len(glass)
    if hight == 0:
        return glass
    width = len(glass[0]) if len(glass) > 0 else 0
    H = 0
    W = 0
    A = 0
    O = 0
    for i in range(hight):
        for j in range(width):
            if glass[i][j] == "H":
                H +=1
            elif glass[i][j] == "W":
                W +=1
            elif glass[i][j] == "A":
                A +=1
            elif glass[i][j] == "O":
                O +=1
    liquids = "O" * O + "A" * A + "W" * W + "H" * H
    for i in range(hight):
        for j in range(width):
            glass[i][j] = liquids[0]
            liquids = liquids[1:]
    return glass