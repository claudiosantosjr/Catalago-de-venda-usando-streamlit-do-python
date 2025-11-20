import streamlit as st
import webbrowser

st.sidebar.title("Jogos em promoção")

jogoSelecionado = st.sidebar.selectbox("Selecione o jogo desejado",["Alan Wake 2","Resident Evil 2", "Naruto Storm Conections", "Homen Aranha 2", "DayZ", "Devil May Cry 5"])

if jogoSelecionado == "Alan Wake 2":
    st.title("Alan Wake 2")
    st.image("https://gamesiga.com.br/wp-content/uploads/2023/10/E0B10BF3-F550-4B43-B06F-C1DFA9A0D2CF.jpeg")
    st.write("Saga Anderson, uma agente do FBI, é enviada para Bright Falls para investigar os assassinatos, onde ela se vê envolvida em uma história de terror sobrenatural escrita por Wake para escapar de seu cativeiro.")
    url = "http://127.0.0.1:5500/finaliza%C3%A7%C3%A3o.html"
    def abrir_site():
        webbrowser.open(url)
    if st.button("Comprar por apenas: 120 R$"):
       abrir_site()
elif jogoSelecionado == "Resident Evil 2":
    st.title("Resident Evil 2")
    st.image("https://cdn.akamai.steamstatic.com/steam/apps/883710/capsule_616x353.jpg?t=1701395502")
    st.write("Em meio ao caos, jogadores podem escolher entre controlar um dos dois protagonistas: Claire Redfield ou Leon S. Kennedy. Claire é irmã de Chris Redfield, o protagonista do primeiro game. Por isso, ela passa o game em busca do seu ente querido.")
    url = "http://127.0.0.1:5500/finaliza%C3%A7%C3%A3o.html"
    def abrir_site():
        webbrowser.open(url)
    if st.button("Comprar por apenas: 60 R$"):
       abrir_site()
elif jogoSelecionado == "Naruto Storm Conections":
    st.title("Naruto Storm Conections")
    st.image("https://www.adrenaline.com.br/wp-content/plugins/seox-image-magick/imagick_convert.php?width=1200&height=750&format=.jpg&quality=91&imagick=uploads.adrenaline.com.br/2023/11/Naruto-X-Boruto-Ultimate-Ninja-Storm-Connections-esta-disponivel-para-PC-e-consoles.jpg")
    st.write("Naruto Storm Conections é um jogo de luta e ação carregado de batalhas entre ninjas e dois modos de história distintos. Surgem novas personagens jogáveis por entre as anteriores da série STORM para ter a maior seleção de ninjas de ")
    url = "http://127.0.0.1:5500/finaliza%C3%A7%C3%A3o.html"
    def abrir_site():
        webbrowser.open(url)
    if st.button("Comprar por apenas: 115 R$"):
       abrir_site()
elif jogoSelecionado == "Homen Aranha 2":
    st.title("Homen Aranha 2")
    st.image("https://viciados.net/wp-content/uploads/2023/06/Marvels-Spider-Man-2-PlayStation-5-Insomniac-Games-2023.webp")
    st.write("Marvel's Spider-Man 2 é para um jogador. Mas você pode jogar com dois Spiders, tanto com Peter Parker quanto com Miles Morales, revezando entre os dois heróis em suas aventuras contra o crime para aproveitar as habilidades de jogo e elementos da história de cada um.")
    url = "http://127.0.0.1:5500/finaliza%C3%A7%C3%A3o.html"
    def abrir_site():
        webbrowser.open(url)
    if st.button("Comprar por apenas: 200 R$"):
       abrir_site()
elif jogoSelecionado == "DayZ":
    st.title("DayZ")
    st.image("https://insider-gaming.com/wp-content/uploads/2023/11/AnyConv.com__dayz.jpg")
    st.write("O jogo DayZ tem como objetivo principal a sobrevivência em um contexto de infecção global, onde aqueles infectados pelo vírus se tornam extremamente agressivos. Diferentemente dos zumbis tradicionais, os infectados em DayZ são seres vivos e podem ser mortos por tiros em qualquer parte do corpo.")
    url = "http://127.0.0.1:5500/finaliza%C3%A7%C3%A3o.html"
    def abrir_site():
        webbrowser.open(url)
    if st.button("Comprar por apenas: 50 R$"):
       abrir_site()
elif jogoSelecionado == "Devil May Cry 5":
    st.title("Devil May Cry 5")
    st.image("https://cdn.akamai.steamstatic.com/steam/apps/601150/capsule_616x353.jpg?t=1701395090")
    st.write("O jogo acontece cinco anos depois de Devil May Cry 4 e segue um trio de personagens com poderes demoníacos: Dante, Nero e um novo protagonista chamado V. Eles tentam impedir que o Rei Demoníaco Urizen, destrua o mundo humano.")
    url = "http://127.0.0.1:5500/finaliza%C3%A7%C3%A3o.html"
    def abrir_site():
        webbrowser.open(url)
    if st.button("Comprar por apenas: 40 R$"):
       abrir_site()
    