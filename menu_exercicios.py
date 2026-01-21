import random
import math


def formatarData(dia, mes, ano):
    if dia < 10:
        dia = "0" + str(dia)
    else:
        dia = str(dia)


    if mes < 10:
        mes = "0" + str(mes)
    else:
        mes = str(mes)


    if ano < 10:          # Ex: 5 → 2005
        ano = "200" + str(ano)
    elif ano < 100:       # Ex: 25 → 2025 | 78 → 1978
        if ano <= 25:
            ano = 2000 + ano
        else:
            ano = 1900 + ano
        ano = str(ano)
    elif ano < 1000:      # Ex: 876 → 2876 (só pra completar)
        ano = "2" + str(ano)
    else:
        ano = str(ano)


    return dia + "/" + mes + "/" + ano






def q1():
    dia = int(input("Dia: "))
    mes = int(input("Mês: "))
    ano = int(input("Ano (2 ou 4 dígitos): "))


    if dia < 1 or dia > 31 or mes < 1 or mes > 12:
        print("Data inválida!")
    else:
        print("Data formatada:", formatarData(dia, mes, ano))


    print("--------------------------------------------------------------")




def q2():
    r = float(input('Digite o raio: '))
    pi = 3.14
    a = pi * (r ** 2)
    print(f'A área da circunferência é: {a}')
    print('--------------------------------------------------------------')




def q3():
    f = float(input('Digite a temperatura em Fahrenheit: '))
    c = (f - 32) * (5 / 9)
    print(f'A temperatura em Celsius é: {c}°C')
    print('--------------------------------------------------------------')




def q4():
    co = float(input('Digite o cateto oposto: '))
    ca = float(input('Digite o cateto adjacente: '))
    h = ((co ** 2) + (ca ** 2)) ** 0.5
    print(f'A hipotenusa é: {h}')
    print('--------------------------------------------------------------')




def q5():
    a = float(input('Valor de a: '))
    b = float(input('Valor de b: '))
    c = float(input('Valor de c: '))


    delta = b ** 2 - 4 * a * c


    if delta < 0:
        print('Delta negativo: não possui raízes reais.')
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)


        if delta == 0:
            print(f'Apenas uma raiz real: {x1}')
        else:
            print(f'Duas raízes reais: x1 = {x1}, x2 = {x2}')
    print('--------------------------------------------------------------')




def q6():
    palavra = input('Digite a palavra: ')
    letra = input(f"Digite a letra para contar em '{palavra}': ")


    palavra = palavra.lower()
    letra = letra.lower()


    cont = palavra.count(letra)


    print(f"A letra '{letra}' aparece {cont} vez(es).")
    print('--------------------------------------------------------------')




def q7():
    p1 = input('Digite a primeira palavra: ').lower()
    p2 = input('Digite a segunda palavra: ').lower()


    if p2 in p1:
        print('A segunda palavra está dentro da primeira.')
    else:
        print('A segunda palavra NÃO está dentro da primeira.')
    print('--------------------------------------------------------------')




def q8(tam, minimo, maximo):
    vetor = [random.randint(minimo, maximo) for _ in range(tam)]
    return vetor




def q9(vetor):
    return max(vetor)




def q10(vetor):
    return sum(vetor) / len(vetor)




def q11(vetor):
    for i in range(len(vetor)-1):
        for j in range(i+1, len(vetor)):
            if vetor[i] > vetor[j]:
                vetor[i], vetor[j] = vetor[j], vetor[i]
    return vetor




def q12(vetor):
    for i in range(len(vetor)-1):
        for j in range(i+1, len(vetor)):
            if vetor[i] < vetor[j]:
                vetor[i], vetor[j] = vetor[j], vetor[i]
    return vetor




def q13(vetor):
    vetor1 = []
    for v in vetor:
        if v not in vetor1:
            vetor1.append(v)
    return vetor1



def q14(nL, nC, minimo, maximo):
    return [[random.randint(minimo, maximo) for _ in range(nC)] for _ in range(nL)]



def q15(mat):
    soma = 0
    cont = 0
    for linha in mat:
        for valor in linha:
            soma += valor
            cont += 1
    return soma / cont



def q16(mat):
    maior = mat[0][0]
    for linha in mat:
        for valor in linha:
            if valor > maior:
                maior = valor
    return maior



def q17(mat):
    soma = 0
    cont = 0
    for linha in mat:
        for valor in linha:
            soma += valor
            cont += 1


    media = soma / cont


    acima = []
    abaixo = []


    for linha in mat:
        for valor in linha:
            if valor > media:
                acima.append(valor)
            elif valor < media:
                abaixo.append(valor)


    print('Valores abaixo da média:', abaixo)
    print('Valores acima da média:', acima)
    print('--------------------------------------------------------------')




