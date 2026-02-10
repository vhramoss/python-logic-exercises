lista_romana = {
    'i': 1,
    'v': 5,
    'x': 10,
    'l': 50,
    'c': 100,
    'd': 500,
    'm': 1000
}

def romano_para_decimal(valor_romano):
    valor_romano = valor_romano.lower()
    resultado = 0
    valor_anterior = 0 
    
    for letra in reversed(valor_romano):
        valor_atual = lista_romana.get(letra, 0)
        
        if valor_atual == 0:
            return f"Erro: Caractere inválido '{letra.upper()}' no algarismo romano."
        
        if valor_atual < valor_anterior:
            resultado -= valor_atual
        else:
            resultado += valor_atual
            
        valor_anterior = valor_atual

    return resultado

def somar():
    print("--- Conversor de Algarismos Romanos para Decimal ---")
    
    while True:
        valor_romano = input('Digite o algarismo romano (ex: MCMLXXXIV): ').strip()
        if valor_romano:
            break
        print("A entrada não pode ser vazia. Tente novamente.")

    decimal = romano_para_decimal(valor_romano)
    
    if isinstance(decimal, str) and decimal.startswith("Erro:"):
        print(decimal)
    else:
        print(f"\nO algarismo romano **{valor_romano.upper()}** equivale a **{decimal}**.")

somar()