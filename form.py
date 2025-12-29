import streamlit as st
import pandas as pd
import ai_api

st.title("Qual tipo de filme você quer assistir?")
st.subheader("Digite pelo menos 1 filme como exemplo para gerar as recomendações:")


def filmes_recomendados():
    ai_api.gerar_recomendacoes()
    with open("arquivos/recomendacao-filmes.txt", "r", encoding="latin-1") as filmes:
        conteudo = filmes.read()
        filmes_lista = conteudo.splitlines()

        st.subheader("Filmes")
        for filme in filmes_lista:
            st.text(f"{filme} \n")



with st.form(key="form_movies"):
    st.subheader("Você pode gerar recomendações baseadas em 6 filmes, digite o nome deles abaixo:")
    filme1 = st.text_input("Digite o nome do 1º filme", key="filme1")
    ano1 = int(st.number_input("Digite o ano de lançamento desse filme:", key="ano1", format="%0.d"))

    filme2 = st.text_input("Digite o nome do 2º filme", key="filme2")
    ano2 = int(st.number_input("Digite o ano de lançamento desse filme:", key="ano2", format="%0.d"))

    filme3 = st.text_input("Digite o nome do 3º filme", key="filme3")
    ano3 = int(st.number_input("Digite o ano de lançamento desse filme:", key="ano3", format="%0.d"))

    filme4 = st.text_input("Digite o nome do 4º filme", key="filme4")
    ano4 = int(st.number_input("Digite o ano de lançamento desse filme:", key="ano4", format="%0.d"))

    filme5 = st.text_input("Digite o nome do 5º filme", key="filme5")
    ano5 = int(st.number_input("Digite o ano de lançamento desse filme:", key="ano5", format="%0.d"))

    filme6 = st.text_input("Digite o nome do 6º filme", key="filme6")
    ano6 = int(st.number_input("Digite o ano de lançamento desse filme:", key="ano6", format="%0.d"))

    submit_button = st.form_submit_button(label="Enviar")

    if submit_button:
        if (not filme1) and (not ano1):
            st.warning("Por favor indique pelo menos 1 filme para gerar as recomendações!")
        else:
            with open("arquivos/filmes_usuario.txt", mode="w") as file:
                file.write(f"{filme1}, {ano1} \n")
                anos = [ano2, ano3, ano4, ano5, ano6]
                for filme in [filme2, filme3, filme4, filme5, filme6]:
                    if filme != "":
                        file.write(f"{filme}, {anos[0]} \n")
                        anos.pop()

        filmes_recomendados()