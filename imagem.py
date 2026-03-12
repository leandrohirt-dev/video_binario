with open("imagem.jpg", "rb") as arquivo:
    bytes_da_imagem = arquivo.read()
    print(f"A imagem foi lida! Ela tem {len(bytes_da_imagem)} bytes")

with open("imagem_copia.jpg", "wb") as arquivo_copia:
    arquivo_copia.write(bytes_da_imagem)
    print("Copia da imagem criada com sucesso!")