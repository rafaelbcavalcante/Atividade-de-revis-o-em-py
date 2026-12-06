Estoque=[]
qt_menor_5=[]
valor=0
cont=0
nome=input('Nome do produto:')
while nome != "0":
    produto=[]
    preco=int(input('Preço:'))
    quantidade=int(input('Quantidade:'))
    valor=valor+ (preco*quantidade)
    produto.append(nome)
    produto.append(preco)
    produto.append(quantidade)
    Estoque.append(produto)
    if quantidade < 5:
        qt_menor_5.append(nome)
    nome=input('Nome do produto:')
    cont=cont+1
print(Estoque)

if len(qt_menor_5) > 0:
    print(f'prdotuo em falta {qt_menor_5}')
    
else: 
    print('Nenhum produto faltando')
print(f'valor: {valor}')