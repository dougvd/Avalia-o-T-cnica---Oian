#Questão 1 

def tabuada(numero):
    for x in range(1, 11): 
        print('{} X {} = {}'.format(numero, x, numero*x))
 
 
tabuada(7)
 
#Questão 2 

def contar_vogais(texto):
    vogais = 'aeiouAEIOU'
    return sum(1 for letra in texto if letra in vogais)
 # e como se fosse contador += 1 mas já faço tudo e no return

frase = input('digite uma frase \n')
print("Essa frase tem", contar_vogais(frase), "vogais")

#Questão 3 (Utilizado IA para auxilio)

def e_palindromo(texto):
    # Remove espaços e deixa tudo em minúsculo
    texto = texto.replace(" ", "").lower()
    # aqui ele está comparando o texto normal com o texto invertido
    if texto == texto[::-1]:
        return True
    # Caso realmente seja ele informa True
    else:
        return False


frase = input("Digite uma frase: ")
resultado = e_palindromo(frase)
print("A frase é um palíndromo?", resultado) 

#Questão 4

numeros = [12, 5, 23, 8, 17, 40, 3, 30]
lista_nova = []
for num in numeros:
    if num > 15 and num % 2 == 0:
        lista_nova.append(num)
        
print(lista_nova)

# Questão 5            

def imprimir_primos(N):
    for numero in range(2, N + 1):

        for divisor in range(2, numero):
            if numero % divisor == 0:
                break
        else:
            print(numero)


n = 20

imprimir_primos(n)