cont=0
listaAlunos=[]
while cont < 4:
    lista=[]
    nome=input('Digite o nome do aluno:')
    nota1=int(input('Digite a nota 1:'))
    nota2=int(input('Digite a nota 2:'))
    lista.append(nome)
    lista.append(nota1)
    lista.append(nota2)
    listaAlunos.append(lista)
    cont=cont+1
print(listaAlunos)

linha=0
acima_media=0

while linha < len(listaAlunos):
    media=0
    soma=0
    soma=listaAlunos[linha][1]+listaAlunos[linha][2]
    media=soma/2
    listaAlunos[linha].append(media)
    linha=linha+1
    if media >6:
        acima_media=acima_media+1
print(listaAlunos)
print(f'Alunos acima da media: {acima_media}')