from pb import cadastro , exibir_tarefas , alterar_tarefas , salvar_tarefas , remover_tarefas
from muck import criar_tarefas  

tarefas = criar_tarefas()

while True:
    print (f"opcao 1: adicionar tarefa")
    print (f"opcao 2: exibir tarefas")
    print (f"opcao 3: alterar tarefa")
    print (f"opcao 4: salvar tarefa")
    print (f"opcao 5: remover a tarefa")
    print (f"opcao 0: sair do programa")
    opcao = input("Digite a opção desejada: ")

    match opcao:
        case "1":
            cadastro(tarefas)
        case "2" :
            exibir_tarefas(tarefas)
        case "3":
            alterar_tarefas(tarefas)
        case "4":
            salvar_tarefas(tarefas)
        case "5": 
            remover_tarefas(tarefas)
        case "0" :
            print("Saindo do programa.")
            break
        
        