
while True:
    qtde_alunos = input('Quantos alunos tem na sala?:')
    try:
        qtde_alunos = int(qtde_alunos)
        
        if not qtde_alunos > 0:
            print('Digite um valor maior que zero')
            continue
        break
    except ValueError:
        print('Digite um número válido')

alunos = []
for i in range(qtde_alunos):
    nome = input('Digite o nome do aluno:')
    while True:
            try:
                nota1 = float(input('Nota 1: '))
                nota2 = float(input('Nota 2: '))
                break # Sai do loop das notas se as duas forem números válidos
            except ValueError:
                print("Erro: A nota deve ser um número (use ponto para decimais). Tente novamente.")
    media_aluno = (nota1 + nota2)/2
    dados_aluno = {"nome": nome,"nota 1": nota1, "nota 2": nota2, "media": media_aluno}
    alunos.append(dados_aluno)

soma_media = 0
melhor_aluno = ''
maior_media = -1

for aluno in alunos:
    soma_media += aluno["media"]
    if aluno["media"]>maior_media:
        maior_media = aluno["media"]
        melhor_aluno = aluno["nome"]
media_geral = soma_media/qtde_alunos

print("\n" + "="*30)
print("RELATÓRIO FINAL DA TURMA")
print("="*30)
print(f"Média Geral da Turma: {media_geral:.2f}")
print(f"Aluno Destaque: {melhor_aluno} (Nota: {maior_media:.2f})")

print("\nAlunos abaixo da média geral:")
encontrou_reprovado = False
for aluno in alunos:
    if aluno["media"] < media_geral:
        print(f"- {aluno['nome']}: {aluno['media']:.2f}")
        encontrou_reprovado = True

if not encontrou_reprovado:
    print("Nenhum aluno ficou abaixo da média da turma!")
print("\nAlunos abaixo da média 6:")
for aluno in alunos:
    if aluno["media"] < 6:
        print(f"- {aluno['nome']}: {aluno['media']:.2f}")
        encontrou_reprovado = True

if not encontrou_reprovado:
    print("Nenhum aluno ficou abaixo da média 6!")
