import customtkinter
from pegar_moedas import nomes_moedas
from pegar_moedas import conversoes_disponiveis
from pegar_cotacao import pegar_cotacao_moeda

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")

#Criar a janela utilizando o customtkinter
janela = customtkinter.CTk()
janela.title("Conversor de Moedas")

#Definir as dimensões da janela criada
janela.geometry("500x500")

dic_conversoes_disponiveis = conversoes_disponiveis()
#Criar funcoes
def converter_moeda():
    moeda_origem = campo_moeda_origem.get()
    moeda_destino = campo_moeda_destino.get()

    if moeda_origem and moeda_destino:
        cotacao = pegar_cotacao_moeda(moeda_origem, moeda_destino)
        texto_cotacao_moeda.configure(text=f"1 {moeda_origem} = {cotacao} {moeda_destino}")
    


#Criar Botoes, textos, e outros elementos
titulo = customtkinter.CTkLabel(janela, text="Conversor de Moedas", font=("", 28))
texto_moeda_origem = customtkinter.CTkLabel(janela, text="Selecione a moeda de origem")
texto_moeda_destino = customtkinter.CTkLabel(janela, text="Selecione a moeda de destino")

def carregar_moeda_destino(moeda_selecionada):
    lista_moedas_destino= dic_conversoes_disponiveis[moeda_selecionada]
    campo_moeda_destino.configure(values= lista_moedas_destino)

campo_moeda_origem = customtkinter.CTkOptionMenu(janela, values=list(dic_conversoes_disponiveis.keys()), command=carregar_moeda_destino)
campo_moeda_destino = customtkinter.CTkOptionMenu(janela, values=["selecione a moeda de destino"])

botao_converter = customtkinter.CTkButton(janela, text="Converter",command=converter_moeda)

texto_cotacao_moeda = customtkinter.CTkLabel(janela, text="")

lista_moedas =customtkinter.CTkScrollableFrame(janela,height=20) # Isto vai adicionar uma janela com suporte ao scroll, dentro da minha tela "janela"
#depois disso é só adicionar labels dentro da lista_moedas
# pode ser feito manualmente e atraves de uma lista.
#manualmente:
    #texto_moeda1 = customtkinter.CTkLabel(lista_moedas, text="USD - Dólar americano")
    #texto_moeda2 = customtkinter.CTkLabel(lista_moedas, text="CAD - Dólar canadense")
    #texto_moeda3 = customtkinter.CTkLabel(lista_moedas, text="ZAR - Rand Sul Africano")
    #texto_moeda4 = customtkinter.CTkLabel(lista_moedas, text="EUR - Euro Europeu")
    #texto_moeda1.pack()
    #texto_moeda2.pack()
    #texto_moeda3.pack()
    #texto_moeda4.pack()
#utilizando lista:
descricao_moeda = nomes_moedas()
for codigo_moeda in descricao_moeda:
    nome_moeda = descricao_moeda[codigo_moeda]
    texto_moeda = customtkinter.CTkLabel(lista_moedas,text=f"{codigo_moeda}: {nome_moeda}")
    texto_moeda.pack()

# adicionar os elementos na janela criada(pack(), grid())
#pack() - adiciona os elementos em forma de fila

titulo.pack(padx=10, pady=10)

texto_moeda_origem.pack(padx = 10, pady = 10)
campo_moeda_origem.pack(padx = 10)

texto_moeda_destino.pack(padx = 10, pady = 10)
campo_moeda_destino.pack(padx = 10)

botao_converter.pack(padx = 10, pady = 10)

texto_cotacao_moeda.pack(padx = 10, pady = 10)

lista_moedas.pack(padx = 10, pady = 10)



#mainloop funcão para executar a janela, ela entra em um loopque te permite interagir com a janela colocada para executar em loop
janela.mainloop()