cpf_enviado_pelo_usuario = input(
    'Digite o CPF para verificar se é válido: '
).replace('.', '').replace('-', '')

# Validação básica de entrada
if not cpf_enviado_pelo_usuario.isdigit():
    print('Erro: Digite apenas números no CPF.')
    exit()

if len(cpf_enviado_pelo_usuario) != 11:
    print('Erro: O CPF deve conter 11 dígitos.')
    exit()

# Verifica se é sequência (ex: 11111111111)
entrada_e_sequencial = (
    cpf_enviado_pelo_usuario ==
    cpf_enviado_pelo_usuario[0] * len(cpf_enviado_pelo_usuario)
)

if entrada_e_sequencial:
    print('Erro: Você enviou um CPF com números sequenciais.')
    exit()

nove_digitos = cpf_enviado_pelo_usuario[:9]
contador_regressivo = 10

resultado_digito_1 = 0
for digito in nove_digitos:
    resultado_digito_1 += int(digito) * contador_regressivo
    contador_regressivo -= 1

digito_1 = (resultado_digito_1 * 10) % 11
digito_1 = digito_1 if digito_1 <= 9 else 0

dez_digitos = nove_digitos + str(digito_1)
contador_regressivo_2 = 11

resultado_digito_2 = 0
for digito in dez_digitos:
    resultado_digito_2 += int(digito) * contador_regressivo_2
    contador_regressivo_2 -= 1

digito_2 = (resultado_digito_2 * 10) % 11
digito_2 = digito_2 if digito_2 <= 9 else 0

cpf_gerado_pelo_calculo = f'{nove_digitos}{digito_1}{digito_2}'

if cpf_gerado_pelo_calculo == cpf_enviado_pelo_usuario:
    print(f'{cpf_enviado_pelo_usuario} é válido')
else:
    print('CPF inválido')
