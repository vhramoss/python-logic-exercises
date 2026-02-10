while True:
    temperatura_celsius = input('Digite a temperatura em celsius que gostaria de saber em Fahreinheit:')
    
    
    try: 
        temperatura_celsius =float(temperatura_celsius)
        break
    except ValueError:
        print('Digite um valor válido')


def converter_celsius_fahreinheit(celsius):
    temperatura_fahreinheit = (celsius * 9)/5 + 32
    return temperatura_fahreinheit

temperatura_convertida = converter_celsius_fahreinheit(temperatura_celsius)

print(f'A temperatura convertida é de Fº{temperatura_convertida}')