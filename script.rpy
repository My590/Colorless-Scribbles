define p = Character("Pai")
define v = Character("Você", color="#fca729")
define d = Character("Desconhecido")
define h = Character("Henry")
define b = Character("Bob")

image room = "quarto-porta-aberta.png"
image room1 = "quarto-porta-fechada.png"
image cozinha1 = "cozinha-normal.png"
image cozinha2 = "cozinha-pai.png"
image cozinha3 = "cozinha-pai-serio.png"

#default carta = False
#default cachorro = False
#default café = False
#default celular = False
default presente = ""

define config.default_textshader = 'typewriter'

define fade = Fade(0.5, 0.3, 0.5 ) # , color="#ffffff"
# leva out_time segundos para desaparecer uma tela cheia de cores, permanece nessa tela por hold_time segundos e, em seguida, leva in_time para desaparecer na nova tela.

#para definir opções de cenario. para usar dps no momento que precisar $ "cozinha-carta" = True, antes de scene

label start:
    with fade

    # add música em loop aqui

    scene room
    #show gon at center:
    # at right, truecenter(centro da img), left, center, right, topleft, topright, bottomleft, 
    # bottomright
    #    zoom 2
    # yalign 0.5 para ajustar a img na tela
    p "Bom dia, dorminhoco. Hora de se arrumar para a escola"

    v "Awn... Já vou"

    scene room1
    "Você se levanta um pouco sonelento"
    v "Que roupa eu coloco? Hmmm"

    "Você escolhe qualquer peça de roupa e vai para a cozinha"

    scene cozinha2 
    with dissolve

    "Você está com fome e rapidamente come o pão"

    v "Paii, eu quero mais um pãozinho"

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

    scene cozinha2
    with dissolve

    p "Então, filho. Como está indo na escola?" 
    v "Está indo bem, pai. Estou me divertindo bastante"
    p "Maravilha. Termina e vamos para a escola, está dando a hora"

    "Alguns minutos depois vocês estão no trajeto da escola. Você pensa se pode voar ou escalar as paredes como os insetos. Você comenta com seu pai e ele fala de super heróis que fazem isso."


    # Mudar scene para a escola em dissolve

    # add música em loop aqui
    
    "Na escola, você brinca com blocos de empilhar e um colega seu participa. Depois você está rabiscando o caderno enquanto a professora dá matéria. "

    "Na volta para casa com seu pai. E continua pensando se poderia voar como os pássaros"

    "Você janta e depois assiste com seu pai um desenho. Cai no sono e ele te leva para cama. Ele vai embora e muitos olhos aparecem."

    with fade

    # add música em loop aqui

    scene room
    p "Opa, vamos acordando. É um novo dia"

    scene room1
    "Você segue a rotina de se arrumar, tomar café da manhã e ir para a escola. "
    "No caminho da escola, você vê um cachorro fofo. Você faz carinho e continua o resto do caminho empolgado"

    v "Pai, olha o cachorro! Ele é tão fofinho!"
    v "Podemos ter um? Por favor?"

    p "Hm, vamos ver. Talvez possamos adotar um cachorro no futuro. Mas ver isso mais para frente, tá bom?"

    v "Tá bom, pai! Obrigado!"

    # add música em loop aqui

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
    # colocar efeito de tremores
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

    
    # add música em loop aqui

    "Você volta para casa e no jantar, você conversa com seu pai sobre o que aconteceu na escola. Ele te dá conselhos sobre como lidar com situações difíceis e como ser gentil com os outros"
    p "Filho, é necessário ter paciência com as pessoas "
    p "Mas fico contente que está tudo bem agora. Fico admirando que vocês tenham se resolvido rápido."
    p "Na minha época, eu não tinha essa maturidade. Facilmente eu teria me metindo em encrencas. Fico feliz que você tenha aprendido a lidar com isso"
    p "Qualquer coisa, estou aqui sempre que precisar."

    p "Bem, já que jantamos está na hora de dormir, bom descanso"
    v "Boa noite, papai. Até amanhã"
    p "Boa noite, filho"

    with fade
    with hpunch
    with vpunch
    # add música agitada/sinistra em loop aqui

    "Você acorda com alguns rúidos e quando olha para a porta não sabe direito o que vê"
    v "{shader=jitter:u__duration=5.0:u__individual=1}UM MONSTRO! PAI, SOCORRO{/shader}"
    # ruidos mais fortes talvez
    "Você fica horrorizado seu coração acelera, e você começa a tremer. A figura vai até você. Você se assusta e foge. Você grita e chora"
    "Ele te pega"
    # add som de pulsão de coração

    with fade 

    # scene médico
    # add música em loop aqui mais suave ou esquisita
    # add transição diferente ou manter a usual

    "Você acorda e percebe que está em um hospital. Um médico fala com seu pai. Você se sente cansado e confuso. Passando um tempo você toma alguns comprimidos. E as manchas da sua visão vão diminuindo. Então, vocês voltam para casa" # Está silencioso 

    scene cozinha3

    p "Que tal você desenhar um pouco filho? Vou preparar um lanchinho"
    v "Tá bom"
    "Você pega alguns lápis e sai rabiscando em uma folha. Você pensa no que viu, sente-se com medo.Faz desenhos cada vez mais coloridos" 
    "Minutos depois o lanche está pronto e vocês comem juntos"
    p "Como você está se sentindo agora, filho?"
    v "Err, bem, eu acho... Mas eu tô com medo. Pai, pq o monstro veio me pegar?"
    p "Olha, filho, você apresenta uma condição peculiar que afeta sua visão"
    p "Assim, você acaba por ver coisas distocidas, por agora, os monstros não vão aparecer"
    v "Mas vou ficar bem??"
    p "Sim, vai ficar tudo bem. Eu estou aqui"
    p "Descanse um pouco"
    "Assim, ele segue para seu escritorio para trabalhar. Você segue assistindo desenhos até o anoitecer"
    "Mais tarde ele lê uma ele lê uma historinha para você e você cai no sono"

    with fade

    # add música em loop aqui
    scene room
    "É um novo dia e está ensolarado lá fora"

    "Você se arruma, toma café da manhã e vai para a escola"

    # add música em loop aqui

    "Mas, seu pai fica conversando com a professora. Eles parecem preocupados."
    "Então, você observa outras crinças brincando antes da aula iniciar"

    v "Quero brincar também"
    "Não muito depois você olha para a natureza próximo a você e uma crinça te chama"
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

            # add música em loop aqui

            p "Filho, hoje estou muito ocupado e cansado, não vai dar para ouvir historinhas hoje, fica para a próxima"
            "Você fica cabisbaixo com a resposta, mas aceita"
            

        "Prestar atenção na aula":
            "Vou tentar entender a matéria"
            "Você acaba por entender o conteúdo da aula e se com base no que aprendeu, faz uma carta para seu pai"
            

            # add música em loop aqui
            jump carta

    "Então, vocês jantam habitualmente e deitam para dormir"

    label aniversario:
        with fade

        v "Meu aniversário está chegando!! :D"
        v "O que será que devo pedir de aniversário?"
        v "Tem tanta coisa que posso pedir"
        
        menu:
            "Pedir um cachorro":
                $ presente = "cachorro"
                jump cachorro


            "Pedir um celular":
                $ presente = "celular"
                jump celular

    
    label carta:
        "Após as aulas, você abraça seu pai e entrega a carta. Ele fica emocionado e guarda no bolso. Em casa, ele coloca a carta extendida na geladeira"
        "Então, vocês jantam habitualmente e deitam para dormir"

        jump aniversario


    label cachorro:
        "Você levanta rapidamente e corre para procurar seu pai"
        v "Pai! Pai! "
        p "Bom dia, filho, levantou mais cedo"
        v "Bom dia! É, eu estava pensando se eu posso ter um cachorro? Por favorzinho"
        p "Você não acha que ainda é cedo para ter um cachorro?"
        v "Não, pai. Eu consigo cuidar de um cachorrinho, por favor"
        p "Você promete cuidar bem ao conseguir um animalzinho?"
        v "Prometo! Vou cuidar muito bem dele"
        p "Então, tá. Vou pensar sobre isso"
        p "Deixa eu preparar o café da manhã"
        "Você fica animado e vai para a sala brincar com as pelúcias"

        jump café


    label celular:
        "Você levanta rapidamente e corre para procurar seu pai"
        v "Paii! Paii!"
        p "Bom dia, já está animado logo cedo"
        v "Bom dia! Então, meu aniversário está chegando e eu estava pensando como seria bacana ter um celular"
        p "Um celular? Que pedido inesperado"
        p "Você não acha que é muito novo para ter um celular?"
        v "Um pouco, mas aí eu posso jogar vários jogos e tirar fotos!"
        p "Não sei não, tem certeza que gostaria disso?"
        p "Você pode pedir tanta coisa, como um novo livro, brinquedos e quem sabe um vídeo game"
        v "Mas, pai, eu tenho certeza que seria um bom presente"
        v "Por favor"
        p "Hm, irei pensar no caso"
        jump café

    label café:
        scene cozinha1
        "Então, você decide ir brincar com as pelúcias"
        p "Filho, já tomou seu remedio?"
        v "Não, daqui pouco eu tomo"
        p "Não vai esquecer, viu"

        "O tempo passa. E na escola, a professora fala de um projeto de jardim. E vocês vão plantar mudas de plantas. As crianças se divertem. Acham algumas largatas, mudas já plantadas e borboletas."

        "No caminho de casa"
        v "Pai, você não sabe, fiquei plantando pequenas mudas de plantas"
        p "E como foi?"
        v "Foi incrível, tinha também várias borboletas"
        p "Uau, que bacana"

        "Ao chegar em casa vocês jantam, e ele conta uma história de dormir, você ficou animado, então ele termina e sai do quarto"

        "Mas você não consegue dormir. Você fica olhando para a parede pensando em ter um [presente]. Quão legal seria ter isso. Quando você se vira. Você vê algo estranho na escuridão."  

        "É uma pelúcia... Mas diferente. Ele fica com olhos vermelhos. E fica maior. É assustador. Você fica agitado, com o coração batendo e a visão piorando. Você começa a soar frio"

        # música sombria

        menu:
            "Fingir dormir":  
                "Você soa frio, treme de medo "
                with vpunch
                with hpunch
                "Fica calmo, respira. Você pensa e fica repetindo em sua mente"
                "Depois de longos minutos, devido ao medo e cansaço, você adormece"
                "Mas de manhãzinha, você acorda e vai pedir para dormir com seu pai"
                jump sabado                
            
            "Pedir ajuda":
                "Você fecha os olhos com força e grita:"
                v "{shader=jitter:u__duration=5.0:u__individual=1}PAI! PAI! VEM AQUI{/shader}"
                "Ele chega rapidamente"
                p "O que aconteceu? Tá tudo bem?"
                "Ele fica visivelmente preocupado. E você começa a chorar"
                v "{shader=jitter:u__duration=5.0:u__individual=1} Ali, era um monstro. Ele é assustador {/shader}"
                v "{shader=jitter:u__duration=5.0:u__individual=1} Tira ele daqui, tira ele"
                p "O Sr. Estrela? Vou levar ele {/shader}"
                v "{shader=jitter:u__duration=5.0:u__individual=1}Pai, não vai embora{/shader}"
                p "Não vou a lugar algum. Você vai dormir comigo"
                p "Calma, vai passar"
                "Ele te abraça e vocês vão dormir"
                "Você ainda demora a dormir, mas conforme se acalma o sono vem"
                jump sabado

    label sabado:
        with fade 
        "Você acorda sonoleto e meio cansado"
        v "Finalmente sábado!"
        v "Está próximo, enfim"
        p "Animado, hein?"
        v "Pronto? Vamos, vamos. Quero chegar logo ao parque"
        "Vocês tomam um café da manhã reforçado. Se arrumam para visitar o parque"
        "Chegando lá, começa a montar um castelo de areia"
        v "Olha, pai! Estou criando um reino"
        p "Ora, tá mandando bem"
        p "Vai criar uma cidade também?"
        v "Ainda não, tenho que deixar o castelo maior"
        "Além disso, brincam de super herói e de futebol"
        "De tarde, depois de toda diversão, você gastou tanta energia que ficou cansado, então relaxa assitindo animações"
        "Então, cai no sono. Enquanto isso, seu pai fica organinzando umas coisas como a janta"
        "De noite ele chama você"
        p "Filho, vamos jantar!"
        "Você chega rapidamente na mesa"
        p "A janta de hoje será algo diferente"
        v "O que é?"
        p "Pizza!"
        v "Oba! Pizza! Pizza!"

        p "E os desenhos? Como tem indo?"
        v "Ah, tenho desenho às vezes nas aulas e em casa"
        v "Mas ainda quero desenhar mais"
        p "Isso aí, meu grande artista"
        p "Mas não deixe de prestar atenção na sala de aula"

        "Vocês terminam de jantar e vão deitar para dormir"

        v "Ainda sinto um pouco de medo de algo acontecer, mas acho que vai ficar tudo bem"

        with fade

        #  Som de aniversario
        p "Parabéns para você, nessa data querida, muitos anos de vida!"
        p "Como está meu aniversariante?"
        v "Estou feliz :D"
        p "Aqui está seu [presente]"

        if presente == "cachorro":
            jump presente_cachorro
        else:
            jump presente_celular

    label presente_cachorro:
        with dissolve
        # scene celular
        v "UAU"
        v "Não acredito! É um cachorrinho"
        v "Era tudo que eu queria!"
        "Diz isso acariciando o cachorro"
        v "Te amo, pai"
        p "Também te amo, filho"
        p "E então? Já pensou em um nome?"
        v "Que tal, Bob?"
        p "É um é um bom nome"
        p "Então, Bob, bem-vindo a família"
        b "Au au"
        "Então, riram juntos"
        p "Vamos tirar uma foto"
        p "Sorria"
        p "Pronto"
        p "Depois vamos comprar uma coleira com seu nome, Bob"
        p "Aproveitando, vamos comer um pouco"
        p "Já preparei o pote de ração do Bob"

    # Comentar de parentes, decorações e por o Bob para dormir com o protagonista, dps contar aos colegas de classe sobre o presente
    label  presente_celular:
        with dissolve
        # Desenvolver esse rumo: Aprendendo a mexer num cell
        p ""

    # This ends the game.

    return
