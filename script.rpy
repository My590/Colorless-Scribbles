define p = Character("Pai")
define v = Character("Você", color="#c8ffc8")
define d = Character("Desconhecido", color="#c8ffc8")

#image bg room = "bg room.png"

image gon = "Gon.jpg"

# The game starts here.

label start:
    with fade

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room
    show gon at center:
    # at right, truecenter(centro da img), left, center, right, topleft, topright, bottomleft, bottomright
        zoom 2
    with dissolve
    # yalign 0.5 para ajustar a img na tela
    # with fade para apagar e voltar

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "father happy.png" to the images
    # directory.

    p "bom dia, dorminhoco. Hora de se arrumar"
    p "Você tem que ir para a escola, não se esqueça"

    hide gon
    with dissolve

    v "Awn... Já vou"
    v "que roupa eu coloco? Hmmm"

    "Você escolhe qualquer peça e vai para a cozinha"

    # Monstra um belo pão com leite na mesa. 

    "Você devora o café da manhã"

    v "paii, eu quero mais um paõzinho"

    p "Mas já comeu?? Menino rápido. Vou fazer mais um. Enquanto isso, vai arrumando seus brinquedos."

    "Você se dirige a pilha de brinquedos na sala. Vê uma pelúcia vermelha de polvo. E brinca com ela. "

    # mostrar a pelúcia de polvo 

    menu: 
        "Continuar brincando":
            v "Vou brincar mais um pouco, depois eu arrumo"

            "Você continua a se divitir com a pelúcia de polvo. Mas bagunça mais os brinquedos"
        "Arrumar brinquedos":
            v "Vou arrumar meus brinquedos"
            "Você organiza os brinquedos e coloca eles no lugar certo. Depois vai para a cozinha"

        p "Está pronto o pão. Vem comer"

    # mudar scene para a cozinha

    p "Então, filho. Como está indo na escola?" 
    v "Está indo bem, pai. Estou me divertindo bastante"
    p "Maravilha. Termina e vamos para a escola, está dando a hora"

    "Alguns minutos depois vocês estão no trajeto da escola. Você pensa se pode voar ou escalar as paredes como os insetos. Você comenta com seu pai e ele fala de super heróis que fazem isso."

    # Mudar scene para a escola em dissolve
    
    "Na escola, você brinca com blocos de empilhar e um colega seu participa. Depois você está rabiscando o caderno enquanto a professora dá matéria. "

    "Na volta para casa com seu pai. E continua pensando se poderia voar como os pássaros"

    "Você janta e depois assiste com seu pai um desenho. Cai no sono e ele te leva para cama. Ele vai embora e muitos olhos aparecem."

    with fade
    p "Opa, vamos acordando. É um novo dia"

    "Você segue a rotina de se arrumar, tomar café da manhã e ir para a escola. "
    "No caminho da escola, você vê um cachorro fofo. Você faz carinho e continua o resto do caminho empolgado"

    v "Pai, olha o cachorro! Ele é tão fofinho!"
    v "Podemos ter um? Por favor?"

    f "Hm, vamos ver. Talvez possamos adotar um cachorro no futuro. Mas ver isso mais para frente, tá bom?"

    v "Tá bom, pai! Obrigado!"

    "Ao chegar na escola, você encontra Henry, seu amigo de classe e se aproxima dele"

    v "Oi, Henry. Você tem um cachorro em casa?"

    h "Oi. Sim, eu tenho um cachorro filhote chamado Max. Ele é muito brincalhão!"

    v "Jura? Que bacana. Você pode me mostrar ele algum dia?"

    h "Claro! Podemos brincar juntos com ele em um final de semana."

    "Derrepente, alguém esbarra em você e você cai no chão. Você ralou o joelho e começa a chorar.."

    "Você emotivo mostra a língua para a crinça que esbarrou em você. Henry te ajuda a levantar"

    d "Ei, cuidado por onde anda"
    "Ela revirou os olhos e foi saindo"
    
    v ""



    # This ends the game.

    return
