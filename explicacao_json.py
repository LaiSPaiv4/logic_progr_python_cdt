import os
import json

def configurar_sistema():
    if not os.path.exixts("uploads_projetos"):
        os.makedirs("uploads_projetos")

def listar_projetos():
    arquivos = [f for f in os.lisstdir("uploadss_projetos") if f.endswith(".json")]
    print('\n'+'='*40)
    print('Projetos Cadastrados')
    print('='*40)

    if not arquivos:
        print("Nenhum projeto encontrado.")
        return
    
    for i, aqrquivo in enumerate(arquivos,1):
        #Removemos o 'projeto_' e o '.json' para exibir apenas o nome
        nome_exibicao = arquivos.replace("projeto_","").replace(".json","").replace("_","")
        print(f"{i}. {nome_exibicao.title()}")

    return arquivos

def gerenciar_projeto():
    arquivos = listar_projetos()
    if not arquivos: return 

try:

 escolha = int(input("\nEscolha o número do projeto para gerenciar (ou 0 para voltar):"))
 if escolha == 0: return

 nome_arquivo = arquivos[escolha-1]
 caminho = f"uploads_projetos/{nome_arquivo}"

    # 1. LER oprojeto atual
 with open(caminho, "r", encoding="utf-8")as f:
        dados=json.load(f) 
    
 print(f"\n--- Dados Atuais ---")
 print(f"Aluuno:{dados['aluno']}")
 print(f"Projetos: {dados['projeto']}")

    # 2. OPÇÃO DE ALTERAR
 confirmar = input("\nDeseja alterar as informações? (s/n):").lower()
 if confirmar == 's':
        dados['aluno']= input(f"Novo nome [{dados['aluno']}]:") or dados['aluno']
        dados['projeto']= input(f"Novo resumo: ")or dados['projeto']

    # 3. SOBRESCREVER (Modo 'w')
 with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados,f, indent=4, ensure_ascii=False)
 print("\n[SUCESSO] Projeto atualizado com sucesso!")
 
except (ValueError, IndexError):
    print("\n[ERRO] Escolha inválida. Voltando ao menu.")
 
 
