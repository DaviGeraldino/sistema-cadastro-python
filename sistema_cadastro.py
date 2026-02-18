#Projeto de cadastro de pessoas
#   Este é um projeto acadêmico com o intuito de testar um sistema simples de cadastro. 
# O programa consiste em fazer o cadastro de nome e idade de pessoas, podendo tambem excluir e listar as pessoas cadastradas
import json
import os

PASTA_ATUAL = os.path.dirname(__file__)
ARQUIVO = os.path.join(PASTA_ATUAL, "cadastros.json")

#FUNÇÃO PARA LIMPAR A TELA
def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear") #se for windows == cls, se for linux == clear


#FUNÇÃO PARA CARREGAR OS CADASTROS NO ARQUIVO
def carregar_dados():
    try:
        with open(ARQUIVO, "r") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


#FUNÇÃO PARA SALVAR OS CADASTROS NO ARQUIVO
def salvar_cadastro(lista_cadastro):
    with open(ARQUIVO, "w") as arquivo:
        json.dump(lista_cadastro, arquivo, indent=4)


#FUNÇÃO DE CADASTRO:
#FUNÇÃO DE CADASTRO:
def cadastrar_pessoa(lista_cadastro): #essa função serve para fazer o cadastro de pessoas 
    while True:
        # validação de nome
        while True:
            nome = input("digite o nome: ").strip()
            if nome == "":
                print("O nome não pode estar vazio.")
            else:
                break

        # validação de idade
        while True:
            try:
                idade = int(input("digite a idade: "))
                if idade < 0:
                    print("A idade não pode ser negativa.")
                else:
                    break
            except ValueError:
                print("Digite apenas números para a idade.")

        dicionario_cadastro = {"nome": nome,    # esse dicionario serve para "criar" um novo usuario, logo apos isso ele adiciona o novo usuario a de cadastros
                               "idade": idade}
        
        lista_cadastro.append(dicionario_cadastro) # adicionando os novos usuarios a lista
        salvar_cadastro(lista_cadastro) # salvando os cadastros no arquivo

        print("pessoa cadastrada")
        continuar = input("deseja cadastrar mais uma pessoa? s/n: ").lower() # segurança para parar de cadastrar
        if continuar == "n":
            break 

    return lista_cadastro



#FUNÇÃO DE LISTAR CADASTROS 
def listar_pessoa(lista_cadastro): # essa função serce para listar as pessoas cadastradas 
    if len(lista_cadastro) == 0:
        print("Não há cadastros") # avisa se não houver cadastros feitos
        input("pressione ENTER para continuar :"  )
    else:
        for pessoa in lista_cadastro:    # parte para imprimir a lista de pessoas cadastradas
            print(f"Nome: {pessoa['nome']} - Idade: {pessoa['idade']}")
        input("pressione ENTER para continuar: ")


#FUNÇÃO DE EXCLUIR CADASTRO
def excluir_cadastro(lista_cadastro): # essa função serve para excluir um cadastro já existente 

    if len(lista_cadastro) == 0: # Proteção para caso não haja cadastros
        print("Não há cadastros para excluir")
        return lista_cadastro
    
    print("Cadastros Disponiveis: ") #parte da função que lista os cadastros junto com os indices 
    for i, pessoa in enumerate(lista_cadastro):    
        print(f" {i} Nome: {pessoa['nome']} - Idade: {pessoa['idade']}")

    try:        # esse try é uma proteção caso de erro 

        cadastro = int(input("""
qual o indice  do cadastro que você quer remover? o indice começa de 0,1,2,3... 				  
"""))  
        if 0 <= cadastro < len(lista_cadastro): # essa parte do programa apaga o cadastro localizado no indice que a pessoa indicou 
            lista_cadastro.pop(cadastro)
            salvar_cadastro(lista_cadastro)
            print("cadastro removido")

        else:							# caso o indice não exista
            print("índice invalido")

    except ValueError:          # condição caso o usuário não digite um numero 
        print("Digite apenas números")
        input("Aperte ENTER para sair: ") 
    input("pressione ENTER para continuar: ")
    return lista_cadastro


#MENU DO PROGRAMA
#FUNÇÃO PRINCIPAL DO PROGRAMA
def main():
    lista_cadastro = carregar_dados() #Usando essa funcao ele carrega os cadastros no arquivo quando  iniciamos o programa

    while True:   	# esse é o menu de seleção de funções do programa
        limpar_tela()
        try:
            menu = int(input("""
				  
o que você deseja fazer?

1 - cadastar pessoas
2 - listar as pessoas cadastradas			
3 - excluir uma pessoa
4 - sair

:  """))
            
        except ValueError: # -Proteção para a pessoa digitar apenas numeros 
            print("Digite apenas números: ")
            input("Pressione ENTER para continuar...")
            continue

        if menu == 1:				# Toda essa parte te direciona para uma função específica de acordo com o número que você digitar
            print("""
indo para o cadastro:
 """)
            lista_cadastro = cadastrar_pessoa(lista_cadastro)

        elif menu == 2:
            print("""
listando pessoas: 
""")
            listar_pessoa(lista_cadastro)
        
        elif menu == 3:
            print("""
indo para excluir cadastro: 
""")
            lista_cadastro = excluir_cadastro(lista_cadastro)

        elif menu == 4:
            print("saindo")
            break


#PONTO DE ENTRADA DO PROGRAMA
if __name__ == "__main__":
    main()
