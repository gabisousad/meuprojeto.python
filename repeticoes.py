"""Criar menu simples com opções
"""
usuario = 0 
soma = 0
while usuario != 4:
      usuario = int(input("digite uma opcao \n"
       "1-calcular media dos alunos \n"
      "2-saber nota aluno 01 \n"
      "3-descobrir maior nota da sala \n"
       "4-sair \n"))
      if usuario == 1:
        nota_usuario = []
        qtdnota =int(input("quantas notas deseja add: "))
        soma = 0
        for a in range(qtdnota):
          a= float(input("digite nota: "))
          nota_usuario.append(a)
          soma += a
        div = soma/qtdnota
        print("a média é ", div)
      elif usuario ==2:
        print(nota_usuario[0])
      elif usuario == 3:
         if len(nota_usuario) == 0:
            print("não tem nota adicionada, adicione!")
         else:
            print(max(nota_usuario))
      elif usuario == 4:
         break
         




      
