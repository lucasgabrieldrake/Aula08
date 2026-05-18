# atividade01

def calcular_multa(x):
    e = x - 100
    m = e * 4
    return e, m

valor = float(input('Informe o quilo: '))

if valor > 100:
    excesso, multa = calcular_multa(valor)
    print(f'\nQuantidade de Quilos: KG{valor:.2f}')
    print(f'\nExcesso do peso: KG{excesso:.2f}')
    print(f'\nValor da Multa: R${multa}')

else:
    print(f'Valor de Quilos: KG{valor}')
    print('Sem excesso de peso')
