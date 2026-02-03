def retomamaior():
    maior = 0
    for i in range(4):
        a = int(input("digite numero: "))
        if i ==0 :
            maior = a
        else:
            if a> maior:
                maior = a
    print(f"o numero maior é {maior}")
    return maior
def dobra(x):
    return x*2
n = retomamaior()
resultado = dobra(n)
print(resultado)