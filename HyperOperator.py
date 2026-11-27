#自然数乗のみ受け入れる。エラーコードは0
def Exponentiation(base, power):
    if type(power) != int:
        return 0
    if power < 0:
        return 0

    #2の3乗なら、1に2を3回かける
    ans = 1
    for i in range(power):
        ans = ans * base

    return ans

def Tetration(base, height):
    if type(height) != int:
        return 0
    if height < 0:
        return 0

    power = base
    for i in range(height-1):
        power = Exponentiation(base, power)
    ans = power
    return ans

def Pentation(base, height):
    if type(height) != int:
        return 0
    if height < 0:
        return 0

    power = base
    for i in range(height-1):
        power = Tetration(base, power)
    ans = power
    return ans

base = int(input())
power = int(input())

ans = Pentation(base, power)
print(ans)