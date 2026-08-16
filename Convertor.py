       ##CONVERTOR##
import requests

url = "https://br.dolarapi.com/v1/cotacoes"

response = requests.get(url)

if response.status_code == 200:
    moedas = response.json()

    for moeda in moedas:
        if moeda["moeda"] == "USD":
            cotacao = moeda["venda"]
            print(f"Cotação do Dólar: R$ {cotacao:.2f}")

            valor_em_reais = float(input("Quantos reais você tem na carteira?R$: "))
            valor_em_dolar = valor_em_reais / cotacao

            print(f"R$ {valor_em_reais} = US$ {valor_em_dolar:.2f}")
else:
    print("Erro ao consultar a API")



# dolar = real/5.47
# print("Com R${} você pdoe comprar US{}".format(real,dolar))


