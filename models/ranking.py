from models.jogador import Jogador

class Ranking:
  def __init__(self):
    self.jogadores_ranking = []

  def adicionar_jogador(self, jogador: Jogador):
    for p in self.jogadores_ranking:
      if p.nome_jogador == jogador.nome_jogador:
        return
    self.jogadores_ranking.append(jogador)

  def exibir_ranking(self):
    print("\n--- RANKING GERAL ---")
    ranking_ordenado = sorted(self.jogadores_ranking, key=lambda p: p.pontuacao_jogador, reverse=True)

    if not ranking_ordenado:
      print("Nenhum jogador no ranking ainda.")
      return

    for i, jogador in enumerate(ranking_ordenado):
      print(f"{i+1}o {jogador.nome_jogador} - Pontuação: {jogador.pontuacao_jogador}")
    print("---------------------")

  @staticmethod
  def escolher_dificuldade():
    print("Escolha a dificuldade: ")
    print("1 - Fácil (15 tentativas)")
    print("2 - Médio (10 tentativas)")
    print("3 - Dificil (5 tentativas)")
    try:
      opcao = int(input("Digite o numero da dificuldade: "))
      if opcao == 1:
        return 15
      elif opcao == 2:
        return 10
      elif opcao == 3:
        return 5
      else:
        print("Opção inválida. Usando dificuldade Média (10 tentativas).")
        return 10
    except ValueError:
      print("Entrada inválida. Por favor, digite um número. Usando dificuldade Média (10 tentativas).")
      return 10