# Manipulação de Arquivos Binários em Python

Este repositório contém o código-fonte da aula sobre **Arquivos Binários** em Python. Todo o material disponibilizado aqui serve como apoio para os estudos, mostrando na prática como ler, escrever e manipular dados que não são apenas texto.

Seja você um aluno acompanhando pelo curso ou um espectador dos vídeos no YouTube, este repositório foi organizado para facilitar o seu entendimento prático sobre como o Python lida com binários.

## 📂 O que tem neste projeto?

O código é dividido em exemplos essenciais:

1. **`main.py` (Serialização de Dados)**
   - Demonstra como utilizar a biblioteca `pickle` (nativa do Python).
   - Mostra como salvar um dicionário em Python (ex: dados de um jogador de RPG, itens, nível) para um arquivo binário e como recuperar essa mesma informação depois de volta para um objeto Python estruturado.

2. **`imagem.py` (Manipulação Direta de Bytes)**
   - Um exemplo claro de leitura (`rb`) e escrita (`wb`) de bytes de arquivos não-textuais.
   - O código abre uma foto (`imagem.jpg`), lê seus bytes e cria uma cópia exata (`imagem_copia.jpg`). Isso prova que qualquer arquivo de mídia, no fundo, é lido pelo computador como um binário.

## 🚀 Como executar os exemplos

Certifique-se de ter o Python instalado na sua máquina (versão 3.x recomendada).

Para testar o comportamento de serialização com `pickle` e ver os dados do jogo sendo salvos:
```bash
python main.py
```
*(Ao rodar, ele criará no projeto os arquivos binários correspondentes aos dados simulados).*

Para testar a cópia de imagens byte por byte:
```bash
python imagem.py
```
*(O script irá ler a `imagem.jpg` fornecida no projeto e gerar o arquivo visualizável `imagem_copia.jpg`).*

## 💡 Dicas de Estudo e Boas Práticas
- Sempre que for manipular arquivos como imagens, áudios, PDFs ou serializar objetos, usamos as tags **`rb`** (para *read binary*) e **`wb`** (para *write binary*).
- O `pickle` é extremamente poderoso para salvar e recuperar o estado da sua aplicação, mas atente-se à segurança: nunca dê _load_ com `pickle` em arquivos binários recebidos de fontes não confiáveis.

---
Bons estudos e bora programar! 🚀
