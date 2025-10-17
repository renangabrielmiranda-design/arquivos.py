with open (" meu_diario .txt ", "w") as diario :
    diario . write ("Hoje , 03 de outubro de 2025 , comecei meu diariodigital .\n")

print (" Arquivo ’meu_diario .txt ’ criado com sucesso !")

 try:
     with open (" meu_diario .txt ", "r") as diario :
 
        conteudo = diario . read ()
   
        print (" --- Conteudo do Diario ---")
        print ( conteudo )
 except FileNotFoundError :
     print ("O arquivo ’meu_diario .txt ’ ainda nao existe . Rode o exercicio 1 primeiro .")
 
with open (" meu_diario .txt ", "a") as diario :
 diario . write (" Estou aprendendo a manipular arquivos e e muito util.\n")

 print (" Novo pensamento adicionado ao diario !")