while True:
    valor_compra = input('Digite o valor da sua compra:')


    try:
        valor_compra = float(valor_compra)
        break
    except ValueError:
        print("Digite um valor válido")

while True:
    validador_cliente = input('Já é cliente? [S]im [N]ão:').lower()

    if validador_cliente in ['s','n']:
        break
    else:
        print('Digite seu status novamente com [S]im ou [N]ão:')


if validador_cliente == 's':
    if valor_compra > 200:
       valor_porcentual = valor_compra * 0.80
       print(f'O valor com desconto de 20% aplicado é de R${valor_porcentual}')
    else:
        valor_porcentual = valor_compra * 0.90
        print(f'O valor com desconto de 10% aplicado é de R${valor_porcentual}')
else:
    if valor_compra > 300:
        valor_porcentual = valor_compra * 0.95
        print(f'O valor com desconto de 5% aplicado é de R${valor_porcentual}')
    else:
        valor_porcentual = valor_compra
        print(f'O valor de R${valor_porcentual} não possui desconto para não clientes')