P = 0.5
F = 2.5
def Pop(n):
    if n == 1:
        return P
    return F*Pop(n-1)*(1-Pop(n-1))
for x in range(1,21):
    print(Pop(x))
