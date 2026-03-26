import random 
from games.jogo_base import Jogo
from models.jogador import Jogador

class JogoAdvinhacao(Jogo):
  def __init__(self, jogador: Jogador, tentativas: int):
    self.__jogador = jogador
    self.__numero_secreto = random.randint(1, 100)
    self.__tentativas = 0
    self.__limite = tentativas

  def iniciar(self):
    print("JOGO DA ADIVINHAÇÃO")
    print("Tente advinhar o numero entre 1 e 100")
    print("Voce tem", self.__limite, "tentativas")
    if self.__jogador.nome_jogador:
      print(f"Olá {self.__jogador.nome_jogador}!")

  def jogar(self):
    while self.__tentativas < self.__limite:
        try:
          palpite = int(input("Digite seu palpite: "))
        except:
          print("Digite apenas numero inteiros!")
          continue

        self.__tentativas += 1

        if palpite == self.__numero_secreto:
          nome_player = f", {self.__jogador.nome_jogador}" if self.__jogador.nome_jogador else ""
          print(f"Parabens{nome_player}! Voce acertou!")
          print("Tentativas usadas: ", self.__tentativas)

          pontos_ganhos = (self.__limite - self.__tentativas + 1) * 10
          self.__jogador.adicionar_pontos(pontos_ganhos)
          print(f"Sua pontuação nesta rodada: {pontos_ganhos}")
          print(f"Sua pontuação total: {self.__jogador.pontuacao_jogador}")
          return

        elif palpite < self.__numero_secreto:
          print("O numero secreto é MAIOR")

        else:
          print("O numero secreto é MENOR")

    print("Suas tentativas acabaram! Que pena!")
    print("O numero secreto era: ", self.__numero_secreto)
    print(f"Sua pontuação total: {self.__jogador.pontuacao_jogador}")