define p = Character("Pai")
define v = Character("Você", color="#fca729")
define d = Character("Desconhecido")
define h = Character("Henry")

image room = "quarto-porta-aberta.png"
image room1 = "quarto-porta-fechada.png"

# The game starts here.

label start:
    with fade

    scene room
    #show gon at center:
    # at right, truecenter(centro da img), left, center, right, topleft, topright, bottomleft, 
    # bottomright
    #    zoom 2
    # with dissolve
    # yalign 0.5 para ajustar a img na tela
    # with fade para apagar e voltar

    p "bom dia, dorminhoco. Hora de se arrumar para a escola"

    v "Awn... Já vou"

    scene room1
    v "Que roupa eu coloco? Hmmm"

    "Você escolhe qualquer peça de roupa e vai para a cozinha"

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
            "Você organiza os brinquedos e coloca eles no lugar certo. Depois volta para a cozinha"
        
    p "Está pronto o pão. Vem comer"

    # mudar scene para a cozinha em dissolve

    p "Então, filho. Como está indo na escola?" 
    v "Está indo bem, pai. Estou me divertindo bastante"
    p "Maravilha. Termina e vamos para a escola, está dando a hora"

    "Alguns minutos depois vocês estão no trajeto da escola. Você pensa se pode voar ou escalar as paredes como os insetos. Você comenta com seu pai e ele fala de super heróis que fazem isso."

    # Mudar scene para a escola em dissolve
    
    "Na escola, você brinca com blocos de empilhar e um colega seu participa. Depois você está rabiscando o caderno enquanto a professora dá matéria. "

    "Na volta para casa com seu pai. E continua pensando se poderia voar como os pássaros"

    "Você janta e depois assiste com seu pai um desenho. Cai no sono e ele te leva para cama. Ele vai embora e muitos olhos aparecem."

    with fade
    scene room
    p "Opa, vamos acordando. É um novo dia"

    scene room1
    "Você segue a rotina de se arrumar, tomar café da manhã e ir para a escola. "
    "No caminho da escola, você vê um cachorro fofo. Você faz carinho e continua o resto do caminho empolgado"

    v "Pai, olha o cachorro! Ele é tão fofinho!"
    v "Podemos ter um? Por favor?"

    p "Hm, vamos ver. Talvez possamos adotar um cachorro no futuro. Mas ver isso mais para frente, tá bom?"

    v "Tá bom, pai! Obrigado!"

    "Ao chegar na escola, você encontra Henry, seu amigo de classe e se aproxima dele"

    v "Oi, Henry. Você tem um cachorro em casa?"

    h "Oi. Sim, eu tenho um cachorro filhote chamado Max. Ele é muito brincalhão!"

    v "Jura? Que bacana. Você pode me mostrar ele algum dia?"

    h "Claro! Podemos brincar juntos com ele em um final de semana."

    "Derrepente, alguém esbarra em você e você cai no chão. Você ralou o joelho e começa a chorar.."

    "Você emotivo mostra a língua para a crinça que esbarrou em você. Henry te ajuda a levantar"

    d "Ei, cuidado por onde anda"
    "Ela revirou os olhos e saiu andando"
    
    "Então, você decide avisar a professora. Você fica cansado e com tremores"
    "Você termina de lavar o machucado e põe um curativo"
    "De repente, a garota aparece novamente. Ela te encara."
    d "Oi, me desculpa por ter esbarrado em você. Eu não queria te machucar"
    "Você se sente confuso."

    menu:
        "Aceitar o pedido de desculpas":
            v "Tudo bem, eu aceito suas desculpas"
            d "Obrigada. Eu prometo ser mais cuidadosa da próxima vez"
            "Vocês fazem as pazes e tudo volta ao normal"
        "Não aceitar o pedido de desculpas":
            v "Não! Você me machucou e não quero saber de você!"
            d "Sinto muito por ter te machucado. Eu não queria te magoar"
            "Você continua chateado e irritado, mas logo percebe que devia pegar leve com ela"
            "Você se aproxima dela e diz que aceita o pedido de desculpas"

    "Você volta para casa e no jantar, você conversa com seu pai sobre o que aconteceu na escola. Ele te dá conselhos sobre como lidar com situações difíceis e como ser gentil com os outros"
    p "Filho, é necessário ter paciência com as pessoas "
    p "Mas fico contente que está tudo bem agora. Fico admirando que vocês tenham se resolvido rápido."
    p "Na minha época, eu não tinha essa maturidade. Facilmente eu teria me metindo em encrencas. Fico feliz que você tenha aprendido a lidar com isso"
    p "Qualquer coisa, estou aqui sempre que precisar."

    p "Bem, já que jantamos está na hora de dormir, bom descanso"
    v "Boa noite, papai. Até amanhã"
    p "Boa noite, filho"

    with fade

    "Você acorda com alguns rúidos e quando olha para a porta não sabe o que vê"
    "Você fica horrorizado seu coração acelera, e você começa a tremer. A figura vai até você. Você se assusta e foge. Ele te pega"

    with fade 

    # scene médico

    "Você acorda e percebe que está no hospital. O médico fala com seu pai você reconhece ele agora. Passando um tempo você toma comprimidos. E as manchas da sua visão vão diminuindo. Então, vocês voltam para casa" # Está silencioso. 

    p "Que tal você desenhar um pouco filho? Vou preparar um lanchinho"
    v "Tá bom"

    "Você pega alguns lápis e sai rabiscando em uma folha. Faz desenhos cada vez mais coloridos. Minutos depois o lanche está pronto e vocês comem juntos"
    p "como você está se sentindo agora, filho?"
    v "err, bem, eu acho..."

    "Mais tarde ele lê uma ele lê uma historinha para você e você cai no sono"

    with fade

    "É um novo dia e está ensolarado lá fora"

    "Você se arruma, toma café da manhã e vai para a escola"

    "Mas, seu pai fica conversando com a professora. Eles parecem preocupados."
    "Então, você observa outras crinças brincando antes da aula iniciar"

    v "Quero brincar também"
    "Não muito depois você olha para a natureza proximo a você e uma crinça te chama"
    d " Ei, o que você está fazendo aí?"
    v "Eu não sei. Estou esperando meu pai para se despedir"
    d "Você quer ver as flores comigo enquanto isso?"
    v "Claro"
    "Ela sai na frente e você a segue logo atrás. E acham flores das mais diversas cores, azuis, vermelhas, amarelas. Vocês ficam tocando e admirando"
    "Mas o tempo passa e a professora chamam vocês para a sala de aula"
    "Você então corre para se despetir de seu pai"
    "Você presta atenção na aula, mas você acha que é entendiate. Então, começa a rabiscar em seu caderno"

    menu:
        "Dormir":
            v "Estou cansado. Vou dormir um pouco"
            "Você fecha os olhos e adormece por alguns minutos"
            "Quando acorda, percebe que a aula acabou e todos estão saindo da sala"
            "Você ainda se sente sonolendo após a aula e ao chegar em casa, já se sente mais disposto. Assim, você fica animado para ouvir mais histórias"
            p "Filho, hoje estou muito ocupado e cansado, não vai dar para ouvir historinhas hoje, fica para a próxima"
            

        "Prestar atenção na aula":
            "Vou tentar entender a matéria"
            "Você acaba por entender o conteúdo da aula e se com base no que aprendeu, faz uma carta para seu pai"
            return
            "Após as aulas, você abraça seu pai e entrega a carta. Ele fica emocionado e guarda no bolso.Em casa, ele coloca a carta extendida na geladeira"

    "Então, vocês jantam habitualmente e deita para dormir"

    # mudar para um evento especifico.

    with fade

    # This ends the game.

    return
