define p = Character("Pai")
define v = Character("Você", color="#fa3232")
define d = Character("Desconhecido")
define h = Character("Henry")
define b = Character("Bob")
define l = Character("Lin")

image quarto-porta-aberta = "quarto-porta-aberta.png"
image quarto-porta-fechada = "quarto-porta-fechada.png"
image cozinha1 = "cozinha-normal.png"
image cozinha2 = "cozinha-pai.png"
image cozinha3 = "cozinha-pai-serio.png"
image henry = "Henry.png"
image fundo = "fundo.png"
image lin = "Lin.png"
image lin1 = "Lin-sorrindo.png"
image cell = "presentes.png"
image bob = "presentes-dog.png"
image toys = "toys.png"
image manchas = "manchas.png"
image filtro = "filtro.png"
image pai = "pai-serio.png"
image pai1 = "pai-feliz"
image pai2 = "pai-dúvida.png"
image filtroPior = "filtro-intenso.png"
image monstro = "monstro.png"
image rabiscoBob = "rabisco-bob.png"
image rascunho = "rascunho.png"
image monstroAberto = "quarto-aberto-monstro.png"
image monstroFechado = "quarto-fechado-monstro.png"
image flores = "flores.png"
image cachorrinho = "cachorrinho.png"
image rabiscoMonstro = "rabisco-monstro.png"
image desconhecida = "desconhecida.png"
image manchasSo = "manchas-só.png"

define gui.name_ypos = 16
define gui.name_xpos = 395
define config.default_textshader = 'typewriter'

define fade = Fade(0.2, 0.1, 0.2 ) # , color="#ffffff"
# Leva out_time segundos para desaparecer uma tela cheia de cores, permanece nessa tela por hold_time segundos e leva in_time para desaparecer na nova tela

default presente = ""
default peluciaNoFundo = ""

