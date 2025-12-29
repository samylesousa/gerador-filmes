from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def gerar_recomendacoes():
	with open("arquivos/filmes_usuario.txt", "r", encoding="latin-1") as filmes:
		conteudo = filmes.read()
		response = client.models.generate_content(
		model="gemini-2.5-flash",
		contents=f"""
		esses são os filmes favoritos de uma pessoa: {conteudo},
		eu quero recomendação de filmes parecidos 
		levando em consideração a vibe,
		a atmosfera, os temas que aborda, o estilo, 
		a cinematografia, a maneira como o filme é conduzido 
		(se é de maneira lenta ou frenética). 
		Além disso se existirem padrões repetidos 
		como atores, gêneros, diretores e etc 
		também leve eles em consideração para decidir 
		quais filmes recomendar.
		Por fim, eu quero a resposta apenas nesse formato:
		filme, ano de lançamento
		filme, ano de lançamento
		..."""
		)

		filmes_lista = response.text.splitlines()

		with open("arquivos/recomendacao-filmes.txt", mode="w") as file:
		    for linha in filmes_lista:
		    	file.write(f"{linha}\n")
            