def q18(mat):
    dgP = 0
    dgS = 0
    n = len(mat)


    for i in range(n):
        dgP += mat[i][i]
        dgS += mat[i][n - 1 - i]


    print('Diagonal principal:', dgP)
    print('Diagonal secundária:', dgS)
    print('--------------------------------------------------------------')




vetor = []  # armazenar último vetor criado
matriz = [] # armazenar última matriz criada


while True:
    print('Bem-vindo ao menu! ')
    print('Escolha uma opção ou digite 0 para sair.')
    print(' 1  - Data')
    print(' 2  - Área da circunferência')
    print(' 3  - Converter Fahrenheit para Celsius')
    print(' 4  - Cálculo da hipotenusa')
    print(' 5  - Equação de segundo grau')
    print(' 6  - Quantas vezes uma letra se repete')
    print(' 7  - Uma palavra está dentro da outra?')
    print(' 8  - Gerar vetor aleatório')
    print(' 9  - Maior elemento do vetor')
    print(' 10 - Média do vetor')
    print(' 11 - Ordenar vetor crescente')
    print(' 12 - Ordenar vetor decrescente')
    print(' 13 - Remover repetições do vetor')
    print(' 14 - Gerar matriz aleatória')
    print(' 15 - Média da matriz')
    print(' 16 - Maior valor da matriz')
    print(' 17 - Valores acima/abaixo da média')
    print(' 18 - Diagonais da matriz')
    print(' 0  - Sair')
    print('--------------------------------------------------------------')


    num = int(input('Número escolhido: '))


    if num < 0:
        print("Erro: número negativo! Tente novamente.\n")
        continue


    if num == 0:
        print('Programa encerrado.\nTchau!')
        break


    #questões
    if num == 1: q1()
    elif num == 2: q2()
    elif num == 3: q3()
    elif num == 4: q4()
    elif num == 5: q5()
    elif num == 6: q6()
    elif num == 7: q7()


    elif num == 8:
        tam = int(input('Tamanho do vetor: '))
        minimo = int(input('Valor mínimo: '))
        maximo = int(input('Valor máximo: '))
        vetor = q8(tam, minimo, maximo)
        print('Vetor gerado:', vetor)
        print('--------------------------------------------------------------')


    elif num == 9:
        if vetor:
            print('Maior elemento:', q9(vetor))
        else:
            print('Nenhum vetor gerado ainda!')
        print('--------------------------------------------------------------')


    elif num == 10:
        if vetor:
            print('Média do vetor:', q10(vetor))
        else:
            print('Nenhum vetor gerado ainda!')
        print('--------------------------------------------------------------')


    elif num == 11:
        if vetor:
            print('Vetor ordenado (crescente):', q11(vetor))
        else:
            print('Nenhum vetor gerado ainda!')
        print('--------------------------------------------------------------')


    elif num == 12:
        if vetor:
            print('Vetor ordenado (decrescente):', q12(vetor))
        else:
            print('Nenhum vetor gerado ainda!')
        print('--------------------------------------------------------------')


    elif num == 13:
        if vetor:
            print('Vetor sem repetições:', q13(vetor))
        else:
            print('Nenhum vetor gerado ainda!')
        print('--------------------------------------------------------------')


    elif num == 14:
        nL = int(input('Número de linhas: '))
        nC = int(input('Número de colunas: '))
        minimo = int(input('Valor mínimo: '))
        maximo = int(input('Valor máximo: '))
        matriz = q14(nL, nC, minimo, maximo)
        print('Matriz gerada:')
        for linha in matriz:
            print(linha)
        print('--------------------------------------------------------------')


    elif num == 15:
        if matriz:
            print('Média da matriz:', q15(matriz))
        else:
            print('Nenhuma matriz gerada ainda!')
        print('--------------------------------------------------------------')


    elif num == 16:
        if matriz:
            print('Maior valor da matriz:', q16(matriz))
        else:
            print('Nenhuma matriz gerada ainda!')
        print('--------------------------------------------------------------')


    elif num == 17:
        if matriz:
            q17(matriz)
        else:
            print('Nenhuma matriz gerada ainda!')
            print('--------------------------------------------------------------')


    elif num == 18:
        if matriz:
            q18(matriz)
        else:
            print('Nenhuma matriz gerada ainda!')
            print('--------------------------------------------------------------')
