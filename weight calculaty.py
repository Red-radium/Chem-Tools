def getSodiumHydroxide(c,v):
    M = 22.99 + 15.999 + 1.008
    n = c * v
    m = n * M
    return m

def getSodiumAcetate(c,v):
    M = 22.99 + 12.011 * 2 + 15.999 * 2 + 1.008 * 3
    n = c * v
    m = n * M
    return m

def getAceticAcid(c,v):
    M = 12.011 *2 + 15.999 * 2 + 1.008 * 4
    n = c * v
    m = n * M
    return m

result = getSodiumHydroxide(0.2,0.05)
print(result)