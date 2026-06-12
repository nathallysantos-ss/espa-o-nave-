#definir as variaveis
combustivel = 100
tripulantes = []

#definir função

def viajar():
    #aqui vamos gastar combustivel
    global combustivel #avisa a funçao que vamos modificar um variavel externa
    if(len(tripulantes)==0):
        print("nao ha tripulantes. a dicione!")

    else:
      print("voce esta sem combustivel suficiente. abasteça!")
    travarMenu()   


def abastecer():
   global combustivel
   combustivel = 100 
   print("tanque cheio!")
   travarMenu()

def status_nave():
   #mostrar a quantidade de combustivel e os trupulantes 
   print("------------------STATUS_NAVE----------------")
   print(f"temos {combustivel} de combustivel")
   print(f"os tripulantes sao: {tripulantes}")
   print("---------------------------------------------\n")
   travarMenu()

def registrarTripulante():
      #essa funçao pergunta o nome do tripulantes e adciona na lista de tripulantes 
      novoTripulantes = input("qual o nome do novo tripulantes?:  ") #pergunta quem 
      tripulantes.append(novoTripulantes)#inserimos o fulaninho
      print("tripulante inserido com sucesso!")
      travarMenu()

      #crie uma funçao que tire o ultimo tripulante
def removerTripulantes():
   global tripulantes

   if len(tripulantes) == 0:
      print("\n nao ha tripulantes na nave!")

   else:
      tripulantes.pop()
      print(f"\n os tripulantes restantes sao: {tripulantes}")
   travarMenu()    

  ##crie uma funçao para pausar o codigo entre as interaçoes do ususario
def travarMenu():
      #
      input("\n pressione <ENTER> pars continuar...")   






#criar um menu

while True: #esse loop roda para sempre!
   print("bem vindo ao menu interativo da nave. por favor selecione uma apçao:")
   print("\n1- mostrar status da nave | 2- viajar | 3- abastecer | 4- novo tripulante | 5- sair")
   opçao = input("escolher:  ")
   if (opçao == "1"):
      status_nave()
   elif (opçao == "2"):
      viajar()
   elif (opçao == "3"):
      abastecer()
   elif (opçao == "4"):
      registrarTripulante()
   elif (opçao == "5"):      
      print("viagem encerrada!")
      break
   




   




# status_nave()
# registrarTripulante()
# status_nave()


# status_nave()
# viajar()
# viajar()
# status_nave()
# viajar()
# viajar()
# abastecer()
# viajar()
# status_nave()
