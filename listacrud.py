lista = [] 
while True:
   print("\n 1. Adicionar 2. Remover, 3. Atualizar, 4. Ver Lista, 5. Sair")
   a = input("digite oq vc quer:") 
   if a == "1": 
     usuarioadd = input("oq voce quer adicionar: ") 
     lista.append(usuarioadd)
     print("adicionado com sucesso") 
     print(lista)
   elif a == "2":
     usuarioremove = input("oq quer remover: ") 
     
     if usuarioremove in lista:
           lista.remove(usuarioremove)
           print("removido")
     else: 
           print("item não encontrado") 
   elif a == "3":
       indice = int(input("qual a posiçao indice que vc quer mexer ")) 
       valornovo = int(input("qual novo valor? ") )
       lista[indice] = valornovo 
       print(lista), 
   elif a == "4": 
      print("--- Lista Atual ---")
      for item in lista: 
        print(item) 
   elif a == "5":
      print("saindo")
      break