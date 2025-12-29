# Gerador de recomendação de filmes baseado em IA

Depois de horas e horas pesquisando novos filmes para assistir em sites como letterboxd e imdb, eu decidi criar meu próprio recomendador de filmes com o auxílio de IA. 

É um projeto simples e pessoal, por essa razão decidi usar duas ferramentas como base do projeto: o **streamlit**, que facilitou exponencialmente a criação da interface do usuário, e a **gemini api**, uma API gratuita e fácil de implementar. Ademais, utilizei ***arquivos de texto*** para armazenar os filmes buscando uma melhor manutenção do projeto, visto que no futuro posso expandir a ideia e adicionar novas funcionalidades.

Além de um projeto pessoal, também utilizei a minha ideia para aplicar o que estudei no curso **Explorando IA Generativa em um Pipeline de ETL com Python** da DIO, assim também desenvolvendo o projeto final desse curso.


### Exemplo de uso

O projeto abre com uma interface simples: ***um formulário no qual o usuário pode digitar até 6 filmes para gerar as recomendações***

![Página inicial](/imagens-readme/pagina-inicial.png)

Abaixo tem-se o exemplo de uso, no qual o usuário digitou o filme ***"De volta para o futuro"*** e recebeu como resposta 7 recomedações de filmes.

![filmes-recomendados](/imagens-readme/filme-resultados.png)


### Como rodar o projeto

1. git clone 
2. python -m venv env
3. env\Scripts\Activate.ps1 (Windows)
4. pip install requirements.txt
5. crie a chave da api [aqui](https://ai.google.dev/gemini-api/docs/quickstart?hl=pt-br&authuser=4#python_1)
6. crie o arquivo *.env*
7. crie a variável de ambiente ***GEMINI_API_KEY*** e armazene ela no arquivo *.env* 
8. streamlit run form.py

