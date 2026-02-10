while True:
    peso = input('Digite seu peso em kg:')

    try:
        peso = float(peso)
        break

    except ValueError:
        print('Digite valor correto para peso')
        

while True:
    altura = input('Digite sua altura em metros (por exemplo: 1.70 ):')
    
    try:
        altura = float(altura)
        break

    except ValueError:
        print('Digite valor correto para altura')

def calcular_imc(peso,altura):
    imc = peso / (altura * altura)
    return imc
def classificar_imc(imc):
    if imc < 18.5:
        print(f'Seu IMC é de {imc} e se enquadra na classificação de "magreza"')
    elif 18.5 < imc < 24.9:
        print(f'Seu IMC é de {imc} e se enquadra na classificação de "normal"')
    elif 25 < imc < 29.9:
        print(f'Seu IMC é de {imc} e se enquadra na classificação de "sobrepeso"')
    else:
        print(f'Seu IMC é de {imc} e se enquadra na classificação de "obesidade"')

valor_mostrado = calcular_imc(peso,altura)
classificar_imc(valor_mostrado)