label start:
    scene black
    with fade

    play music "audio/music-relax.mp3"
    # queue music "audio/mus_smile.mp3", stop music, noloop, play sound "" - efeito sonoro

    scene quarto-porta-aberta

    p "Bom dia, dorminhoco. Hora de se arrumar para a escola"
    v "Awn... Já vou"

    scene quarto-porta-fechada

    "Você se levanta um pouco sonolento"
    v "Que roupa eu coloco? Hmmm"
    "Você escolhe qualquer peça de roupa e vai para a cozinha"

    scene cozinha2 
    with dissolve

    "Você está com fome e rapidamente come o pão"
    v "Paii, eu quero mais um pãozinho"
    p "Mas já comeu?? Menino rápido. Vou fazer mais um. Enquanto isso, vai arrumando seus brinquedos"

    scene fundo
    show toys 

    "Você se dirige a pilha de brinquedos na sala. Vê uma pelúcia vermelha de polvo. E brinca com ela"

    menu: 
        "Continuar brincando":
            v "Vou brincar mais um pouco, depois eu arrumo"

            "Você continua a se divitir com a pelúcia de polvo. Mas bagunça mais os brinquedos"

        "Arrumar brinquedos":
            v "Amo brincar com o Sr. Polvo e tocar teclado, mas agora preciso por eles no devido lugar"
            "Você organiza os brinquedos e coloca eles no lugar certo. Depois volta para a cozinha"
        
    p "Está pronto o pão. Vem comer"

    scene cozinha2
    with dissolve

    p "Então, filho. Como está indo na escola?" 
    v "Está indo bem, pai. Estou me divertindo bastante"
    p "Maravilha. Termina e vamos para a escola, está dando a hora"

    scene fundo:
        blur 40
    with dissolve

    play sound "audio/music-insect.mp3"

    "Alguns minutos depois vocês estão no trajeto da escola. Ao olhar a natureza você pensa se pode voar ou escalar as paredes como os insetos. Você comenta com seu pai e ele fala de super heróis que fazem isso."

    show rascunho
    with dissolve
    "Na escola, você brinca com blocos de empilhar e um colega seu participa. Depois você está rabiscando o caderno enquanto a professora dá matéria"
    "Na volta para casa com seu pai. Continua pensando se poderia voar como os pássaros"
    "Você janta e depois assiste com seu pai um desenho. Cai no sono e ele te leva para cama"

    scene black
    with dissolve
    with fade
    scene quarto-porta-aberta
    with dissolve

    p "Opa, vamos acordando. É um novo dia"

    scene quarto-porta-fechada
    with dissolve

    "Você segue a rotina de se arrumar, tomar café da manhã e ir para a escola"

    scene fundo:
        blur 40
    show cachorrinho at center:
        zoom 0.7
        yalign 0.5
    with dissolve

    "No caminho da escola, você vê um cachorro fofo. Você faz carinho e continua o resto do caminho empolgado"
    v "Pai, olha o cachorro! Ele é tão fofinho!"
    v "Podemos ter um? Por favor?"
    p "Hm, vamos ver. Talvez possamos adotar um cachorro no futuro. Mas ver isso mais para frente, tá bom?"
    v "Tá bom, pai! Obrigado!"

    scene fundo
    with dissolve

    show henry at center:
        zoom 2.5

    "Ao chegar na escola, você encontra Henry, seu amigo de classe e se aproxima dele"
    v "Oi, Henry. Você tem um cachorro em casa?"
    h "Olá. Sim, eu tenho um cachorro filhote chamado Max. Ele é muito brincalhão!"
    v "Jura? Que bacana. Você pode me mostrar ele algum dia?"
    h "Claro! Podemos brincar juntos com ele em um final de semana."
    "Derrepente, alguém esbarra em você e você cai no chão" 

    scene fundo
    with dissolve
    with vpunch
    with hpunch

    "Você ralou o joelho e começou a chorar..."

    play music "audio/music-tensão.mp3"

    show desconhecida
    with dissolve

    "Você emotivo mostra a língua para a crinça que esbarrou em você. Henry te ajuda a levantar"
    d "Ei, cuidado por onde anda"
    "Ela revirou os olhos e saiu andando"
    scene fundo
    with dissolve
    "Então, você decide avisar a professora. Você fica cansado e com tremores devido a situação"

    with vpunch
    with hpunch

    "Você resolve lavar o machucado e por um curativo"
    show desconhecida
    with dissolve
    "De repente, a garota aparece novamente. Ela te encara"
    d "Oi, me desculpa por ter esbarrado em você. Eu não queria te machucar"
    "Você se sente confuso"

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
            
    scene fundo
    show henry at center:
        zoom 2.5
    with dissolve

    h "A professora deve ter falado com ela"
    v "Acho que sim, assim evita problemas..."

    scene cozinha3
    with dissolve

    "Você volta para casa e no jantar, você conversa com seu pai sobre o que aconteceu na escola. Ele te dá conselhos sobre como lidar com situações difíceis e como ser gentil com os outros"
    p "Filho, é necessário ter paciência com as pessoas "
    p "Mas fico contente que está tudo bem agora. Fico admirando que vocês tenham se resolvido rápido."
    p "Na minha época, eu não tinha essa maturidade. Facilmente eu teria me metindo em encrencas. Fico feliz que você tenha aprendido a lidar com isso"
    p "Qualquer coisa, estou aqui sempre que precisar"

    scene quarto-porta-aberta
    with dissolve

    p "Bem, já que jantamos está na hora de dormir, bom descanso"
    v "Boa noite, papai. Até amanhã"
    p "Boa noite, filho"

    scene black
    with fade
    scene quarto-porta-aberta
    show manchas
    with dissolve

    play music "audio/music-strange.mp3"

    "Você acorda com alguns rúidos e quando olha para a porta não sabe direito o que vê"
    v "{shader=jitter:u__duration=5.0:u__individual=1}UM MONSTRO! PAI, SOCORRO{/shader}"

    play sound "audio/coração-batendo.mp3"

    "Você fica horrorizado seu coração acelera, e você começa a tremer"
    "A figura vai até você. Você se assusta e foge. Você grita e chora"
    "Ele te pega"

    scene black
    with fade
    scene fundo:
        blur 40
    show manchasSo
    with dissolve

    play music "audio/music-nostalgico.mp3"
    stop sound

    "Você acorda e percebe que está em um hospital. Um médico fala com seu pai"
    p "{static} O que você acha {/static} {blackout} que ele tem {/blackout}? "
    d "{static} Bem, acho que ele pode sofrer {/static} {blackout} de um tipo diferente de psicose {blackout}"
    p "{static} Ele vai ficar {/static} {blackout}bem? Me diz que sim{/blackout}{static}?{/static}"
    d "{static} Pelo que sabemos, é uma condição crônica e {/static} {blackout} pode piorar drasticamente em caso de estresse{/blackout}"
    
    "Você se sente cansado e confuso. Passando um tempo você toma alguns comprimidos. E as manchas da sua visão vão diminuindo. Então, vocês voltam para casa" 

    scene cozinha3
    show filtro
    with dissolve
    
    p "Que tal você desenhar um pouco filho? Vou preparar um lanchinho"
    v "Tá bom"

    scene rabiscoMonstro 
    show filtro
    with dissolve
    "Você pega alguns lápis e sai rabiscando em uma folha. Você pensa no que viu, sente-se com medo. Faz desenhos cada vez mais coloridos" 

    scene cozinha3
    show filtro
    with dissolve
    
    "Minutos depois o lanche está pronto e vocês comem juntos"
    p "Como você está se sentindo agora, filho?"
    v "Err, bem, eu acho... Mas eu estou com medo. Pai, por que o monstro veio me pegar?"
    p "Olha, filho, você apresenta uma condição peculiar que afeta sua visão"
    p "Assim, você acaba por ver coisas distocidas, por agora, os monstros não vão aparecer"
    v "Mas vou ficar bem??"
    p "Sim, vai ficar tudo bem. Eu estou aqui"
    p "Descanse um pouco"
    "Assim, ele segue para seu escritorio para trabalhar. Você segue assistindo desenhos até o anoitecer"
    "Mais tarde ele lê uma historinha para você e você cai no sono"

    scene black
    with fade
    scene quarto-porta-aberta
    show filtro
    with dissolve  

    "É um novo dia e está ensolarado lá fora"
    "Você se arruma, toma café da manhã e vai para a escola"

    scene fundo:
        blur 40
    show filtro
    with dissolve
        
    "Mas, seu pai fica conversando com a professora. Eles parecem preocupados."
    "Então, você observa outras crinças brincando antes da aula iniciar"
    v "Quero brincar também"
    "Não muito depois você olha para a natureza próximo a você e uma crinça te chama"

    scene fundo
    show filtro
    play music "audio/music-relax.mp3"
    show lin at center:
        zoom 2
    with dissolve

    
    d " Ei, o que você está fazendo aí?"
    v "Eu não sei. Estou esperando meu pai para se despedir"
    d "Você quer ver as flores comigo enquanto isso?"
    v "Claro"
    d "E qual é o seu nome?"
    v "Finn, e o seu?"
    l "Lin"
    scene fundo
    show flores
    show filtro
    with dissolve
    "Ela sai na frente e você a segue logo atrás. E acham flores das mais diversas cores, azuis, vermelhas, amarelas. Vocês ficam admirados"
    "Mas o tempo passa e a professora chamam vocês para a sala de aula"

    scene fundo:
        blur 40
    with dissolve
    show filtro

    "Você então corre para se despedir de seu pai"
    
    scene rascunho
    show filtro
    with dissolve
    "Você presta atenção na aula, mas você acha que é entendiate. Então, começa a rabiscar em seu caderno"

    menu:
        "Dormir":
            
            v "Estou cansado. Vou dormir um pouco"
            with fade
            "Você fecha os olhos e adormece por alguns minutos"

            scene fundo:
                blur 40
            show filtro

            "Quando acorda, percebe que a aula acabou e todos estão saindo da sala"
            "Você ainda se sente sonolendo após a aula e ao chegar em casa, já se sente mais disposto. Assim, você fica animado para ouvir mais histórias"
            p "Filho, hoje estou muito ocupado e cansado, não vai dar para ouvir historinhas hoje, fica para a próxima"
            "Você fica cabisbaixo com a resposta, mas aceita"

        "Prestar atenção na aula":
            "Vou tentar entender a matéria"
            "Você acaba por entender o conteúdo da aula e se com base no que aprendeu, faz uma carta para seu pai"
            
            jump carta

    "Então, vocês jantam habitualmente e deitam para dormir"

    label aniversario:
        scene black
        with fade
        scene quarto-porta-fechada
        show filtro
        with dissolve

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
        scene 3
        show filtro
        with dissolve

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
        jump café


    label celular:
        "Você levanta rapidamente e corre para procurar seu pai"

        scene cozinha3
        show filtro
        with dissolve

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
        scene fundo
        show filtro
        with dissolve
        show toys
        
        "Você fica animado e vai para a sala brincar com as pelúcias"
        p "Filho, já tomou seu remédio?"
        v "Não, daqui pouco eu tomo"
        p "Não vai esquecer, viu"

        scene fundo:
            blur 40
        show filtro
        with dissolve
        

        "O tempo passa. E na escola, a professora fala de um projeto de jardim. E vocês vão plantar mudas de plantas. As crianças se divertem. Acham algumas lagartas e mudas já plantadas"
        "No caminho de casa"

        show pai1

        v "Pai, você não sabe, fiquei plantando pequenas mudas de plantas"
        p "E como foi?"
        v "Foi incrível, tinha também várias borboletas"
        p "Uau, que bacana"

        "Ao chegar em casa vocês jantam, e ele conta uma história de dormir, você ficou animado, então ele termina e sai do quarto"

        scene quarto-porta-fechada
        show filtro
        with dissolve

        "Mas você não consegue dormir. Você fica olhando para a parede pensando em ter um [presente]. Quão legal seria ter isso. Quando você se vira. Você vê algo estranho na escuridão"

        scene quarto-porta-fechada
        show filtroPior
        show monstro
        with dissolve
        play music "audio/music-strange.mp3"
        
        "É uma pelúcia... Mas diferente. Ele fica com olhos vermelhos. E fica maior. É assustador. Você fica agitado, com o coração batendo e a visão piorando. Você começa a soar frio"

        play sound "coração-batendo.mp3"

        menu:
            "Fingir dormir": 
                $ peluciaNoFundo = "Fingir dormir"
                play sound "coração-batendo.mp3"
                "Você soa frio, treme de medo"
                with vpunch
                with hpunch

                "{shader=jitter:u__duration=5.0:u__individual=1}Fica calmo, respira{/shader}. Você pensa e fica repetindo em sua mente"
                "Você fecha os olhos com força e se recusa a abrir, ficando de costas para as pelúcias"
                "E cobre os ouvidos, pois cada barulho te assusta ainda mais"
                stop sound
                "Depois de longos minutos, devido ao nervoso e cansaço, você adormece"
                scene quarto-porta-fechada
                show filtroPior
                with dissolve
                "Mas de manhãzinha, você acorda e vai pedir para dormir com seu pai"
                jump sabado                
            
            "Pedir ajuda":
                $ peluciaNoFundo = "Pedir ajuda"

                play sound "coração-batendo.mp3"
                "Você fecha os olhos com força e grita:"
                v "{shader=jitter:u__duration=5.0:u__individual=1}PAI! PAI! SOCORRO, VEM AQUI{/shader}"
                "Ele chega rapidamente"

                scene fundo
                show filtroPior
                show pai
                with dissolve

                p "O que aconteceu? Tá tudo bem?"
                "Ele fica visivelmente preocupado. E você começa a chorar"
                v "{shader=jitter:u__duration=5.0:u__individual=1} Ali, era um monstro. Ele é assustador {/shader}"
                v "{shader=jitter:u__duration=5.0:u__individual=1} Tira ele daqui, tira ele{/shader} "
                p "O Sr. Estrela? Vou levar ele"
                v "{shader=jitter:u__duration=5.0:u__individual=1}Pai, não vai embora{/shader}"
                p "Não vou a lugar algum. Você vai dormir comigo"
                p "Calma, vai passar"
                stop sound
                "Ele te abraça e vocês vão dormir"
                "Você ainda demora a dormir, mas conforme se acalma o sono vem"
                jump sabado

    label sabado:
        with fade 
        play music "audio/music-start.mp3"
        scene fundo:
            blur 40
        show filtroPior

        "Você acorda sonoleto e meio cansado"
        v "Finalmente sábado!"
        v "Está próximo, enfim"

        show pai1

        p "Animado, hein?"
        v "Pronto? Vamos, vamos. Quero chegar logo ao parque"
        "Vocês tomam um café da manhã reforçado. Se arrumam para visitar o parque"
        "Chegando lá, começa a montar um castelo de areia"
        v "Olha, pai! Estou criando um reino"
        p "Ora, tá mandando bem"
        p "Vai criar uma cidade também?"
        v "Ainda não, tenho que deixar o castelo maior"
        "Além disso, brincam de super herói e de futebol"
        "De tarde, depois de toda diversão, você gastou tanta energia que ficou cansado, então relaxa assitindo desenhos animados"
        "Então, cai no sono. Enquanto isso, seu pai fica organinzando umas coisas como a janta"
        "De noite ele chama você"

        scene cozinha2
        show filtroPior
        with dissolve

        p "Filho, vamos jantar!"
        "Você chega rapidamente na mesa"
        p "A janta de hoje será algo diferente"
        v "Hmm, o que será?"
        p "A janta de hoje será pizza de queijo!"
        v "Oba! Pizza! Pizza!"
        "Enquanto comem vocês conversam"
        p "E os desenhos? Como tem indo?"
        v "Ah, tenho desenhado às vezes nas aulas e em casa"
        v "Mas ainda quero desenhar mais"
        p "Isso aí, meu grande artista"
        p "Mas não deixe de prestar atenção na sala de aula"

        "Vocês terminam de jantar e vão deitar para dormir"

        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-fechada
            show filtroPior
            with dissolve
        else:
            scene monstroFechado
            show filtroPior
            with dissolve
        
        v "Ainda sinto um pouco de medo de algo acontecer na hora de dormir, mas acho que vai ficar tudo bem"

        scene black
        with fade
        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-fechada
            show filtro
            with dissolve
        else:
            scene monstroFechado
            show filtro
            with dissolve

        play music "audio/music-aniversario.mp3"
        
        
        p "Parabéns para você, nessa data querida, muitas felicidades e muitos anos de vida!"
        p "Como está meu aniversariante?"
        v "Estou feliz :D"
        p "Aqui está seu [presente]"

        if presente == "cachorro":
            jump presente_cachorro
        else:
            jump presente_celular

    label presente_cachorro:
        with dissolve
        scene fundo
        show filtro
        show bob at center:
            zoom 2

        play music "audio/music-start.mp3"

        v "UAU"
        v "Não acredito! É um cachorrinho"
        v "Era tudo que eu queria!"
        "Diz isso acariciando o cachorro"
        v "Te amo, pai"
        p "Também te amo, filho"
        p "E então? Já pensou em um nome?"
        v "Que tal, Bob?"
        p "É um bom nome"
        p "Então, Bob, bem-vindo a família"
        b "Au au"
        "Então, riram juntos"
        p "Vamos tirar uma foto"
        p "Sorria"
        p "Pronto"
        p "Depois vamos comprar uma coleira com seu nome, Bob"
        p "Aproveitando, vamos comer um pouco"
        p "Já preparei o pote de ração do Bob"
        "Você desce com pressa as escadas"
        scene cozinha2
        with dissolve
        show filtro
        v "Nossa, a decoração está fascinante" 
        "Bob acompanha seu andar pela casa"
        p "Temos algumas opções. Escolha sabiamente"
        p "Você prefere de café da manhã doce ou salgado?"

        menu:
            "Doce":
                p "Certo, temos cookies de chocolate"
                p "Quantos você quer?"
                v "Três! Depois eu como mais, ao longo do dia"
                p "Espertinho"
                "Depois de muita alegria comendo doces, ambos ficam satisfeitos"
                
                if presente == "cachorro":
                    jump festaBob
                else:
                    jump festa


            "Salgado":
                p "Então, temos torta de frango"
                p "Você quer um ou dois pedaços?"
                v "Dois! Acho que é o suficiente para eu ficar safisfeito"
                p "Certo, aqui está"
                "Depois de bons momentos vocês terminam de se alimentar"
                if presente == "cachorro":
                    jump festaBob
                else:
                    jump festa

    label festaBob:
        with dissolve
        show filtro

        play music "music-relax"

        v "Pai, alguém mais vai vir?"
        p "...Olha, porque não vamos fazer uma competição? "
        v "Uma competição?"
        p "Sim, vamos desenhar"
        p "Quem desenhar o Bob primeiro, ganha"
        p "Com direito a maior parte do bolo de aniversário"
        v "Hmm, aceito! Vamos começar"

        "Então, vocês pegam lapís e borracha"

        p "3...2...1!"
        "Rabiscam e rabiscam por alguns minutos"
        v "TERMINEI!"
        p "Deixe-me ver como está essa obra de arte"

        scene fundo
        show rabiscoBob at center:
            zoom 2
            yalign 0.3
        with dissolve

        p "Espera, isso não é um desenho. É uma foto do Bob de tão cabrichado"
        v "Obrigado, pai"
        scene cozinha2
        show filtro
        with dissolve
        v "Agora que tenho metade do bolo, posso levar para a escola?"
        v "Quero compartilhar com meus amigos"
        p "Claro que pode"
        v "Oba!"

        p "Achei uma ótima ideia, filho"
        p "E agora que temos um novo membro na fámilia, ele pode dormir no seu quarto"
        v "E também posso passear com ele"
        p "Só toma cuidado, para ele não morder seus brinquedos"
        v "Tá bom, né, Bob"
        b "Au au"

        p "Agora, vamos ao bolo de chocolate"
        v "Vamos cortar em muitos pedaços, então, já separo para levar amanhã"
        "Assim, seguem aproveitando esse especial dia"

        "Posteriormente, devido ao calor do dia, enchem uma piscina pequena para aliviar a temperatura"

        v "Pai, o Bob pode entrar?"
        p "Molha ele só um pouquinho para refrescar"

        "Até a noite foi pura diversão, foram dormir cedo, pois estavam esgotados de tanto brincar"
        
        scene black
        with dissolve
        with fade 
        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-aberta
            show filtro
            with dissolve
        else:
            scene monstroAberto
            show filtro
            with dissolve

        p "Bom dia! Como foi a primeira noite com o Bob?"
        v "Foi bemm, descansei como nunca"
        p "Veja, ele vai te proteger agora, não precisa ter medo de nada"
        v "Sim! Agora sou imbatível com o Bob"
        p "Viu,  vai dar tudo certo"
        p "Vamos se arrumando"
        v "Já vou"
        p "Vamos lá, Bob"

        "Você se arruma, enquanto Bob já está na cozinha aproveitando a refeição dele"
        "Você desce as escadas animado"

        scene cozinha2
        show filtro
        with dissolve

        p "O café já está pronto"
        p "Não esquece de tomar o remédio e pegar os bolos para seus amigos"
        v "Não se preocupe, já guardei os pedaços de bolo e tomei o remédio"

        scene fundo:
            blur 40
        show filtro
        
        "Então, terminam tudo e saem para a escola"
        p "Vamos comprar a coleira para o Bob no caminho"

        "Vocês entram em um loja e compram a coleira"
        show pai2 
        with dissolve
        p "Pronto, agora está charmoso de coleira"
        v "Ele é muito engraçado, ele fica curioso com as outras pessoas e fica cheirando tudo"
        p "Bem, tudo é novo para ele"
        p "Chegamos"
        v "Pai, você pode esperar um pouco?"
        p "Hmm, claro. Mas por qual motivo?"
        v "Quero mostrar o Bob para o Henry"
        p "Então, chama ele"

        scene fundo:
            blur 40
        show filtro

        "Você vai para o patio procurando o Henry"
        scene fundo
        show bob at center:
            zoom 2
            yalign 0.3
        with dissolve
        
        p "Então, Bob. Está se divertindo?"
        b "Au Au! Au!"
        "Ele fica fazendo carinho na cabeça " 
        show filtro
        with dissolve
        "Quando você chega, Bob já está de barriga para cima"

        v "Voltei!"
        v "Henry, esse é o Bob"
        h "Olá, senhor Steve. Oii, Bob"
        h "Que gracinha"
        "Henry se aproximou para fazer carinho, Bob cheirou ele e deixou se aproximar"

        p "Então, está dando a hora, vão entrando"
        v "Aff, mas já? Tchau, pai. Tchau Bob"
        h "Tchau"
        scene fundo
        show bob at center:
            zoom 2
            yalign 0.3
        with dissolve
        p "Hora de voltar. Não fique triste Bob, ainda vamos se divertir muito"
        b "Au"
        
        scene fundo
        show filtro
        show henry at center:
            zoom 2
            yalign 0.5
        with dissolve
        "Na aula, você fica fazendo uma atividade enquanto conversa com o Henry"

        h "Agora sempre teremos companhia, com o Max e Bob"
        h "O meu sabe dar patinha, já"
        h "Você vai ensinar o seu?"
        v "Acho que sim, parece divertido"
        h "E muito"
        "Conversa vai e vem. O intervalo chega e você entrega o bolo para o Henry"
        v "Henry, toma aqui"
        v "É da minha comemoração de aniversário"
        h "Opa, não esperava por isso. Muito obrigado"
        v "De nada :)"
        v "Vou indo nessa"
        h "Espera, feliz aniversário"
        v "Obrigada"
        h "Até"
        scene fundo
        show filtro
        "Você se afasta do local indo em outra direção"
        v "Hmm, onde será que a Lin está?"
        "Você fica explorando a escola a procura dela"
        "Por sorte, você acha ela na biblioteca"
    
        show lin at center:
            zoom 2
            yalign 0.5
        show filtro
        with dissolve
        v "Oie, Lin"
        l "Oi"
        v "Então, eu tive uma comemoração do meu aniversário lá em casa"
        v "E eu trouxe um pedaço de bolo para você"
        l "Uau, obrigada. Não precisava"
        v "Não se preocupe"
        l "E como foi a festa?"
        v "Eu recebi de presente um cachorro filhote"
        v "Chamei ele de Bob, eu amo ele"
        l "Uau, que divertido ^w^"
        l "Eu tenho uma gatinha, chamada de Atena"
        l "Já é grande, mas uma ótima companhia"
        v "E o que você está lendo?"
        l "Estou lendo uma crônica"
        v "Olha, eu conheço essa, meu pai lê para mim"
        l "Bacana, né"
        v "Demais, aproveite o bolo e a leitura"

        scene fundo 
        show filtro
        show henry at center:
            zoom 2
            yalign 0.5
        with dissolve

        "Você volta para brincar com o Henry, assim tendo a sensação que o intervalo acabou rápido"
        h "Então, agora que temos nossos pets, que tal a gente passear com eles esse sábado?"
        v "Claro, vai ser muito interessante"
        v "Você já tem algum brinquedo para cachorro?"
        h "Sim, tenho algumas bolinhas para ele morder e uma casinha grande para ele também"
        v "Hm, ainda tenho que pensar nisso"

        scene fundo
        show filtro
        show bob at center:
            zoom 2
            yalign 0.5
        with dissolve
        "De volta em casa, você brinca um pouco com Bob assim que o vê"
        "Ele te recebe pulando em suas pernas e balançando o rabinho"
        v "Opa, amigão"
        v "Estava com saudade? Fiquei esperando o dia inteiro para te ver"
        "Diz isso enquanto faz carinho"

        scene fundo
        show pai1
        show filtro
        with dissolve
        p "Chegou, filho, foi tudo bem hoje?"
        v "Claro, foi uma maravilha"
        v "Eu estava conversando com o Henry, se podemos sair juntos para o parque sabádo junto com nossos cachorros"
        p "Bacana, marca um horário com ele, pode ser no parque que geralmente vamos"
        v "Certo. Estou com uma fome hoje"
        p "Já tá hora de comer mesmo"

        scene cozinha2
        show filtro
        with dissolve

        "Na janta vocês comentam do que precisam comprar para o Bob"
        p "Ele ainda tá se adaptando, cheio de energia"
        v "Realmente, daqui a pouco vai começar a morder o chinelo"
        v "Terminei a refeição, vou tentar estudar um pouco"
        v "Vamos Bob"
        "Ele ouve e sobe junto com você"

        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-fechada
            show filtro
            with dissolve
        else:
            scene monstroFechado
            show filtro
            with dissolve

        "Assim, você estuda por um tempo com seus livros"
        "E adormece com seu cachorro ao lado"
        
        jump terca

    label  presente_celular:
        scene fundo
        with dissolve
        show filtro
        
        show cell at center:
            yalign 0.5

        play music "audio/music-start.mp3"

        v "QUE INCRÍVEL!"
        v "Não acredito. Achei que não iria ter um de presente"
        p "Não é o modelo mais recente, mas ainda está na moda"
        v "Sem problemas, é o que eu mais queria"
        "Você abraça forte seu pai"
        p "Opa, fico feliz que gostou"
        p "Como vai aproveitar seu presente?"
        v "Já sei! Já podemos tirar uma foto para marcar esse momento!"
        "Seu pai gasta uns minutos te ensinando a ligar e configurar o dispositivo"
        p "Prontinho, tire a foto"
        v "Tô ajustando o ângulo. Pronto! Foto tirada"
        v "Vamos tirar outras! Faça uma careta!"
        v "Agora, vou gravar como está sendo meu dia"
        v "Quero lembrar disso para sempre"
        p "Bem, antes de fazer um diário digital, precisamos comer"

        scene cozinha2
        show filtro
        with dissolve

        "Vocês descem as escadas em direção a cozinha"
        p "Agora, você tem escolher com cuidado, o que você prefere"
        p "O prato servido do dia será salgado ou doce?"

        menu:
            "Doce":
                p "Certo, temos cookies de chocolate"
                p "Quantos você quer?"
                v "Três! Depois eu como mais, ao longo do dia"
                p "Espertinho"
                "Depois de muita alegria comendo doces, ambos ficam satisfeitos"
                
                if presente == "cachorro":
                    jump festaBob
                else:
                    jump festa

            "Salgado":
                p "Então, temos torta de frango"
                p "Você quer um ou dois pedaços?"
                v "Dois! Acho que é o suficiente para eu ficar safisfeito"
                p "Certo, aqui está"
                "Depois de bons momentos vocês terminam de se alimentar"
                if presente == "cachorro":
                    jump festaBob
                else:
                    jump festa

    label festa:
        with dissolve
        show filtro
        play music "music-tensão.mp3"

        p "Filho, antes de comermos bolos e outros doces"
        p "Qual desejo você faria na hora de sobrar a vela?"
        v "Não sei...Deixe-me pensar"
        v "...Acho que seria para essa condição dos meus olhos, ser curada"
        p "Isso ainda te assusta, não é?"
        p "Bem... Quando algo te assutar, pode chamar por mim, mas se possível tente combater eles, mande-os embora"
        p "Você é forte, eles vão ter medo de você"
        v "Mas dá muito medo"
        v "Eles são assustadores"
        p "Eu sei, mas vai ficar tudo bem"
        v "Certeza?"
        p "Sim, vamos fazer com que fique tudo bem"
        p "Agora, para relaxar, vamos assistir um pouco"
        "Ele vai fazer pipoca que dura alguns minutos"
        p " Tudo pronto? Vamos assistir aquele desenho que você gosta, do menino em uma aventura com seu cachorro"
        "No meio de tantos acontecimentos, você adormece"

        with fade
        scene fundo:
            blur 40
        with dissolve

        "Mas no fim, estão ambos roncando"

        "Seu pai acorda no susto, suando. Era um pesadelo"
        "De qual tipo? Bem, eram doces lembranças do nascimento de Finn, mas algo deu errado"
        "Ele ainda lembrava dela, sua mãe. Querida Elen..."

        show pai2
        with dissolve
        play music "music-relax.mp3"

        p "Ah, está muito quente hoje"
        p "Já sei"
        "Ele vai mexer em algumas coisas até tudo ficar pronto"
        p "Acho que ficou bom"

        show filtro
        with dissolve

        p "Filho, vamos acordando"
        v "Awn...?"
        p "Aqui está sorvete com bolo"
        p "Come com calma, depois vai para o quintal, tem uma surpresa lá fora"
        "Ainda sonolento, você come o maravilhoso bolo com sorvete, seu pai está lá fora"
        v "Deixe-me ver o que tem lá fora"
        "Você chega rapidamente e se surpreende"
        v "Uma piscina! EBAA"
        "Aproveitam muito até o anoitecer"
        "Onde caem no sono de tanto se divertirem"

        scene black
        with fade
        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-aberta
            show filtro
            with dissolve
        else:
            scene monstroAberto
            show filtro
            with dissolve

        p "Vamos acordando"
        p "Tá na hora de se arrumar"

        scene black
        with fade
        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-fechada
            show filtro
            with dissolve
        else:
            scene monstroFechado
            show filtro
            with dissolve

        v "Ah... Que sono"
        v "Deixa eu ver que horas são"

        scene fundo
        show filtro
        with dissolve
        show cell at center:
            yalign 0.7

        v "São 9h ainda"
        v "Ainda tenho tempo"
        v "E essa notificação aqui? "
        v "Hmm, não conheço tanto esse app"
        v "Vou dar uma olhadinha"

        "Depois de passar 15 min hipnotizado pelo celular, seu pai, achando estranho a demora, te chama"
        p "FINN, desce para comer"
        v "Já vou"
        v "Aiai, o tempo tá voando"
        "Enfim, você termina de se arrumar e desce para a cozinha"
        scene cozinha2
        with dissolve
        show filtro
        p "Bom, a essa hora já deve estar frio o pão"
        v "Sem problemas"

        "Após se alimentarem se preparam e saem de casa"

        scene fundo
        with dissolve
        show filtro
        show pai1

        v "Pai, você costuma jogar no seu celular?"
        p "Não, é muito raro, só quando não tenho internet ou não conseguir fazer outras coisas"
        v "Mas porque não? É tão divertido"
        v "Não joga nem no computador?"
        p "Muito menos, é focado para trabalho e estudo"
        p "É extremamente importante definir o lugar de cada coisa"
        p "Se não, eu facilmente perderia a qualidade das minhas entregas e muito tempo"
        v "E como você faz para se divertir então?"
        p "Simples, além dos hobbies, o que mais me diverte é você "
        p "A experiência de te ensinar e acompanhar seu desenvolvimento, torna tudo mais divertido"

        p "Enfim, chegamos"
        v "Tchau, pai"
        p "Até mais tarde"

        scene fundo:
            blur 40
        show filtro
        with dissolve

        "Na hora da aula, você presta atenção, mas passado horas, você se desconcentra e fica tentado a mexer no celular"
        "Estava começando a ficar um barulho relatividamente alto devido a conversas aumentando"
        "Ei, gente, prestando atenção no conteúdo da aula. Disse a professora"
        "Henry te olha e se aproxima ainda sentado na própria carteira"

        scene fundo
        show henry at center:
            zoom 2
            yalign 0.5
        show filtro
        with dissolve

        h "Ei, o que você está fazendo?"
        v "Nada não. É um presentinho que ganhei"
        h "Maneiro, mas a professora vai brigar"
        v "É rapidinho"
        h "Tá, né"
        "Henry começou a rabiscar no caderno"
        "O intervalo começou"
        h "Então, qual a boa nova?"
        v "Bem, ganhei isso de presente de aniversário, agora vou aproveitar para jogar"
        h "Muito legal. Eu costumo jogar em um computador apenas. É bem provavél que não vamos conseguir jogar juntos"
        h "Se divirta, vou brincar com o pessoal. Quer vir?"
        v "No momento não, obrigada"
        v "Até mais"
        h "Até"

        scene fundo
        show filtro
        with dissolve

        "Assim, você ficou impressionado vendo postagens nas redes sociais e se divertindo em jogos casuais e de puzzle"
        "O intervalo terminou e você nem chegou a comer ou a brincar"
        "O dia se passou sem novidades"

        scene cozinha2
        show filtro
        with dissolve

        "Em casa, na janta, vocês conversam um pouco"
        p "Então, como foi seu dia?"
        v "Foi bem e o seu?"
        p "Olha, foi ótimo. Tenho conseguido lidar com muitos trabalhos de forma bem eficiênte"
        p "Cansativo, mas vale a pena"
        v "Hm"
        v "Acho que vou subir daqui a pouco"
        p "E eu vou voltar ao trabalho"
        "Então, você não demora para subir"

        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-fechada
            show filtro
            with dissolve
        else:
            scene monstroFechado
            show filtro
            with dissolve

        show filtro

        v "Esse jogo é bem legal de empilhar gatos para conseguir os pesticos"
        v "Mas eu prefiro os quais preciso cuidar de um animalzinho, como um gato ou cachorro, dar banho, petisco e muito amor!"
        v "São muito fofos"
        v "Outros minigames também me chamam a atenção, tem tanta coisa para jogar, já estou ficando perdido"
        v "Vou ver uns vídeos então..."
        "Sua hora de dormir, chega"
        v "hmmm, que sono, mas vou jogar só mais um pouquinho"
        "Sua visão começa a ficar cansada"
        "E você cai no sono"

        scene black
        with fade 
        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-aberta
            show filtroPior
            with dissolve
        else:
            scene monstroAberto
            show filtroPior
            with dissolve

        play music "music-nostalgico.mp3"

        p "Bom dia, levantando"
        v "Aahh...pai, apaga a luz"
        v "Meus olhos estão doendo"
        p "Tá tudo bem?"
        v "Aham...Só preciso dormir mais"
        p "Não sei não, você está doente?"
        p "Posso te levar ao médico"
        v "Não, eu...estou bem"
        v "Só estou cansado e com muito sono"
        p "Hmm, então levanta"
        p "Nada de faltas, as aulas mal começaram e já que tirar folga"
        v "Ah...não"
        p "Vamos, vamos. O café vai esfriar"
        "Você levanta da cama com cansaço e se arruma"
        "A única coisa que você consegue pensar é em dormir"
        "Mas você come o seu lanche e segue seu caminho para a escola normalmente"

        scene fundo
        show henry at center:
            zoom 2
            yalign 0.5
        show filtroPior
        with dissolve

        "Henry te vê e se aproxima"
        h "Opa, você está bem?"
        v "hm, eu estou, mas que com muito sono e muito exausto"
        h "Mas aconteceu algo?"
        v "Você não vai acreditar, eu amei jogar alguns joguinhos online e acabou que exagerei"
        h "Nossa"
        h "Acho que o jeito é descansar no intervalo"
        v "Também"
        "A aula começa e você em 15 minutos cai no sono"
        with fade
        "Quando você acorda, é por conta do intervalo, mas não liga e volta a descansar"
        "Henry, fica com outros amigos conversando e bricando"

        scene fundo
        with dissolve
        show filtroPior

        "Você acordou assim que o intervalo acabou"
        v "Bem...vou tentar prestar atenção"

        scene rascunho
        show filtroPior
        with dissolve
        
        v "Mas enquanto ouço, vou rabiscar no caderno um pouco"
        v "Enfim a aula acabou"
        " você diz no caminho de volta para casa"

        scene cozinha2
        show filtroPior
        with dissolve

        v "Cheguei"
        p "Opa, a janta está pronta"
        v "Certo, vou comer rapidinho"
        p "Hoje tem salada com bastante vegetais"
        v "Muito bom"
        v "Pai, você pode ler para mim hoje?"
        p "Hm, posso sim. Vai querer uma história nova?"
        v "Pode ser"

        "Após terminarem a janta, seu pai procura o livro, então, se senta em sua cama para ler "

        if peluciaNoFundo == "Fingir dormir":
            scene quarto-porta-fechada
            show filtroPior
            with dissolve
        else:
            scene monstroFechado
            show filtroPior
            with dissolve

        p "Então, inicia-se o conto sobre um jovem artista, que sempre quis deixar o mundo mais colorido"
        p "A sua jornada inícia em um busca de criar rascunhos para ter o mundo em sua melhor versão"
        p "Além disso, ele buscava fabricar a tinta perfeita"
        p "Assim, ele coletava frutas, flores e quaisquer recursos que mudessem dar cor ao mundo"
        p "Sempre em busca de novas cores, de cores mais brilhantes, mais claras e muito mais expressivas"
        p "Ele tentou se juntar a um ateliê de alta permormace para conseguir entender as técnicas de cores e composição. Porém o ateliê jamais aceitaria alguém que buscasse deixar as obras mais coloridas, sem padrão ou propósito"
        p "A perfeição era o meio e o fim para o renomado ateliê"
        v "Espera, como isso funciona?"
        p "Bem, pelo que sei o mundo ou as cores seguem padrões monocromático seguindo por rígidas regras na sua composição"
        p "Isso serviria para estabelecer ordem e beleza. Aquilo que não segue um padrão, é desorganizado e um caos"
        p "Para eles, um desleixo, isso seria inaceitável"
        p "E de mesma forma, não seria qualquer um que poderia ser um artista 'de verdade'. Afinal, se você rabisca qualquer coisa, não é arte"
        p "Assim o mais comum para crianças e iniciantes, é fazer rabiscos sem cores"
        v "Quanta regra...Vamos parar por aqui"
        p "Certo, boa noite"
        v "Boa noite, pai"

        "Assim, você pensa em jogar um pouquinho"

        scene fundo
        show filtroPior
        show cell at center:
            zoom 1.3
            yalign 0.3
        with dissolve

        v "Hmm, o que será que temos de novo?"
        v "Epa, uma mensagem?"
        d "\"Oi. Personagem maneiro\" "
        d "\"Mas... esse não vale a pena, não dá muitos pontos\" "
        v "...Que?"
        v "Outros personagens retornam mais pontos?" 
        v "Quem é esse cara, para início de conversa?"
        d "\"Aceita uma partida?\" "

        menu:
            "Ignorar":
                v "Que aleatório...Cara esquisito"
                v "Vou voltar a jogar meus joguinhos offline"

                "Você passa uns minutos jogando e depois dorme devido ao fato de passar quase a noite inteira jogando"

                jump terca


            "Aceitar proposta":
                v "\"Claro. Mas antes, quem é você?\" - mensagem enviada"
                d "\" Hm, pode me chamar de Shell. E o seu nome é qual?\" "
                v "\" Sou o Bash\" - mensagem enviada "
                d "\" Qual o seu user?\" "
                v " \" É {cthonic} 01Bash01 {/cthonic}\" - mensagem enviada"
                d " \" Beleza, já vou mandar convite\" "
                "Minutos depois, você recebe e aceita o convite no joguinho de tiro"
                "Você observa que ele joga bem"
                v "Com itens raros fica fácil se bom assim"
                "Você se diverte muito, meio desconfiado de Shell"
                v "Ás vezes parece até que ele está roubando"
                v "Atravessando paredes e bugando tudo"
                v "\" Como você faz isso, Shell? \" - mensagem enviada "
                d "\"Ah, aprendi com um conhecido meu. Ele entende dessas coisas\" "
                d "\" Eu não entendo disso, não sei explicar \" "
                d "\" Veja tutoriais e aí você vai conseguir fazer igual eu\""
                d "\" Tipo esse aqui: http://{flipped}WhatAreYouDoing?{/flipped}\""
                v "\" Tá, vou ver isso depois\" - mensagem enviada"
                v "Enfim, relaxar um pouquinho"

                jump terca

            "Recusar proposta":
                v "\"Oi, quem é você? \" - mensagem enviada " 
                v "\"E não, sem partida \" - mensagem enviada "
                d "\"Mas porque não? Não quer evoluir para pegar armas e personagens raros? \" "
                v "\"Nah, tem coisa mais interessante para fazer \" "
                v "Vou bloquear ele"
                v "Feito. Cara suspeito..."
                v "Chega por hoje, vou tirar um cochilo que estou com sono"

                jump terca

    label terca:
        with fade 
        scene black 
        with dissolve

        "Obrigada por jogar"
        "Espero que tenha aproveitado"
        "{glow} Fim {/glow}"
    return
