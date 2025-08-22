import datetime;
from muck import *

# Paleta de cores para mensagens
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"

'''função para exibir tarefas'''

def exibir_tarefas(tarefas):
    if not tarefas:
        print(RED + "Nenhuma tarefa cadastrada." + RESET)
    else:
        for conta in tarefas:
            print(f"ID: {conta[0]}, Descrição: {conta[1]}, Data de Conclusão: {conta[2]}, Status: {conta[3]}, Prazo: {conta[4]}")

'''função para cadastrar tarefas'''

def cadastro(tarefas):
    id = int(input("adicione o ID: "))
    descricao = input("adicione a descrição da tarefa: ")

    data_str = input("adicione a data de conclusão (dd/mm/yyyy): ")
    data = datetime.datetime.strptime(data_str, "%d/%m/%Y").date() 

    status = input("adicione o status da tarefa: ")

    prazo_str = input("adicione o prazo da tarefa (dd/mm/yyyy): ")
    prazo = datetime.datetime.strptime(prazo_str, "%d/%m/%Y").date()

    conta = [id , descricao, data, status, prazo]
    tarefas.append(conta)
    print(GREEN + "Tarefa adicionada com sucesso!" + RESET)
    return tarefas

'''função para alterar tarefas'''

def alterar_tarefas(tarefas):
    
    if not tarefas:
        print("Nenhuma tarefa cadastrada para alterar.")
        return
    
    id_alterar = int(input("Digite o ID da tarefa que deseja alterar: "))
    
    for conta in tarefas:
        if conta[0] == id_alterar:
            nova_descricao = input("Digite a nova descrição da tarefa: ")
            conta[1] = nova_descricao
            print(GREEN + "Tarefa alterada com sucesso!" + RESET)
            return
   
    print(RED + "Tarefa com o ID especificado não encontrada." + RESET)

'''função para salvar tarefas'''

'''nao consegui fazer a função salvar tarefas, mas fiz uma tentativa de salvar a tarefa com o id especificado'''
def salvar_tarefas(tarefas):
    if not tarefas:
        print(RED + "Nenhuma tarefa para salvar." + RESET)
        return
    
    id_arquivo = int(input("Digite o id que queira salvar: "))
   
    for conta in tarefas:
        if conta[0] == id_arquivo:
            conta = GREEN + f"Tarefa salva: ID: {conta[0]}, Descrição: {conta[1]}, Data de Conclusão: {conta[2]}, Status: {conta[3]}, Prazo: {conta[4]}" + RESET
            print(conta)
            return
        print(RED + "Tarefa com o ID especificado não encontrada." + RESET)


    '''função para remover tarefas'''    

def remover_tarefas(tarefas):
    if not tarefas:
        print(RED + "Nenhuma tarefa cadastrada para remover." + RESET)
        return
    
    id_remover = int(input("Digite o ID da tarefa que deseja remover: "))

    for conta in tarefas:
        if conta[0] == id_remover:
            tarefas.remove(conta)
            print(GREEN + "Tarefa removida com sucesso!" + RESET)
            return
    print(RED + "Tarefa com o ID especificado não encontrada." + RESET)