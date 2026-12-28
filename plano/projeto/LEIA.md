# Leitor de pedidos

Este projeto lê mensagens de clientes de uma padaria e separa o sabor, os quilos e a data. Depois ele se testa com 50 mensagens e diz quantas acertou.

As mensagens são inventadas. Nenhum cliente de verdade está aqui.

## Como rodar

Você precisa do [Python 3.9 ou mais novo](https://www.python.org/downloads/). Não precisa instalar mais nada.

1. Abra o terminal nesta pasta.
2. Rode `python testar.py --sem-ia`. Essa é uma regra simples, sem IA, e acerta 22 de 50.
3. Crie uma chave em https://aistudio.google.com/apikey e salve em um arquivo `chave.txt`, nesta pasta.
4. Rode `python testar.py --quantos 5` e depois `python testar.py`.

No Mac e no Linux, o comando pode ser `python3`.

## O que tem aqui

- `pedidos.csv`: as 50 mensagens e a resposta certa de cada uma.
- `instrucao.txt`: o que a IA recebe. É o arquivo que você vai mudar.
- `testar.py`: manda as mensagens, compara com o gabarito e salva o que errou em `erros.csv`.

## Cuidados

- Não publique o `chave.txt`. Quem tem a sua chave usa a API no seu nome.
- No plano grátis, o Google usa o que você envia para melhorar os produtos dele. Não mande dado de cliente de verdade.
- O Google exige 18 anos ou mais para usar essa API.
- Os modelos mudam de nome. Se der erro 404, veja os [modelos atuais](https://ai.google.dev/gemini-api/docs/models) e troque a linha `MODELO` no `testar.py`.
