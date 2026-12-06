cidades = [['Palmas', 34], 

           ['Gurupi', 31], 

           ['Araguaína', 36], 

           ['Porto Nacional', 33], 

           ['Paraíso', 30]] 

linha=0

soma=0
temp_acima_media=[]

while linha < len(cidades):
    print(f'{cidades[linha][0]} registrou {cidades[linha][1]} graus')
    soma=cidades[linha][1]+soma

    linha=linha+1

media=soma/len(cidades)
print('media:',media)
linha=0
while linha < len(cidades):
    if cidades[linha][1] > media:
        temp_acima_media.append(cidades[linha][0])
    linha=linha+1
print(f'Cidades com temp acima da média: {temp_acima_media}')
