import pickle

dados_jogador = {"nome":"Arthur", "nivel":42, "itens":["espada", "escudo", "pocao"]}

with open("savegame.bin", "wb") as arquivo:
    pickle.dump(dados_jogador, arquivo)

with open("savegame.bin", "rb") as arquivo:
    jogo_carregado = pickle.load(arquivo)
    print("Dados recuperados do binário:", jogo_carregado)
    print(type(jogo_carregado))