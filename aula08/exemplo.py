def calcula_bonus(x):
    b = x * 0.10
    t = x + b
   # print(bonus)
   # print(total)
    return b, t
    #pass #Passe direto - anula a função enquanto fica o uso

n = float(input('Informe uma venda: '))

if n > 12000:
    # bônus
    bonus, total = calcula_bonus(n)
    print(f'\nValor da Venda R${n:.2f}')
    print(f'\nValor do Bônus R${bonus:.2f}')
    print(f'\nTotal com Bônus R${total:.2f}')

else:
    print(f'\nValor da Venda R${n:.2f}')
    print('Sem Bônus')

