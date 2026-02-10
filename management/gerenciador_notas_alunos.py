notas_aluno = []
pesos = [2, 3, 5]

for i in range(3):
    while True:
        entrada = input(f'Digite a nota {i + 1} (entre 0 a 10):')

        try:
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas_aluno.append(nota)
                break
            else:
                print('Digite uma nota válida')
        except ValueError:
            print('Digite um valor válido entre 0 e 10')

print('Notas inseridas com sucesso')
while True:

    def calcular_media_final(valores,pesos):
        soma_produto = []

        for nota, peso in zip(valores, pesos):
            
            produto = nota * peso
            soma_produto.append(produto)

        soma_de_todos = sum(soma_produto)
        soma_de_pesos = sum(pesos)
        if soma_de_pesos == 0:
            return 0
        else:
            media_ponderada = soma_de_todos / soma_de_pesos
            return media_ponderada
    
    final = calcular_media_final(notas_aluno,pesos)

    if final >= 6:
        print(f'Aluno aprovado com média {final}')
    else:
        print(f'Aluno reprovado com média {final}')
    break
    

    



