import requests


def pegar_cotacao_moeda(moeda_origem, moeda_destino):
    link = f"https://economia.awesomeapi.com.br/last/{moeda_origem}-{moeda_destino}"

    requesicao = requests.get(link)
    print(requesicao)
    cotacao = (requesicao.json()[f"{moeda_origem}{moeda_destino}"]["bid"])
    return cotacao

