#atividade02

def calcular_imc(peso, altura):
    imc = peso / (altura * altura)
    return imc

def classificar_imc(imc):
    match imc:
        case i if i < 16.9:
            print('Muito abaixo do peso')
        case i if 17 <= i < 18.5:
            print('Abaixo do peso')
        case i if 18.5 <= i <25:
            print('Peso normal')
        case i if 25 <= i < 30:
            print('Acima do peso')
        case i if 30 <= i <35:
            print('Obesidade Grau 1')
        case i if 35 <= i < 40:
            print('Obesidade Grau 2')
        case i if i > 40:
            print('Obesidade Grau 3')

peso = float(input('Informe o peso: '))
altura = float(input('Informe a altura: '))
resultado = calcular_imc(peso, altura)
print(f'O IMC é: {resultado:.2f}')
classificar_imc(resultado)
