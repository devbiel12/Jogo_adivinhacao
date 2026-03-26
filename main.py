from models.jogador import Jogador
from models.ranking import Ranking
from games.jogo_adivinhacao import JogoAdvinhacao
from utils.executor import executar_jogo

def main_game_loop():
  ranking_geral = Ranking()
  jogadores_registrados = []

  while True:
    registrar_novo = input("Deseja registrar um novo jogador? (s/n): ").lower()
    if registrar_novo == 's':
      novo_jogador = Jogador()
      novo_jogador.obter_nome()
      jogadores_registrados.append(novo_jogador)
      ranking_geral.adicionar_jogador(novo_jogador)
    elif registrar_novo == 'n':
      break
    else:
      print("Opção inválida. Por favor, digite 's' ou 'n'.")

  if not jogadores_registrados:
    print("Nenhum jogador registrado. Encerrando o jogo.")
    return

  jogar_rodada = True
  while jogar_rodada:
    print("\n--- NOVA RODADA ---")
    num_tentativas_rodada = Ranking.escolher_dificuldade()

    for jogador_atual in jogadores_registrados:
      print(f"\n--- Vez do jogador: {jogador_atual.nome_jogador} ---")
      jogo_advinhacao = JogoAdvinhacao(jogador_atual, num_tentativas_rodada)
      executar_jogo(jogo_advinhacao, jogador_atual)
      print(f"Pontuação atual de {jogador_atual.nome_jogador}: {jogador_atual.pontuacao_jogador}")

    print("\n--- Fim da Rodada ---")
    ranking_geral.exibir_ranking()
    continuar = input("Deseja jogar outra rodada? (s/n): ").lower()
    if continuar != 's':
      jogar_rodada = False

  print("\n--- Fim de todas as rodadas ---")
  for jogador_final in jogadores_registrados:
    print(f"Obrigado por jogar, {jogador_final.nome_jogador}! Sua pontuação final foi: {jogador_final.pontuacao_jogador}")

  ranking_geral.exibir_ranking()

main_game_loop()