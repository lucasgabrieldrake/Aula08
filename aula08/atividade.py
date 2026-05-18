#atividade

def calcular_desconto(x):
    d = x * 0.16
    t = x - d
    return d, t

valor = float(input('Informe o valor: '))

if valor > 250:
    desconto, total = calcular_desconto(valor)
    print(f'\nValor da compra R${valor:.2f}')
    print(f'\nValor do desconto R${desconto:.2f}')
    print(f'\nTotal a pagar R${total:.2f}')

else:
    print(f'\nValor da compra R${valor:.2f}')
    print('Sem desconto')