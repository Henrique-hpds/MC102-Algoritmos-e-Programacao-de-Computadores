# Calculadora de Gauss + - * / ;

def modx(a, b):
    if a-b == 0: # a == b 
        print(0)
    else:
        for i in range(1, abs(a-b)+1): 
            if (a-b) % i == 0:
                if i == abs(a-b): # fim dos testes --> printa \n ao invés de espaço
                    print(i, end='\n')
                    break
                print(i, end=' ')
    return


entrada = input()
conta = entrada.split()

while conta[0] != "0":

    conta[1] = int(conta[1])
    conta[2] = int(conta[2])

    if conta[0] == '+':
        print(conta[1]+conta[2])
    elif conta[0] == '-':
        print(conta[1]-conta[2])
    elif conta[0] == '*':
        print(conta[1]*conta[2])
    elif conta[0] == '/':
        print(conta[1]//conta[2], conta[1] % conta[2])
    elif conta[0] == ';':
        modx(conta[1], conta[2])

    entrada = input()
    conta = entrada.split()