from fileinput import close
from interface import*
from arquive import*

arq = 'io.txt'
if leiaArquivo(arq):
    print('Arquivo encontrado')
else:
    print(f'Arquivo inexistente.')
    criarArquivo(arq)

while True:
    res = menu(['Ver pessoas cadastradas', 'Cadastrar nova Pessoa', 'Sair do Sistema'])
    if res == 1:
        titulo('Opção 1')
        mostrarArquivo(arq)
    elif res == 2:
        titulo('Opção 2')
        nome = str(input('Nome: '))
        idade = leiaInt("Idade: ")
        cadastrar(arq,nome,idade)
    elif res == 3:
        print('Saindo do Sistema... Até logo!')
        break
    else:
        print('ERRO! Digite uma opção válida')