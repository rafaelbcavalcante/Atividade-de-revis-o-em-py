contatos = [['Ana', '63 99911-2233'], 

            ['Beto', '63 98822-4455'], 

            ['Carla', '63 99133-6677']]
linha=0
posicao=0
encontrado= False
contato=input('contato:')
while linha < len(contatos):
    if contato in contatos[linha]:
        posicao=linha
        encontrado=True 

    linha=linha+1

if encontrado == False:
    print('nao encontrado')
else:
    telefone=input('telefone:')
    contatos[posicao][1]=telefone

novo_nome=input('contato:')
linha=0
posicao=0
encontrado= False
while linha < len(contatos):
    if novo_nome in contatos[linha]:
        posicao=linha
        encontrado=True

    linha=linha+1
novo_contato=[]
if encontrado == False:
    novo_telefone=input('Telefone:')
    novo_contato.append(novo_nome)
    novo_contato.append(novo_telefone)
    contatos.append(novo_contato)
else:
    print('contato já existente')

linha=0
while linha < len(contatos):
    print(f'{contatos[linha]}')
    linha=linha+1
    