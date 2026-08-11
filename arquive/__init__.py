from time import sleep
def leiaArquivo(msg):
    sleep(1)
    try:
        a =  open(msg, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivo(msg):
    sleep(1)
    try:
        a = open(msg,"wt+")
    except:
        print('Houve um erro ao criar o arquivo')
    else:
        print('Arquivo criado com sucesso')
    finally:
        a.close()

def mostrarArquivo(msg):
    sleep(1)
    try:
        a = open(msg,'rt')
    except:
        print('Houve erro')
    else:
        print(a.read())
    finally:
        a.close()

def cadastrar(arquivo,nome='desconhecido',idade=0):
    from interface import leiaInt
    sleep(1)
    try:
        a = open(arquivo,'at')
    except:
        print('Houve um erro')
    else:
        a.write(f'{nome:30}{idade:>5} anos\n')