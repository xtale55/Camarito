# -*- coding: utf-8 -*-
"""
Conteúdo autoral técnico-científico para o compêndio sobre qualidade de água
na carcinicultura. Estruturado em capítulos com hierarquia de níveis (1=título,
2=subseção, 3=subsubseção) e parágrafos.

Síntese baseada em literatura científica consolidada sobre cultivo de Litopenaeus
vannamei (camarão branco do Pacífico) e Penaeus monodon, com referências cruzadas
às fontes recuperadas via scraping nas bases científicas indexadas.
"""

REFERENCES_INTRO = (
    "As referências abaixo correspondem aos artigos científicos, trabalhos acadêmicos e "
    "publicações técnicas recuperados por meio de busca automatizada (web scraping) "
    "realizada nas bases Europe PMC, PubMed/NCBI, Crossref e DOAJ, contemplando publicações "
    "em inglês e português sobre qualidade de água em carcinicultura, parâmetros físico-químicos, "
    "compostos nitrogenados, sistemas de cultivo (BFT, RAS, semi-intensivos), probióticos, "
    "aeração e enfermidades relacionadas à qualidade do meio aquático (WSSV, AHPND/EMS, EHP, "
    "vibrioses). A listagem está ordenada alfabeticamente pelo primeiro autor."
)


CONTENT = [
    # ============================================================
    # APRESENTAÇÃO
    # ============================================================
    {
        "level": 1,
        "title": "APRESENTAÇÃO",
        "page_break_before": True,
        "paragraphs": [
            "Este compêndio reúne, de forma sistematizada, o conhecimento técnico-científico "
            "atualmente disponível na literatura internacional sobre a qualidade de água no cultivo "
            "comercial de camarão marinho, com ênfase nas espécies Litopenaeus vannamei (camarão "
            "branco do Pacífico) e Penaeus monodon (camarão-tigre). A produção foi estruturada a "
            "partir de levantamento bibliográfico automatizado conduzido sobre bases científicas "
            "indexadas, complementado por síntese autoral que organiza, contextualiza e correlaciona "
            "os achados das fontes primárias.",

            "A carcinicultura marinha representa hoje um dos segmentos mais dinâmicos da aquicultura "
            "mundial, com produção que ultrapassa cinco milhões de toneladas anuais e movimentação "
            "econômica superior a trinta bilhões de dólares. No Brasil, o setor concentra-se "
            "principalmente na região Nordeste, com destaque para os estados do Rio Grande do Norte, "
            "Ceará, Pernambuco e Bahia, e tem se expandido também para áreas de cultivo continental "
            "com águas salobras ou salinas. O sucesso de qualquer empreendimento na atividade "
            "depende, em larga medida, do controle rigoroso dos parâmetros que definem a qualidade "
            "do ambiente aquático em que os animais são mantidos.",

            "A água é, simultaneamente, o meio fisiológico, o veículo de nutrientes, o receptor "
            "dos produtos de excreção e o palco das interações ecológicas que envolvem o animal "
            "cultivado, sua microbiota, organismos do plâncton, sedimentos e patógenos potenciais. "
            "Variações relativamente pequenas em parâmetros como oxigênio dissolvido, pH, "
            "temperatura, salinidade ou concentrações de compostos nitrogenados podem comprometer "
            "o desempenho zootécnico, a sobrevivência e a sanidade dos animais, com impactos "
            "diretos sobre a rentabilidade da produção.",

            "Os capítulos que se seguem percorrem o tema em sua totalidade técnica: começam pelos "
            "fundamentos da carcinicultura moderna e da importância da qualidade de água; avançam "
            "pelo estudo detalhado dos parâmetros físico-químicos da água; abordam exaustivamente "
            "os compostos nitrogenados e outras substâncias tóxicas relevantes; descrevem os "
            "principais sistemas de cultivo e as tecnologias atualmente disponíveis para o "
            "tratamento e manutenção da qualidade do meio; discutem as enfermidades cuja "
            "ocorrência guarda íntima relação com a qualidade da água; e fecham com diretrizes "
            "de monitoramento, biossegurança e boas práticas de manejo.",

            "Cada subtema é desenvolvido com base em literatura científica revisada por pares, "
            "incluindo artigos publicados em periódicos de alto impacto, monografias acadêmicas, "
            "manuais técnicos da Organização das Nações Unidas para a Alimentação e a Agricultura "
            "(FAO), publicações da Empresa Brasileira de Pesquisa Agropecuária (Embrapa) e "
            "documentos institucionais de universidades e centros de pesquisa especializados. "
            "Ao final do volume, o leitor encontrará a listagem completa das fontes consultadas, "
            "com identificadores digitais (DOIs) que permitem o acesso direto aos trabalhos "
            "originais sempre que estes estejam disponíveis em regime de acesso aberto.",

            "Espera-se que este compêndio sirva como ferramenta de consulta tanto para "
            "produtores rurais e técnicos de campo que necessitam de orientações práticas para o "
            "manejo cotidiano dos viveiros, quanto para estudantes, pesquisadores e profissionais "
            "que buscam uma visão integrada do estado da arte sobre o tema. O caráter bilíngue "
            "do levantamento (português e inglês) reflete o esforço de capturar o conhecimento "
            "produzido em ambos os polos científicos relevantes para a carcinicultura "
            "neotropical: a literatura brasileira e latino-americana, marcada pela experiência "
            "prática com sistemas semi-intensivos e intensivos em águas tropicais, e a "
            "literatura asiática e norte-americana, com forte contribuição em tecnologias "
            "intensivas, biossegurança e diagnóstico de enfermidades emergentes.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 1 - INTRODUÇÃO
    # ============================================================
    {
        "level": 1,
        "title": "1. INTRODUÇÃO À CARCINICULTURA E A IMPORTÂNCIA DA QUALIDADE DE ÁGUA",
        "paragraphs": [
            "A carcinicultura, como atividade comercial estruturada, consolidou-se a partir da "
            "segunda metade do século XX, inicialmente nos países asiáticos — Tailândia, China, "
            "Indonésia, Vietnã e Índia — e, posteriormente, expandiu-se de maneira vigorosa para "
            "o continente americano, com destaque para o Equador, México, Brasil e Honduras. "
            "O desenvolvimento da atividade esteve associado a dois fatores convergentes: a "
            "crescente demanda global por proteínas de origem aquática e o esgotamento progressivo "
            "dos estoques pesqueiros marinhos, que levou à substituição parcial da captura pela "
            "produção controlada em ambientes confinados.",

            "Entre as espécies cultivadas comercialmente, Litopenaeus vannamei tornou-se, ao "
            "longo das últimas três décadas, o principal protagonista da carcinicultura mundial, "
            "respondendo por mais de oitenta por cento da produção global de camarão marinho. "
            "A preferência pela espécie deve-se a um conjunto de características favoráveis ao "
            "cultivo intensivo: ampla tolerância a variações de salinidade, capacidade de "
            "crescimento rápido sob altas densidades de estocagem, hábito alimentar onívoro com "
            "boa conversão de rações comerciais, ciclo reprodutivo controlável em condições de "
            "laboratório e disponibilidade de linhagens domesticadas livres de patógenos "
            "específicos (SPF — Specific Pathogen Free) ou resistentes a patógenos específicos "
            "(SPR — Specific Pathogen Resistant).",

            "O Penaeus monodon, conhecido como camarão-tigre gigante, ocupa uma posição "
            "secundária na produção mundial atual, mas teve enorme importância histórica e "
            "permanece relevante em mercados premium devido ao seu maior porte individual e ao "
            "valor agregado superior. O domínio comercial migrou progressivamente para o "
            "L. vannamei após a década de 1990, em grande parte como consequência das devastadoras "
            "epizootias virais que afetaram o camarão-tigre no Sudeste Asiático, especialmente "
            "as causadas pelo vírus da síndrome da mancha branca (WSSV) e pelo vírus da "
            "necrose hepatopancreática infecciosa (IHHNV).",

            "No Brasil, a carcinicultura comercial iniciou-se experimentalmente nas décadas de "
            "1970 e 1980, com tentativas pioneiras envolvendo espécies nativas dos gêneros "
            "Litopenaeus e Farfantepenaeus. O salto produtivo ocorreu, contudo, a partir da "
            "introdução do L. vannamei no final da década de 1980 e da consolidação de um "
            "parque industrial de larviculturas, fábricas de rações, frigoríficos e laboratórios "
            "de diagnóstico, principalmente no Nordeste. O setor enfrentou ciclos de expansão e "
            "retração marcados por crises sanitárias — notadamente a entrada do WSSV no início "
            "dos anos 2000 e, mais recentemente, episódios de mortalidade associados ao vírus "
            "da mionecrose infecciosa (IMNV) — que demonstraram, em todas as instâncias, a "
            "centralidade da qualidade ambiental e da biossegurança no sucesso da atividade.",

            "A qualidade de água, em sentido amplo, refere-se ao conjunto de características "
            "físicas, químicas e biológicas do meio aquático que determinam sua adequação ao "
            "cultivo de organismos aquáticos. Esses atributos não são estáticos: variam ao longo "
            "do ciclo diurno, ao longo das estações, em função do regime de alimentação, da "
            "densidade de estocagem, das condições meteorológicas, da idade do viveiro e de "
            "inúmeras interações biogeoquímicas que ocorrem na coluna d'água, no sedimento e na "
            "interface entre eles. Compreender, monitorar e gerenciar essas variações é a "
            "tarefa central do técnico responsável por uma operação de carcinicultura.",

            "O conceito de qualidade de água, na prática produtiva, articula-se em três "
            "dimensões interdependentes. A primeira é a dimensão fisiológica: cada espécie e "
            "cada fase do ciclo de vida tem faixas ótimas e faixas toleráveis para cada parâmetro, "
            "fora das quais o desempenho zootécnico se deteriora — ou mesmo a sobrevivência é "
            "comprometida. A segunda é a dimensão ecológica: a água do viveiro é um ecossistema "
            "complexo, em que microalgas, bactérias heterotróficas e nitrificantes, zooplâncton, "
            "perifíton e o próprio camarão interagem em fluxos de nutrientes e energia que "
            "definem a estabilidade do sistema. A terceira é a dimensão sanitária: a composição "
            "química e microbiológica da água determina, em grande medida, a pressão de infecção "
            "a que o animal está submetido e sua capacidade de resposta imunológica.",

            "Um princípio orientador, repetidamente confirmado pela experiência prática e pela "
            "literatura científica, é o de que a maior parte das perdas produtivas em "
            "carcinicultura — sejam elas mortalidades agudas, mortalidades crônicas, redução do "
            "ganho de peso, queda da conversão alimentar ou comprometimento da qualidade da "
            "biomassa — tem, como causa primária ou contributiva, alguma forma de "
            "deterioração da qualidade de água. Mesmo nos surtos de origem infecciosa, é comum "
            "constatar que a manifestação clínica da doença foi precedida por períodos de "
            "estresse fisiológico causados por oscilações em parâmetros físico-químicos. Por "
            "essa razão, o controle ambiental constitui o pilar central de qualquer estratégia "
            "racional de manejo.",

            "A interpretação correta dos parâmetros de qualidade de água exige, antes de tudo, "
            "uma compreensão das interrelações entre eles. Oxigênio dissolvido e temperatura "
            "estão intimamente acoplados, pois a solubilidade do oxigênio na água diminui à "
            "medida que a temperatura aumenta; a temperatura, por sua vez, controla o "
            "metabolismo dos organismos e, portanto, sua demanda de oxigênio. O pH define a "
            "proporção entre formas tóxicas e não-tóxicas de amônia e gás sulfídrico, sendo "
            "também influenciado pela atividade fotossintética, pela respiração e pela "
            "alcalinidade do sistema. A salinidade regula o balanço osmótico do animal e "
            "modula, de forma indireta, a toxicidade de diversos compostos. Esses acoplamentos, "
            "que serão detalhados nos capítulos seguintes, impedem uma análise puramente "
            "compartimentalizada de cada variável.",

            "Outro ponto de partida importante é o reconhecimento de que existem padrões e "
            "limiares amplamente aceitos pela literatura para os principais parâmetros de "
            "qualidade de água em sistemas de cultivo de L. vannamei. Esses valores de "
            "referência, embora variem ligeiramente entre autores e contextos regionais, "
            "convergem para faixas similares: temperatura entre 28 °C e 32 °C; salinidade "
            "entre 15 e 30 partes por mil para máximo desempenho, com tolerância de 0,5 a 45 "
            "partes por mil; oxigênio dissolvido acima de quatro miligramas por litro como "
            "mínimo desejável; pH entre 7,5 e 8,5; alcalinidade entre 100 e 150 miligramas "
            "por litro de carbonato de cálcio; amônia total abaixo de um miligrama por litro "
            "(com fração tóxica de amônia não-ionizada abaixo de 0,1 miligrama por litro); "
            "nitrito abaixo de um miligrama por litro; e transparência de Secchi entre 30 e "
            "45 centímetros. Os capítulos específicos explorarão os fundamentos científicos por "
            "trás de cada um desses limiares e as situações em que eles devem ser ajustados.",

            "Cabe destacar, ainda, a dimensão econômica do controle da qualidade de água. "
            "Estimativas da literatura indicam que o consumo de energia elétrica para aeração "
            "pode representar entre dez e vinte e cinco por cento do custo operacional total "
            "de um viveiro intensivo de camarão. Da mesma forma, a renovação de água, a "
            "calagem, a aplicação de fertilizantes e probióticos e os procedimentos analíticos "
            "de monitoramento configuram componentes expressivos do orçamento da fazenda. "
            "Decisões equivocadas em qualquer dessas dimensões — seja por excesso (gerando "
            "custos desnecessários) ou por insuficiência (gerando perdas produtivas) — têm "
            "impacto direto sobre a margem do produtor.",

            "Finalmente, a discussão sobre qualidade de água em carcinicultura é inseparável "
            "da discussão sobre sustentabilidade ambiental. Os efluentes gerados pelos viveiros "
            "carregam quantidades significativas de matéria orgânica, nutrientes (nitrogênio "
            "e fósforo) e sólidos suspensos, com potencial de eutrofização dos corpos hídricos "
            "receptores. As tecnologias modernas — bioflocos, sistemas de recirculação e "
            "manejo integrado por bacias de sedimentação — visam, simultaneamente, melhorar a "
            "qualidade interna do meio de cultivo e reduzir o impacto ambiental externo da "
            "atividade. Trata-se, portanto, de um campo em que os interesses do produtor, do "
            "consumidor e do meio ambiente convergem em direção a práticas mais eficientes e "
            "menos poluentes.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 2 - PARÂMETROS FÍSICO-QUÍMICOS
    # ============================================================
    {
        "level": 1,
        "title": "2. PARÂMETROS FÍSICO-QUÍMICOS DA ÁGUA",
        "paragraphs": [
            "Este capítulo aborda em detalhe os parâmetros físico-químicos que, segundo a "
            "literatura consolidada, exercem maior influência sobre o desempenho do cultivo de "
            "camarão marinho. Para cada variável, apresentam-se: o fundamento bioquímico e "
            "ecológico de sua relevância; as faixas ótimas, toleráveis e críticas; os métodos "
            "de mensuração; as principais causas de variação; e as estratégias de manejo "
            "comumente recomendadas. A organização segue uma ordem que parte das variáveis "
            "mais críticas e dinâmicas — oxigênio dissolvido — para as mais estáveis e "
            "fáceis de gerenciar.",
        ],
    },

    # 2.1 Oxigênio Dissolvido
    {
        "level": 2,
        "title": "2.1 Oxigênio Dissolvido",
        "paragraphs": [
            "O oxigênio dissolvido (OD) é, sem qualquer ambiguidade, o parâmetro mais crítico "
            "da qualidade de água em sistemas intensivos de cultivo de camarão. A literatura é "
            "consensual em afirmar que mortalidades agudas em viveiros decorrem, na maior parte "
            "dos episódios documentados, de quedas bruscas de oxigênio durante a madrugada ou "
            "após eventos meteorológicos perturbadores. Diferentemente de outros parâmetros, "
            "como pH ou alcalinidade, que apresentam variações lentas e relativamente "
            "previsíveis, o OD pode despencar em questão de horas, especialmente em sistemas "
            "com elevada biomassa estocada e elevada carga de matéria orgânica.",

            "Do ponto de vista fisiológico, o oxigênio é o aceptor final de elétrons na cadeia "
            "respiratória mitocondrial dos camarões, sendo indispensável para a geração de "
            "trifosfato de adenosina (ATP) por fosforilação oxidativa. A taxa de consumo de "
            "oxigênio dos crustáceos é modulada por múltiplos fatores: temperatura, salinidade, "
            "estado nutricional, atividade locomotora, fase do ciclo de muda, idade e densidade "
            "populacional. Estudos com Litopenaeus vannamei adultos em condições de laboratório "
            "indicam taxas de consumo entre 0,3 e 0,8 miligramas de oxigênio por grama de "
            "camarão por hora, com valores mais altos em animais jovens, em temperaturas "
            "elevadas e em pós-muda recente.",

            "A capacidade da água de conter oxigênio dissolvido depende de três fatores "
            "principais: temperatura, salinidade e pressão atmosférica. A solubilidade do "
            "oxigênio diminui à medida que a temperatura aumenta — em água do mar a trinta "
            "graus Celsius, a concentração de saturação é de aproximadamente 6,4 miligramas "
            "por litro, contra 8,1 miligramas por litro a vinte graus. A salinidade também "
            "reduz a solubilidade do oxigênio: água do mar a trinta e cinco partes por mil "
            "contém aproximadamente vinte por cento menos oxigênio dissolvido em saturação do "
            "que água doce nas mesmas condições de temperatura. Essas relações implicam que, "
            "em viveiros tropicais com águas mornas e salinas, o desafio de manter níveis "
            "adequados de OD é estruturalmente maior do que em outros contextos.",

            "Em um viveiro de camarão, o oxigênio dissolvido tem três fontes principais e "
            "três sumidouros principais. As fontes são a fotossíntese fitoplanctônica (que "
            "responde, em viveiros tradicionais, pela maior parte da produção de oxigênio "
            "durante o dia), a difusão atmosférica passiva pela superfície e o aporte por "
            "sistemas mecânicos de aeração. Os sumidouros são a respiração do camarão, a "
            "respiração da comunidade microbiana e fitoplanctônica durante a noite e a demanda "
            "química de oxigênio (DQO) associada à oxidação de matéria orgânica, sulfetos e "
            "compostos reduzidos no sedimento.",

            "O padrão diurno de variação do OD em viveiros tradicionais segue um perfil "
            "sinusoidal característico: as concentrações são mínimas ao amanhecer (tipicamente "
            "entre quatro e cinco horas da manhã), elevam-se ao longo do dia conforme a "
            "fotossíntese se intensifica, atingem máximas no final da tarde (frequentemente "
            "ultrapassando dez ou mesmo doze miligramas por litro em florações intensas) e "
            "decrescem ao longo da noite até atingir nova mínima na madrugada seguinte. Esse "
            "ciclo é o motivo pelo qual a aeração suplementar em viveiros tradicionais é "
            "tipicamente acionada do final da tarde até o início da manhã do dia seguinte.",

            "Como regra geral consolidada na literatura, recomenda-se manter o oxigênio "
            "dissolvido acima de quatro miligramas por litro durante todo o ciclo. Valores entre "
            "três e quatro miligramas por litro são considerados subótimos e podem comprometer "
            "o ganho de peso e a conversão alimentar; valores entre dois e três miligramas por "
            "litro constituem condição de estresse moderado a severo; valores abaixo de dois "
            "miligramas por litro levam a redução acentuada do consumo de ração, "
            "comprometimento imunológico e início de mortalidade; e valores abaixo de um "
            "miligrama por litro tipicamente desencadeiam mortalidades em massa em poucas horas. "
            "Os limiares letais agudos para L. vannamei situam-se entre 0,5 e 1,0 miligramas "
            "por litro, dependendo da temperatura e do tamanho do animal.",

            "A relação entre oxigênio dissolvido e suscetibilidade a doenças é particularmente "
            "importante. A hipóxia crônica suprime diversas funções do sistema imune dos "
            "crustáceos — particularmente a fagocitose por hemócitos e a atividade do sistema "
            "profenoloxidase — tornando os animais mais vulneráveis a infecções oportunistas "
            "por Vibrio e outros patógenos. Pesquisas recentes demonstram que períodos "
            "intermitentes de hipóxia, mesmo de poucas horas por dia, são suficientes para "
            "aumentar significativamente a mortalidade quando os animais são desafiados com "
            "WSSV ou bactérias do gênero Vibrio. Esse achado reforça a recomendação de manter "
            "o OD em níveis estáveis e elevados, especialmente em sistemas intensivos com "
            "elevada pressão sanitária.",

            "A mensuração do oxigênio dissolvido em viveiros é realizada, na prática, por meio "
            "de sondas eletrônicas (oxímetros) que utilizam eletrodos polarográficos do tipo "
            "Clark ou, mais modernamente, sensores ópticos baseados em fluorescência luminescente "
            "(método LDO — Luminescent Dissolved Oxygen). Os sensores ópticos têm a vantagem de "
            "não consumir o oxigênio durante a medição, exigirem menos calibração e serem mais "
            "duráveis. As medições devem ser realizadas em diversos pontos do viveiro e em "
            "diversas profundidades — sobretudo próximo ao fundo, onde tendem a ocorrer as "
            "concentrações mais baixas devido à respiração bentônica. A frequência mínima "
            "recomendada é de duas medições diárias (madrugada e fim de tarde), evoluindo para "
            "monitoramento contínuo via sondas fixas em fazendas mais tecnificadas.",

            "Em sistemas intensivos modernos, especialmente os de bioflocos e de recirculação, "
            "o oxigênio é fornecido predominantemente por meios mecânicos, e a aeração deixa de "
            "ser uma 'aeração suplementar' para tornar-se 'aeração primária'. Nesses sistemas, "
            "as biomassas estocadas — frequentemente entre cem e quatrocentos camarões por "
            "metro quadrado, com biomassas finais entre dois e seis quilos por metro quadrado — "
            "exigem aportes contínuos de oxigênio que somente podem ser garantidos com "
            "equipamentos de alta eficiência. As tecnologias mais utilizadas incluem aeradores "
            "de pás (paddlewheel), aeradores tipo splash, sopradores radiais com difusores de "
            "ar de bolha fina e, em sistemas avançados, injeção de oxigênio puro a partir de "
            "geradores PSA (Pressure Swing Adsorption) ou tanques criogênicos.",

            "O dimensionamento do parque de aeração baseia-se em estimativas de demanda total "
            "de oxigênio, que devem considerar a respiração dos camarões (em função da biomassa "
            "esperada), a respiração da comunidade microbiana (especialmente intensa em "
            "sistemas com bioflocos), a respiração noturna do fitoplâncton e a demanda química "
            "de oxigênio do sedimento. Uma regra prática difundida no setor sugere a "
            "instalação de pelo menos dois quilowatts de potência de aeração por hectare de "
            "viveiro semi-intensivo com biomassa final de até quatro toneladas, escalando "
            "para oito a quinze quilowatts por hectare em sistemas intensivos de alta "
            "densidade. Sistemas de bioflocos podem requerer até trinta quilowatts por hectare.",

            "A escolha do tipo de aerador deve considerar não apenas o aporte de oxigênio, mas "
            "também o padrão de circulação gerado pelo equipamento. Aeradores de pás são "
            "eficientes em criar correntes superficiais e concentrar materiais sedimentáveis "
            "no centro do viveiro, facilitando a remoção de lodo orgânico. Difusores de fundo, "
            "embora menos eficientes na transferência de oxigênio por unidade de energia, "
            "são particularmente úteis para evitar a estratificação térmica e para manter o "
            "oxigênio no estrato bentônico, onde os camarões passam a maior parte do tempo. "
            "Sistemas mistos — pás para circulação superficial e difusores para oxigenação de "
            "fundo — são considerados ideais por muitos autores.",

            "Eventos de queda brusca de oxigênio (chamados na literatura técnica de oxygen "
            "crash events ou simplesmente crashes) são, talvez, a principal causa isolada de "
            "mortalidades catastróficas em carcinicultura. Esses eventos ocorrem tipicamente "
            "após colapsos de florações algais — quando uma grande biomassa de microalgas morre "
            "subitamente e sua decomposição rápida consome o oxigênio da coluna d'água em "
            "poucas horas. Fatores predisponentes incluem florações muito densas (transparência "
            "de Secchi abaixo de quinze centímetros), períodos prolongados de céu nublado, "
            "chuvas intensas que diluem a água e reduzem subitamente a salinidade, e variações "
            "extremas de temperatura. A prevenção combina manejo da fertilização (evitando "
            "excessos), uso de aeração de segurança e protocolos de emergência que incluem "
            "renovações parciais de água e aplicação de produtos oxidantes em casos críticos.",

            "O monitoramento contínuo de oxigênio com sondas conectadas a sistemas de "
            "automação tem se difundido nas operações de maior porte, permitindo o "
            "acionamento automático de aeradores adicionais quando o OD cai abaixo de "
            "limiares pré-definidos. Essa tecnologia, aliada a alarmes que despertam o operador "
            "de plantão, tem reduzido drasticamente a frequência de mortalidades por hipóxia "
            "noturna em fazendas modernas. O retorno sobre o investimento em automação é, em "
            "geral, rápido: a evitação de um único episódio de mortalidade catastrófica costuma "
            "pagar o sistema completo de monitoramento e automação.",

            "Em termos de manejo nutricional e zootécnico, recomenda-se cessar ou reduzir "
            "drasticamente a alimentação em períodos de oxigênio baixo, pois a digestão "
            "demanda oxigênio adicional e o consumo de ração em condições subótimas resulta em "
            "desperdício, agravamento do enriquecimento orgânico do meio e aumento da demanda "
            "química de oxigênio. A interrupção da alimentação por algumas horas em situações "
            "de baixo OD não traz prejuízo ao desempenho — pelo contrário, evita complicações "
            "sanitárias e ambientais.",
        ],
    },

    # 2.2 pH e Alcalinidade
    {
        "level": 2,
        "title": "2.2 pH e Alcalinidade",
        "paragraphs": [
            "O pH é uma medida do logaritmo negativo da concentração de íons hidrogênio (H+) "
            "em solução aquosa, sendo um indicador da acidez ou basicidade do meio. Em "
            "viveiros de camarão, o pH influencia diretamente a fisiologia dos animais — "
            "afetando a permeabilidade das brânquias, o equilíbrio osmótico e ácido-base, a "
            "atividade enzimática digestiva e o metabolismo do nitrogênio — e modula "
            "indiretamente a toxicidade de diversos compostos, sobretudo da amônia e do "
            "gás sulfídrico.",

            "A faixa ótima de pH para o cultivo de L. vannamei situa-se entre 7,5 e 8,5, com "
            "tolerância estendida entre 6,5 e 9,0 e limiares de estresse agudo abaixo de "
            "6,0 e acima de 9,5. Valores de pH dentro da faixa ótima permitem que a maior "
            "parte da amônia presente no meio permaneça em sua forma ionizada (NH4+), que é "
            "consideravelmente menos tóxica que a amônia não-ionizada (NH3), além de manterem "
            "o equilíbrio ácido-base do animal em condições fisiológicas favoráveis.",

            "Em sistemas tradicionais com fitoplâncton ativo, o pH apresenta variação diurna "
            "considerável, oscilando tipicamente entre 7,5 ao amanhecer e 9,0 ou mais ao "
            "final da tarde. Essa variação é uma consequência direta do consumo de dióxido "
            "de carbono pela fotossíntese durante o dia (que eleva o pH) e da respiração "
            "noturna que libera CO2 (que reduz o pH). A amplitude dessa variação é "
            "inversamente proporcional à alcalinidade da água: águas com alta alcalinidade "
            "apresentam menor variação diurna de pH e são, portanto, mais estáveis.",

            "A alcalinidade total da água, expressa em miligramas por litro equivalentes a "
            "carbonato de cálcio (mg/L de CaCO3), corresponde à capacidade da água de "
            "neutralizar ácidos, sendo determinada principalmente pelas concentrações de íons "
            "bicarbonato (HCO3-), carbonato (CO3 2-) e, em menor medida, hidroxila (OH-). A "
            "alcalinidade funciona como um sistema-tampão que estabiliza o pH frente a "
            "adições de ácidos ou bases — sejam estas de origem biológica (respiração, "
            "nitrificação, fotossíntese) ou externa (chuva ácida, drenagens, escapes).",

            "Para o cultivo de L. vannamei, recomenda-se manter a alcalinidade entre cem e "
            "cento e cinquenta miligramas por litro de CaCO3, sendo essa faixa associada a "
            "maior estabilidade do pH, melhor desempenho da nitrificação biológica e adequada "
            "disponibilidade de carbono inorgânico para a fotossíntese e para a calcificação "
            "do exoesqueleto dos crustáceos durante a muda. Em sistemas de bioflocos, "
            "valores ainda mais altos — entre cento e cinquenta e duzentos e cinquenta "
            "miligramas por litro — são frequentemente recomendados para suportar a intensa "
            "atividade nitrificante e o consumo de alcalinidade que ela implica.",

            "Existe uma relação estequiométrica bem definida entre a nitrificação e o consumo "
            "de alcalinidade: a oxidação biológica de um grama de nitrogênio amoniacal a "
            "nitrato consome aproximadamente 7,14 gramas de alcalinidade equivalente a CaCO3. "
            "Em sistemas intensivos com elevada carga de amônia, esse consumo pode ser "
            "muito rápido, exigindo reposição periódica de alcalinidade por meio da aplicação "
            "de produtos alcalinizantes. Os mais comuns são o carbonato de cálcio (calcita), o "
            "carbonato de magnésio (dolomita), o hidróxido de cálcio (cal hidratada), o "
            "bicarbonato de sódio e o hidróxido de sódio.",

            "Em águas com baixa alcalinidade — comuns em algumas regiões com águas "
            "continentais salinizadas ou em fontes de abastecimento com baixa dureza — a "
            "calagem prévia ao enchimento do viveiro é prática essencial. Recomenda-se a "
            "aplicação de cal calcítica ou dolomítica na base do viveiro vazio, em doses que "
            "variam de quinhentos a três mil quilogramas por hectare conforme a acidez e a "
            "necessidade de incorporação de cálcio e magnésio ao sedimento. Essa prática não "
            "apenas eleva a alcalinidade e estabiliza o pH durante o cultivo, como também "
            "favorece a mineralização da matéria orgânica residual entre ciclos.",

            "Valores de pH muito baixos — abaixo de 6,5 — costumam estar associados a "
            "sedimentos sulfídricos (presença de pirita e formação de ácido sulfúrico em "
            "drenagens ácidas), à acidificação por chuvas em viveiros com baixa alcalinidade, "
            "à descomposição intensa de matéria orgânica ou à ocorrência de blooms "
            "fitoplanctônicos seguidos de colapso. Os efeitos sobre os camarões incluem "
            "inibição do crescimento, perturbações iônicas, aumento da toxicidade de metais "
            "pesados solubilizados em condições ácidas e, em casos extremos, mortalidade "
            "por desequilíbrio osmótico.",

            "Valores de pH muito altos — acima de 9,0 e particularmente acima de 9,5 — "
            "ocorrem tipicamente em viveiros com florações fitoplanctônicas muito intensas "
            "no final da tarde. Nessas condições, a fração não-ionizada da amônia aumenta "
            "exponencialmente, elevando a toxicidade do nitrogênio amoniacal total. Estudos "
            "experimentais mostram que, com pH 9,0 e temperatura 30 °C, cerca de 8% do "
            "nitrogênio amoniacal está na forma de NH3, ao passo que com pH 7,5 nas mesmas "
            "condições essa fração cai para menos de 1%. A correlação entre pH elevado e "
            "intoxicação por amônia em viveiros mal manejados é, portanto, um fenômeno "
            "bem documentado.",

            "A mensuração do pH em campo deve ser realizada com peagâmetros eletrônicos "
            "regularmente calibrados com soluções-tampão padrão (tipicamente em pH 4,0 e "
            "7,0). Métodos colorimétricos por fitas reativas, embora menos precisos, podem "
            "ser úteis para verificações rápidas. A medição da alcalinidade total é "
            "realizada por titulação com ácido sulfúrico ou clorídrico padronizado até o "
            "ponto de viragem do indicador (geralmente alaranjado de metila), procedimento "
            "que pode ser conduzido em laboratórios simples de fazenda com auxílio de kits "
            "comerciais.",

            "O manejo prático do pH em viveiros baseia-se em três pilares: estabilização da "
            "alcalinidade (via aplicações periódicas de calcário e bicarbonato), controle da "
            "fertilização (evitando excessos que gerem florações instáveis) e ajustes "
            "pontuais de pH em situações críticas. Em viveiros com pH baixo crônico, doses "
            "fracionadas de cal hidratada (cinco a vinte quilogramas por hectare) podem ser "
            "aplicadas com cautela, sempre durante o dia e idealmente em períodos de menor "
            "atividade biológica, evitando-se aplicações concentradas que provoquem "
            "elevações abruptas. Em viveiros com pH alto, manejos para reduzir a biomassa "
            "fitoplanctônica (renovações de água, redução da fertilização, sombreamento "
            "parcial) costumam ser mais eficazes que a tentativa de acidificação química, "
            "que carrega riscos significativos.",
        ],
    },

    # 2.3 Temperatura
    {
        "level": 2,
        "title": "2.3 Temperatura",
        "paragraphs": [
            "Os camarões são animais pecilotérmicos, ou seja, sua temperatura corporal "
            "acompanha a temperatura do meio em que vivem. Como consequência, todas as taxas "
            "metabólicas — respiração, alimentação, crescimento, muda, atividade enzimática "
            "digestiva, função imunológica — são profundamente moduladas pela temperatura "
            "da água. Variações relativamente pequenas de temperatura têm efeitos "
            "amplificados sobre o desempenho zootécnico, e a literatura sobre o tema é "
            "extensa e consistente.",

            "Para Litopenaeus vannamei, a faixa de temperatura considerada ótima para "
            "crescimento situa-se entre 28 °C e 32 °C, com pico de desempenho zootécnico "
            "geralmente reportado em torno de 30 °C. Abaixo de 26 °C, o consumo de ração e "
            "o ganho de peso diminuem progressivamente; abaixo de 22 °C, observa-se redução "
            "drástica do metabolismo e elevação da suscetibilidade a doenças virais como o "
            "WSSV (cuja virulência aumenta paradoxalmente em temperaturas moderadamente "
            "baixas, entre 22 °C e 28 °C); abaixo de 18 °C, o animal entra em torpor; e "
            "abaixo de 15 °C podem ocorrer mortalidades agudas. No outro extremo, temperaturas "
            "acima de 34 °C aumentam o estresse oxidativo, elevam o consumo metabólico e "
            "reduzem a saturação de oxigênio dissolvido, ampliando os riscos de mortalidade.",

            "O efeito da temperatura sobre o metabolismo dos camarões pode ser descrito pelo "
            "coeficiente Q10, que representa o fator pelo qual a taxa de uma reação "
            "biológica é multiplicada para cada aumento de dez graus Celsius. Para a "
            "respiração de camarões peneídeos, o Q10 é tipicamente próximo de 2,0 a 2,5 "
            "dentro da faixa fisiológica normal, o que significa que um aumento de 30 °C para "
            "32 °C aumenta o consumo de oxigênio em aproximadamente 15 a 20%. Essa "
            "informação tem implicações práticas importantes para o dimensionamento da "
            "aeração e para o cálculo da capacidade suporte do sistema.",

            "A relação entre temperatura e doenças é particularmente importante em "
            "carcinicultura e merece atenção específica. Como mencionado, o WSSV tem maior "
            "virulência e replicação em temperaturas moderadamente baixas; assim, períodos "
            "de outono e inverno, especialmente em regiões subtropicais, configuram janelas "
            "epidemiológicas de maior risco. Por outro lado, infecções por Vibrio "
            "parahaemolyticus (causador da AHPND/EMS) tendem a ser mais agressivas em "
            "temperaturas elevadas, sobretudo acima de 30 °C, condições em que a "
            "multiplicação bacteriana é favorecida e o estado imunológico do animal pode "
            "estar comprometido pelo estresse térmico.",

            "A estratificação térmica é um fenômeno relevante em viveiros profundos (acima "
            "de 1,5 metros) sem aeração adequada. Durante o dia, a água superficial se "
            "aquece pelo aporte de radiação solar, formando-se um gradiente vertical em que "
            "a água quente e menos densa permanece em cima, enquanto a água mais fria e "
            "densa se acumula no fundo. Em locais com aeração insuficiente, a estratificação "
            "favorece a formação de zonas anóxicas no fundo, onde se acumulam compostos "
            "tóxicos (sulfetos, amônia) e onde a matéria orgânica decompõe-se por vias "
            "anaeróbias indesejáveis. A mistura forçada da coluna d'água, especialmente "
            "durante a tarde, é essencial para prevenir esses problemas.",

            "Em regiões tropicais e equatoriais, onde a maior parte da carcinicultura "
            "mundial está concentrada, a variação anual de temperatura da água é relativamente "
            "modesta — frequentemente menor que oito graus entre o mês mais frio e o mais "
            "quente — e os ciclos de produção podem ser conduzidos durante todo o ano. Já em "
            "regiões subtropicais (sul do Brasil, norte do México, Espanha, partes da "
            "China), a variação sazonal é mais acentuada, e o cultivo concentra-se nos meses "
            "quentes, com possibilidade de cultivo em estufas (sistemas de bioflocos "
            "cobertos) durante o inverno.",

            "O choque térmico — variação rápida e ampla de temperatura — é um estressor "
            "particularmente agressivo para os camarões. Eventos como frentes frias seguidas "
            "de aquecimento, chuvas frias intensas após dias de calor, ou transferências de "
            "animais entre tanques com temperaturas distintas podem desencadear estresse "
            "fisiológico, supressão imunológica, surtos de doenças e mortalidades. A "
            "literatura recomenda que, em transferências, a variação de temperatura entre "
            "ambientes não exceda dois graus Celsius e que aclimatações progressivas sejam "
            "realizadas sempre que necessário.",

            "O monitoramento da temperatura é simples — termômetros digitais ou sondas "
            "multiparâmetro fornecem leituras precisas — e deve ser realizado pelo menos duas "
            "vezes ao dia, idealmente no início da manhã e ao final da tarde, em diversos "
            "pontos do viveiro. Em monitoramento contínuo via sondas fixas, é possível "
            "documentar o ciclo diurno completo e identificar precocemente alterações "
            "anômalas. A mensuração deve incluir a temperatura do fundo, especialmente em "
            "viveiros profundos, para detectar estratificação.",

            "Estratégias de manejo da temperatura incluem: ajuste da profundidade dos "
            "viveiros (águas mais profundas amortecem variações diurnas e sazonais); "
            "controle da renovação de água (renovações com águas frias podem ser usadas para "
            "resfriar viveiros em situações de superaquecimento); uso de coberturas "
            "(estufas plásticas ou telas de sombreamento) em sistemas controlados; e "
            "ajustes no manejo alimentar e nos cronogramas de operação para acomodar "
            "variações sazonais.",
        ],
    },

    # 2.4 Salinidade
    {
        "level": 2,
        "title": "2.4 Salinidade",
        "paragraphs": [
            "A salinidade representa a concentração total de sais dissolvidos na água, "
            "expressa em partes por mil (g/L). A composição iônica da água do mar natural é "
            "razoavelmente constante em proporção, dominada por cloreto (Cl-), sódio (Na+), "
            "sulfato (SO4 2-), magnésio (Mg 2+), cálcio (Ca 2+) e potássio (K+), com "
            "salinidade média de trinta e cinco partes por mil. Em águas estuarinas, "
            "salobras e continentais salinizadas, a salinidade total pode ser semelhante à "
            "marinha, mas a composição iônica frequentemente difere — fato com consequências "
            "fisiológicas relevantes para o camarão.",

            "Litopenaeus vannamei é considerada uma das espécies aquáticas comerciais mais "
            "eurialinas, tolerando uma extraordinária faixa de salinidade — de menos de "
            "uma parte por mil até quarenta e cinco partes por mil em condições "
            "experimentais. A faixa ótima para crescimento e sobrevivência situa-se entre "
            "quinze e vinte e cinco partes por mil, com bom desempenho mantido entre cinco "
            "e trinta e cinco partes por mil em condições adequadas de aclimatação. "
            "Salinidades abaixo de cinco partes por mil e acima de quarenta partes por mil "
            "configuram condições subótimas que exigem cuidados especiais.",

            "A regulação osmótica e iônica do L. vannamei é um campo bem estudado. A "
            "espécie é hiper-hipo-osmorreguladora: em águas de baixa salinidade, mantém a "
            "hemolinfa em concentração osmolar superior à do meio (hiperosmótica), captando "
            "ativamente íons; em águas de alta salinidade, mantém a hemolinfa em concentração "
            "inferior à do meio (hipoosmótica), excretando ativamente íons. O ponto isosmótico, "
            "em que a osmolaridade da hemolinfa iguala a do meio, situa-se em salinidade "
            "entre vinte e cinco e vinte e oito partes por mil — coincidente com a faixa de "
            "menor gasto energético osmorregulatório e, portanto, de máximo desempenho "
            "zootécnico em muitas situações.",

            "Em ambientes de baixa salinidade, especialmente os utilizados para o "
            "chamado 'cultivo continental' (inland farming) em regiões interiores do Brasil, "
            "Estados Unidos, Equador e Tailândia, é fundamental garantir que a composição "
            "iônica da água atenda às necessidades fisiológicas do camarão. Águas com baixa "
            "concentração de potássio ou magnésio — comuns em algumas regiões — podem "
            "comprometer a sobrevivência mesmo quando a salinidade total parece adequada. A "
            "relação Na:K e a relação Mg:Ca devem ser similares às da água do mar (Na:K em "
            "torno de 28:1 e Mg:Ca em torno de 3:1). Quando necessário, suplementações "
            "minerais — cloreto de potássio, cloreto de magnésio, sais marinhos comerciais — "
            "podem ser realizadas.",

            "Variações abruptas de salinidade são tão problemáticas quanto valores absolutos "
            "fora da faixa ótima. Eventos de chuva intensa que reduzam a salinidade em mais "
            "de cinco partes por mil em poucas horas constituem desafio osmótico "
            "significativo, com potencial de causar mortalidades em camarões pequenos ou em "
            "fase de muda. Em regiões com estações chuvosas marcadas, recomenda-se "
            "monitoramento intensivo e uso de pré-cultivos em estações secas, quando "
            "possível.",

            "A salinidade afeta também a toxicidade de diversos compostos. A amônia "
            "não-ionizada é geralmente mais tóxica em águas de baixa salinidade, em parte "
            "porque a relação entre amônia total e fração não-ionizada é influenciada pela "
            "força iônica, e em parte porque os mecanismos compensatórios do camarão "
            "estão sobrecarregados em águas dulciaquícolas. Nitrito, por outro lado, é "
            "significativamente menos tóxico em águas salinas devido à competição entre "
            "cloreto e nitrito no transporte branquial — fato que tem implicações "
            "importantes para o manejo de sistemas em diferentes salinidades.",

            "A salinização progressiva de viveiros — fenômeno em que a salinidade aumenta "
            "ao longo do ciclo devido à evaporação superior à reposição — é comum em regiões "
            "áridas e semiáridas. Em viveiros profundos com renovações limitadas, salinidades "
            "podem ultrapassar quarenta e cinco partes por mil ao final do ciclo, comprometendo "
            "o desempenho. A reposição com água doce ou de baixa salinidade, em volumes "
            "controlados, é a estratégia padrão para manter a salinidade dentro de faixas "
            "operacionais. Em sistemas intensivos com baixa renovação (bioflocos, RAS), a "
            "evaporação ainda é compensada por reposições periódicas.",

            "A medição da salinidade pode ser realizada por refratometria óptica, "
            "condutivimetria ou por sondas multiparâmetro. Refratômetros ópticos são "
            "baratos, precisos para uso de campo e amplamente difundidos. Condutivímetros "
            "fornecem leituras eletrônicas precisas e podem ser integrados a sistemas de "
            "monitoramento contínuo. Em ambos os casos, a calibração periódica com soluções "
            "padrão é essencial. A frequência de mensuração recomendada é diária, com maior "
            "intensidade em períodos chuvosos ou após eventos de renovação significativa "
            "da água.",
        ],
    },

    # 2.5 Transparência e Turbidez
    {
        "level": 2,
        "title": "2.5 Transparência e Turbidez",
        "paragraphs": [
            "A transparência da água, medida pelo desaparecimento visual de um disco branco "
            "ou preto-e-branco mergulhado verticalmente (disco de Secchi), é um indicador "
            "integrado de múltiplos fatores que determinam a capacidade da luz de penetrar "
            "na coluna d'água. Em viveiros de camarão, a transparência reflete primariamente "
            "a densidade do fitoplâncton e dos sólidos suspensos — minerais ou orgânicos — "
            "presentes na água. Embora seja uma medida indireta e simples, a leitura de "
            "Secchi fornece informação operacional valiosa para o manejo cotidiano.",

            "Em viveiros tradicionais e semi-intensivos, recomenda-se manter a transparência "
            "de Secchi entre trinta e quarenta e cinco centímetros, faixa associada a "
            "florações fitoplanctônicas ativas e equilibradas, com bom aporte de oxigênio "
            "fotossintético e adequada disponibilidade de alimento natural complementar para "
            "os camarões. Valores acima de cinquenta centímetros sugerem floração "
            "insuficiente, com baixa produção de oxigênio diurna e exposição direta do fundo "
            "à luz solar (favorecendo o crescimento de algas filamentosas indesejáveis). "
            "Valores abaixo de vinte centímetros indicam florações excessivamente densas, "
            "com risco de colapso e queda brusca de oxigênio.",

            "É importante distinguir transparência relacionada à biomassa fitoplanctônica "
            "(turbidez biológica) da transparência relacionada a sólidos minerais em "
            "suspensão (turbidez física). A primeira é desejável dentro de certos limites; a "
            "segunda, especialmente quando elevada, pode causar problemas mecânicos sobre "
            "as brânquias dos camarões. Em viveiros de fundo argiloso recentemente "
            "preparados, ou em períodos pós-chuvas com forte erosão, a turbidez mineral "
            "pode dominar, conferindo à água uma aparência marrom-acinzentada distinguível "
            "do tom esverdeado característico do bloom fitoplanctônico.",

            "A coloração da água é, em si, uma fonte de informação. Tons esverdeados típicos "
            "(verde-grama, verde-azulado) correspondem a florações de clorófitas e "
            "cianobactérias em proporções equilibradas, geralmente favoráveis ao cultivo. "
            "Tons amarelo-amarronzados podem indicar predomínio de diatomáceas — também "
            "favoráveis e desejáveis, especialmente em fases iniciais do cultivo. Tons "
            "verde-escuro muito intensos sugerem dominância de cianobactérias potencialmente "
            "tóxicas e pouco palatáveis, com possíveis problemas associados (off-flavor, "
            "toxinas, instabilidade). Tons avermelhados ou roxos podem indicar dinoflagelados "
            "ou bactérias fotossintéticas anaeróbias e tipicamente são considerados sinais "
            "de manejo subótimo.",

            "Em sistemas de bioflocos, a transparência adquire significado diferente. Nesses "
            "sistemas, a água é dominada por agregados microbianos — bactérias heterotróficas, "
            "protozoários, microalgas, partículas orgânicas — e a transparência de Secchi "
            "típica oscila entre quinze e trinta centímetros, com sólidos suspensos totais "
            "frequentemente entre cem e quinhentos miligramas por litro. Nesses contextos, "
            "o monitoramento de transparência é complementado pela medição direta de "
            "sólidos sedimentáveis (em cones de Imhoff, com leitura após trinta minutos de "
            "decantação) e por análises gravimétricas de sólidos suspensos totais.",

            "O excesso de sólidos suspensos — seja de origem fitoplanctônica, microbiana ou "
            "mineral — gera problemas múltiplos: redução da penetração de luz e da "
            "fotossíntese (com decréscimo subsequente do aporte de oxigênio), entupimento "
            "ou irritação das brânquias dos camarões, sedimentação acelerada em zonas de "
            "baixa velocidade, e consumo elevado de oxigênio durante a noite. Em sistemas "
            "de bioflocos, técnicas específicas — sedimentadores externos, decantadores "
            "internos, separadores estáticos — são utilizadas para manter os sólidos em "
            "níveis operacionais, tipicamente abaixo de quatrocentos miligramas por litro.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 3 - COMPOSTOS NITROGENADOS
    # ============================================================
    {
        "level": 1,
        "title": "3. COMPOSTOS NITROGENADOS E SUBSTÂNCIAS TÓXICAS",
        "paragraphs": [
            "O nitrogênio é o elemento que, depois do oxigênio, mais frequentemente determina "
            "a estabilidade ou o colapso de um sistema de cultivo de camarão. Sua dinâmica em "
            "viveiros envolve múltiplas formas químicas — amônia, nitrito, nitrato, nitrogênio "
            "orgânico — em constante transformação por meio de processos biogeoquímicos "
            "complexos (amonificação, nitrificação, desnitrificação, assimilação algal e "
            "bacteriana, volatilização). O manejo competente do nitrogênio é, talvez, o "
            "diferencial técnico mais marcante entre operações produtivas e operações "
            "problemáticas. Este capítulo aborda em detalhe os principais compostos "
            "nitrogenados de interesse, bem como o gás sulfídrico, que embora não seja "
            "nitrogenado, compartilha com a amônia a propriedade de toxicidade aguda em "
            "viveiros mal manejados.",
        ],
    },

    # 3.1 Amônia
    {
        "level": 2,
        "title": "3.1 Amônia (NH3 / NH4+)",
        "paragraphs": [
            "A amônia é o principal produto de excreção nitrogenada dos camarões, sendo "
            "liberada predominantemente através das brânquias na forma de amônia ionizada "
            "(NH4+) e amônia não-ionizada (NH3) em equilíbrio dinâmico determinado pelo pH "
            "e pela temperatura. Estima-se que cerca de 60 a 80% do nitrogênio ingerido "
            "pelos camarões via ração seja eliminado como amônia, com uma fração menor "
            "sendo excretada via fezes e como ureia. Em viveiros intensivos com elevadas "
            "biomassas, a carga diária de amônia pode atingir valores consideráveis — "
            "estima-se entre 0,3 e 0,6 gramas de amônia por dia por quilo de camarão.",

            "O equilíbrio entre as duas formas — não-ionizada (NH3) e ionizada (NH4+) — é "
            "regido pela equação de Hendersson-Hasselbach. A forma NH3 é a tóxica, pois "
            "atravessa livremente as membranas biológicas devido à sua ausência de carga "
            "elétrica, alcançando o meio intracelular onde interfere com o equilíbrio "
            "ácido-base, com a função mitocondrial e com o transporte iônico. A forma NH4+, "
            "por estar protonada e carregada, tem sua permeação dificultada e é "
            "consideravelmente menos tóxica. A proporção entre as duas formas depende "
            "criticamente do pH: a 28 °C, o NH3 representa cerca de 0,5% do total a pH 7,5, "
            "1,7% a pH 8,0, 5,2% a pH 8,5, 14,8% a pH 9,0 e 36,4% a pH 9,5. O aumento da "
            "temperatura e a redução da salinidade tendem a deslocar o equilíbrio em direção "
            "à forma não-ionizada.",

            "Os critérios de qualidade aceitos para L. vannamei são: amônia total (TAN — "
            "Total Ammonia Nitrogen) abaixo de um miligrama por litro como recomendação geral, "
            "e amônia não-ionizada (NH3-N) abaixo de 0,1 miligrama por litro como limite de "
            "segurança. Valores mais elevados são tolerados por curtos períodos em sistemas "
            "intensivos (em bioflocos, valores de TAN de até dois a três miligramas por litro "
            "ocorrem rotineiramente sem grandes impactos, desde que o pH e o nitrito estejam "
            "controlados), mas a exposição crônica a concentrações próximas dos limites "
            "compromete o crescimento e a sobrevivência.",

            "Os efeitos da intoxicação aguda por amônia em camarões incluem hiperatividade "
            "seguida de letargia, descoordenação motora, congestão branquial, "
            "hemólise e morte em casos severos. Os efeitos da exposição crônica subletal — "
            "mais comuns e frequentemente subestimados — incluem redução do consumo de ração, "
            "alteração da conversão alimentar, supressão imunológica, aumento da "
            "suscetibilidade a infecções por Vibrio, retardo das mudas, exoesqueletos "
            "frágeis e crescimento desigual. Esses efeitos crônicos justificam a vigilância "
            "rigorosa do nitrogênio amoniacal mesmo em níveis aparentemente subletais.",

            "Os principais processos que removem amônia de viveiros são: assimilação por "
            "fitoplâncton e por bactérias heterotróficas (que incorporam o nitrogênio "
            "amoniacal em sua biomassa), nitrificação biológica (oxidação a nitrito e depois "
            "a nitrato por bactérias nitrificantes do grupo de Nitrosomonas e Nitrobacter), "
            "e volatilização (em pH elevado, a NH3 pode escapar para a atmosfera). A "
            "estratégia de manejo varia conforme o sistema: em viveiros tradicionais, a "
            "remoção é dominada por assimilação fitoplanctônica; em bioflocos, pela "
            "assimilação heterotrófica; em sistemas de recirculação (RAS), pela nitrificação "
            "em biofiltros dedicados.",

            "A assimilação fitoplanctônica é proporcional à biomassa e à atividade "
            "fotossintética das microalgas, dependendo, portanto, de luz, nutrientes (carbono, "
            "fósforo, micronutrientes) e estabilidade do bloom. Em condições favoráveis, "
            "florações fitoplanctônicas saudáveis podem consumir cargas amoniacais "
            "consideráveis, mantendo concentrações de TAN baixas mesmo em viveiros com "
            "alimentações intensas. Em condições adversas — colapso de bloom, dias nublados "
            "prolongados, frio — a assimilação é prejudicada e o TAN pode subir rapidamente.",

            "A assimilação heterotrófica, característica de sistemas de bioflocos, baseia-se "
            "no estímulo do crescimento de bactérias heterotróficas pela adição controlada "
            "de fontes de carbono orgânico (melaço, açúcar, farelo de trigo, dextrose). "
            "Essas bactérias incorporam o nitrogênio amoniacal em proteína bacteriana, "
            "formando agregados (flocos) que ficam suspensos na coluna d'água. A relação "
            "carbono:nitrogênio aplicada para favorecer a via heterotrófica situa-se "
            "tipicamente entre 12:1 e 20:1, dependendo da eficiência da conversão e do "
            "consumo basal de carbono do sistema.",

            "A nitrificação biológica é um processo bifásico: bactérias amônio-oxidantes "
            "(Nitrosomonas, Nitrosospira, entre outras) oxidam amônia a nitrito, e bactérias "
            "nitrito-oxidantes (Nitrobacter, Nitrospira) oxidam nitrito a nitrato. Em sistemas "
            "maduros, a nitrificação remove eficientemente o nitrogênio amoniacal mas o "
            "converte em nitrato, que se acumula. Em sistemas de recirculação, o controle do "
            "nitrato é feito por desnitrificação (em reatores anóxicos dedicados) ou por "
            "diluição (renovação parcial periódica). A nitrificação consome alcalinidade e "
            "oxigênio em quantidades significativas, demandando reposições periódicas.",

            "Estratégias de manejo da amônia em situações agudas incluem: redução ou "
            "suspensão da alimentação (diminuindo a entrada de nitrogênio no sistema); "
            "renovação parcial da água (diluindo o TAN); aplicação de produtos comerciais "
            "à base de zeólita ou de bactérias nitrificantes liofilizadas (que aceleram a "
            "remoção); ajustes no pH (em casos extremos, leve acidificação pode reduzir a "
            "fração tóxica de NH3); e aumento da aeração (que facilita tanto a volatilização "
            "quanto os processos biológicos de remoção).",

            "A mensuração do nitrogênio amoniacal pode ser feita por métodos colorimétricos "
            "(Nessler, salicilato, indofenol), por eletrodos seletivos de íons ou por "
            "espectrofotometria. Kits comerciais de fácil uso estão disponíveis e fornecem "
            "leituras com precisão adequada para o manejo de viveiros. A frequência mínima "
            "recomendada é semanal em viveiros estáveis, diária em sistemas intensivos e "
            "duas vezes ao dia em situações de alarme. A leitura do TAN deve ser sempre "
            "interpretada em conjunto com o pH e a temperatura, para o cálculo da fração "
            "tóxica NH3-N.",
        ],
    },

    # 3.2 Nitrito
    {
        "level": 2,
        "title": "3.2 Nitrito (NO2-)",
        "paragraphs": [
            "O nitrito é um intermediário do processo de nitrificação e, em condições de "
            "desequilíbrio do biofiltro biológico — seja este planctônico, bacteriano "
            "heterotrófico ou em meio fixo —, pode acumular-se em níveis tóxicos. O nitrito é "
            "particularmente problemático em sistemas de bioflocos e em sistemas de "
            "recirculação durante as primeiras semanas, quando as comunidades nitrificantes "
            "ainda não estão maduras e a oxidação de amônia a nitrato é incompleta.",

            "O mecanismo toxicológico do nitrito em crustáceos envolve sua absorção branquial "
            "competitiva com o cloreto, sua reação com componentes da hemolinfa e seu "
            "envolvimento na formação de meta-hemocianina (análoga à meta-hemoglobina dos "
            "vertebrados), que é incapaz de transportar oxigênio. Em concentrações "
            "elevadas, o nitrito também causa danos branquiais diretos, distúrbios "
            "iônicos e mortalidade. A toxicidade do nitrito é fortemente modulada pela "
            "salinidade: em águas salinas, a alta concentração de cloreto compete pelo "
            "transporte branquial e reduz a absorção de nitrito, diminuindo sua toxicidade.",

            "Os critérios de qualidade aceitos para L. vannamei recomendam manter o "
            "nitrito-N abaixo de um miligrama por litro em sistemas tradicionais e abaixo de "
            "dois a três miligramas por litro em sistemas intensivos com salinidade superior "
            "a quinze partes por mil. Em águas de baixa salinidade (abaixo de cinco partes "
            "por mil), valores acima de 0,5 miligramas por litro já podem causar estresse "
            "fisiológico significativo. Concentrações superiores a dez miligramas por litro "
            "em águas dulciaquícolas levam a mortalidades agudas.",

            "Em sistemas de bioflocos, o acúmulo transitório de nitrito é um fenômeno "
            "característico das primeiras semanas de operação, durante a chamada 'crise de "
            "nitrito' ou pico de nitrito. Esse pico decorre do desbalanço entre a oxidação "
            "de amônia a nitrito (que estabelece-se relativamente rápido, em uma a duas "
            "semanas) e a oxidação de nitrito a nitrato (que demanda três a seis semanas "
            "para estabelecer comunidades de Nitrobacter/Nitrospira em equilíbrio com a "
            "carga). Durante esse período, recomenda-se redução da carga de ração, "
            "renovação parcial de água e, em casos críticos, aplicação de cloreto de sódio "
            "para reduzir a toxicidade.",

            "A relação cloreto:nitrito é frequentemente utilizada como referência prática "
            "para o manejo de nitrito em sistemas de baixa salinidade. Valores de relação "
            "abaixo de 6:1 indicam risco elevado de intoxicação; valores entre 6:1 e 15:1 "
            "constituem zona de cautela; valores acima de 15:1 oferecem proteção adequada. "
            "Em sistemas de bioflocos com elevado nitrito, a adição de cloreto de sódio para "
            "elevar essa relação é prática consagrada na literatura.",

            "Os efeitos do nitrito sobre o desempenho zootécnico são semelhantes aos da "
            "amônia: redução do consumo de ração, comprometimento da conversão alimentar, "
            "supressão imunológica, aumento da suscetibilidade a doenças e, em casos "
            "severos, mortalidade aguda. O monitoramento regular do nitrito — semanal em "
            "sistemas estáveis, diário em fases críticas — é fundamental para detectar "
            "precocemente qualquer desbalanço do sistema de remoção de nitrogênio.",
        ],
    },

    # 3.3 Nitrato
    {
        "level": 2,
        "title": "3.3 Nitrato (NO3-)",
        "paragraphs": [
            "O nitrato é o produto final da nitrificação biológica aeróbia e, em sistemas "
            "bem operados, representa a forma majoritária do nitrogênio inorgânico dissolvido "
            "após algumas semanas de operação. Comparado à amônia e ao nitrito, o nitrato é "
            "consideravelmente menos tóxico para camarões — em geral, mais de duas ordens "
            "de magnitude menos tóxico —, podendo ser tolerado em concentrações de até "
            "duzentos a quatrocentos miligramas por litro em L. vannamei sem efeitos "
            "marcantes sobre o desempenho. Em sistemas de bioflocos maduros e em sistemas "
            "de recirculação, concentrações de nitrato-N de cem a duzentos miligramas por "
            "litro são comumente observadas e geridas sem maiores problemas.",

            "Apesar da baixa toxicidade direta, o nitrato pode causar problemas indiretos "
            "em concentrações muito elevadas, especialmente em águas de baixa salinidade. "
            "Estudos recentes apontam efeitos subletais sobre o crescimento e sobre "
            "parâmetros imunológicos quando o nitrato-N ultrapassa duzentos miligramas por "
            "litro em águas com salinidade abaixo de cinco partes por mil. Em sistemas "
            "intensivos de longa duração, o controle do nitrato passa a ser uma preocupação "
            "operacional após meses de cultivo sem renovação significativa de água.",

            "Os mecanismos de remoção do nitrato incluem: desnitrificação biológica em "
            "ambientes anóxicos (em que bactérias reduzem o nitrato a nitrogênio gasoso, que "
            "se desprende da água), assimilação por organismos autotróficos (fitoplâncton, "
            "macrófitas) e diluição por renovação parcial da água. Em sistemas de "
            "recirculação modernos, reatores anóxicos dedicados podem ser instalados para "
            "promover a desnitrificação controlada, fechando o ciclo do nitrogênio dentro "
            "do sistema.",
        ],
    },

    # 3.4 Sulfeto
    {
        "level": 2,
        "title": "3.4 Sulfeto de Hidrogênio (H2S)",
        "paragraphs": [
            "O gás sulfídrico ou sulfeto de hidrogênio é um composto reduzido de enxofre, "
            "produzido em condições anaeróbias pela atividade de bactérias redutoras de "
            "sulfato. Em viveiros de camarão, o H2S forma-se predominantemente em sedimentos "
            "ricos em matéria orgânica e em zonas anóxicas, sendo um dos compostos mais "
            "tóxicos com que o produtor pode se defrontar. Sua produção é frequente em "
            "viveiros antigos, em viveiros mal preparados entre ciclos, e em sistemas com "
            "alimentação excessiva e renovação insuficiente.",

            "Como ocorre com a amônia, o H2S existe em equilíbrio entre uma forma "
            "não-ionizada (H2S molecular) e formas ionizadas (HS- e S2-), com a forma "
            "molecular sendo a principal responsável pela toxicidade. O pH é o principal "
            "determinante desse equilíbrio: em pH baixo (abaixo de 7,0), a fração tóxica "
            "H2S domina; em pH alto (acima de 8,5), a fração HS- predomina e a toxicidade "
            "é drasticamente reduzida. Esse fato confere ao pH um papel duplamente "
            "protetor — controla a toxicidade da amônia em pH baixo e a toxicidade do H2S "
            "em pH alto —, com a faixa de 7,8 a 8,2 representando o melhor compromisso "
            "entre os dois riscos.",

            "Os efeitos do H2S sobre os camarões são agudos e devastadores: inibição da "
            "respiração celular (o H2S liga-se à citocromo c oxidase, paralisando a cadeia "
            "respiratória mitocondrial), danos branquiais, asfixia e mortalidade. Limiares "
            "de toxicidade aguda em L. vannamei situam-se em torno de 0,033 miligramas por "
            "litro de H2S molecular, com efeitos crônicos subletais em concentrações ainda "
            "menores. Em pH 7,5 e 30 °C, isso corresponde a aproximadamente 0,1 miligrama "
            "por litro de sulfeto total dissolvido — limiar facilmente atingido em "
            "viveiros com sedimentos comprometidos.",

            "A prevenção da formação de H2S é mais eficiente que sua remoção uma vez "
            "formado. As principais estratégias preventivas incluem: preparação adequada "
            "dos viveiros entre ciclos (drenagem, secagem, calagem, revolvimento do "
            "sedimento); evitação de alimentações excessivas (que enriquecem o sedimento "
            "com matéria orgânica); manutenção de aeração de fundo suficiente para evitar "
            "anaerobiose bentônica; uso de sedimentadores em sistemas intensivos para "
            "remoção periódica de lodo; e aplicação preventiva de bioremediadores e "
            "oxidantes em viveiros de longa operação.",

            "Em situações de detecção de H2S em níveis tóxicos, as estratégias "
            "emergenciais incluem aplicação de produtos oxidantes (permanganato de "
            "potássio, peróxido de hidrogênio, hipoclorito em doses controladas), aplicação "
            "de nitratos (que servem como aceptores de elétrons alternativos ao sulfato, "
            "deslocando o metabolismo bacteriano para vias menos problemáticas) e "
            "renovação intensa de água. A elevação do pH com aplicações de calcário também "
            "reduz a toxicidade ao deslocar o equilíbrio em direção à forma menos tóxica.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 4 - SISTEMAS DE CULTIVO
    # ============================================================
    {
        "level": 1,
        "title": "4. SISTEMAS DE CULTIVO E TRATAMENTO DA ÁGUA",
        "paragraphs": [
            "Os sistemas de cultivo de camarão diferenciam-se entre si pela densidade de "
            "estocagem, pelo grau de controle ambiental, pela intensidade da aeração e da "
            "alimentação, pelas tecnologias de remoção de resíduos e pela renovação de água "
            "praticada. Cada sistema confere desafios e oportunidades particulares na "
            "gestão da qualidade da água. Este capítulo apresenta os principais modelos "
            "atualmente utilizados na carcinicultura mundial, com ênfase em suas "
            "características técnicas, em seus parâmetros de operação e nas tecnologias "
            "associadas para tratamento e manutenção da qualidade do meio.",
        ],
    },

    # 4.1 BFT
    {
        "level": 2,
        "title": "4.1 Sistema de Bioflocos (BFT)",
        "paragraphs": [
            "O sistema de bioflocos (Biofloc Technology — BFT) é uma das inovações "
            "tecnológicas mais marcantes na carcinicultura das últimas duas décadas. Sua "
            "premissa fundamental é a manipulação deliberada da microbiota da água para "
            "transformar resíduos nitrogenados — particularmente amônia — em proteína "
            "microbiana, simultaneamente removendo um poluente tóxico e gerando alimento "
            "natural complementar para o camarão. O sistema é caracterizado pela mínima ou "
            "zero renovação de água, pela elevada densidade de estocagem e pela intensa "
            "aeração e mistura.",

            "O princípio bioquímico do BFT baseia-se no estímulo do crescimento de "
            "bactérias heterotróficas pela manipulação da relação carbono:nitrogênio (C:N) "
            "do meio. As bactérias heterotróficas, ao crescerem, incorporam carbono "
            "orgânico e nitrogênio em sua biomassa em proporções fixas — tipicamente em "
            "relação aproximada de 5:1 a 6:1 em peso. Aplicando-se ao sistema fontes "
            "complementares de carbono (melaço de cana, açúcar refinado, dextrose, farelo "
            "de trigo, vinhaça, polpa cítrica) em quantidades adequadas, o consumo de "
            "amônia pelas bactérias é maximizado, e o nitrogênio amoniacal é convertido "
            "em proteína bacteriana. A relação C:N aplicada situa-se tipicamente entre "
            "12:1 e 20:1, dependendo da estratégia adotada.",

            "Os bioflocos formam-se como agregados microbianos visíveis a olho nu, "
            "compostos por bactérias heterotróficas, microalgas, protozoários, rotíferos, "
            "nematódeos, partículas orgânicas e mucopolissacarídeos secretados pelos "
            "próprios microrganismos. Esses agregados ficam suspensos na coluna d'água "
            "pela intensa aeração e são parcialmente consumidos pelos camarões, "
            "fornecendo nutrientes complementares — proteínas (com perfil rico em "
            "aminoácidos essenciais), lipídeos, ácidos graxos polinsaturados, vitaminas, "
            "carotenoides e micronutrientes. Essa contribuição alimentar permite reduzir a "
            "proteína bruta das rações comerciais em até cinco a sete pontos percentuais "
            "sem prejuízo do desempenho, gerando economia significativa.",

            "Além do papel nutricional, os bioflocos exercem ação probiótica e bioregulatória "
            "sobre a microbiota do sistema. A comunidade microbiana diversa dos bioflocos "
            "compete por nichos com patógenos oportunistas — particularmente vibrios — "
            "reduzindo a pressão de infecção. Estudos de microbioma têm demonstrado que "
            "sistemas BFT maduros apresentam comunidades mais diversas e mais estáveis que "
            "sistemas tradicionais, com correlações positivas entre essa diversidade e a "
            "sobrevivência dos camarões frente a desafios infecciosos.",

            "Operacionalmente, o BFT exige aeração massiva — tipicamente entre quinze e "
            "trinta quilowatts por hectare — para manter os bioflocos suspensos e para "
            "garantir o oxigênio dissolvido necessário tanto para os camarões quanto para a "
            "comunidade microbiana, cuja respiração é intensa. A maior parte dos sistemas "
            "BFT comerciais utiliza sopradores radiais (blowers) com difusores de bolha "
            "fina ou aeradores de pás, frequentemente combinados. Em alguns sistemas "
            "avançados, injeção de oxigênio puro é utilizada em pontos críticos.",

            "O monitoramento da qualidade de água em BFT requer atenção a parâmetros "
            "adicionais em relação a sistemas tradicionais: sólidos sedimentáveis (medidos "
            "em cones de Imhoff, com leituras tipicamente entre dez e vinte e cinco "
            "mililitros por litro após trinta minutos), sólidos suspensos totais "
            "(idealmente entre cem e quinhentos miligramas por litro), turbidez, pH, "
            "alcalinidade (com tendência ao consumo devido à nitrificação, requerendo "
            "reposições periódicas), e os clássicos amônia, nitrito e nitrato. O "
            "monitoramento da relação C:N e do consumo diário de fonte de carbono é "
            "componente essencial do manejo.",

            "Os desafios técnicos do BFT incluem o controle da concentração de sólidos "
            "suspensos (que tende a aumentar progressivamente, exigindo remoções por "
            "sedimentadores externos), o controle da formação espuma (que indica excesso "
            "de proteínas dissolvidas e tensoativos), a estabilização da nitrificação "
            "(particularmente nas primeiras semanas, conforme discutido no capítulo sobre "
            "nitrito), o gerenciamento de odores (compostos sulfurosos voláteis podem "
            "ocorrer em sistemas mal operados) e o manejo de off-flavors (substâncias como "
            "geosmina e 2-metilisoborneol produzidas por cianobactérias e actinomicetos).",

            "Os desempenhos zootécnicos relatados em sistemas BFT bem operados são "
            "notavelmente elevados: densidades de estocagem entre 200 e 600 camarões por "
            "metro quadrado, biomassas finais de quatro a dez quilos por metro quadrado, "
            "sobrevivências entre 75% e 90%, conversões alimentares entre 1,2 e 1,5 e "
            "ciclos de quatro a cinco meses (de pós-larva a tamanho comercial). Esses "
            "resultados, combinados com a redução do uso de água (geralmente menos de cem "
            "litros por quilo produzido contra mais de mil litros em sistemas tradicionais), "
            "configuram o BFT como uma das tecnologias mais promissoras para a "
            "intensificação sustentável da carcinicultura.",

            "A operação de BFT em escala comercial requer infraestrutura específica: "
            "tanques de cultivo (frequentemente em concreto ou em geomembrana de PEAD), "
            "estufas de cobertura plástica para controle térmico, sistemas de sopradores "
            "redundantes com geradores de emergência, sedimentadores externos, tanques de "
            "reserva e tratamento de efluentes. O investimento por hectare é "
            "consideravelmente maior que em sistemas tradicionais (estimativas indicam "
            "valores entre quatro e oito vezes maiores), mas a produtividade por área "
            "também é muito superior, com retornos rápidos em operações bem-sucedidas.",
        ],
    },

    # 4.2 RAS
    {
        "level": 2,
        "title": "4.2 Sistemas de Recirculação (RAS)",
        "paragraphs": [
            "Os sistemas de recirculação aquícola (Recirculating Aquaculture Systems — RAS) "
            "representam o grau máximo de controle ambiental e de intensificação produtiva "
            "atualmente disponível na carcinicultura. Operam em ambientes totalmente "
            "fechados, com tratamento contínuo da água por meio de filtros mecânicos "
            "(remoção de sólidos), biofiltros (oxidação biológica de amônia e nitrito), "
            "desgaseificadores (remoção de dióxido de carbono), oxigenadores (injeção de "
            "oxigênio puro), sistemas de desinfecção (ozonização ou luz ultravioleta) e, "
            "em sistemas avançados, reatores de desnitrificação para controle do nitrato.",

            "A grande vantagem dos sistemas RAS é a possibilidade de cultivo em qualquer "
            "localização geográfica, independentemente de proximidade do mar ou de fontes "
            "naturais de água, com elevadíssima biossegurança (sistemas fechados são quase "
            "impermeáveis a entradas externas de patógenos), reduzido consumo de água "
            "(menos de cinquenta litros por quilo produzido em alguns casos) e controle "
            "total dos parâmetros ambientais (temperatura, salinidade, fotoperíodo). Essas "
            "vantagens posicionam o RAS como tecnologia estratégica para cultivo em "
            "regiões interiores, em climas frios, e para produções de altíssimo valor "
            "agregado em mercados urbanos premium.",

            "Os componentes técnicos de um sistema RAS típico para camarão incluem: "
            "tanques de cultivo de geometria otimizada para circulação (frequentemente "
            "tanques circulares ou tipo raceway); filtros tambor ou peneiras estáticas "
            "para remoção mecânica de sólidos; biofiltros submersos (Moving Bed Biofilm "
            "Reactor — MBBR; biofiltros de leito fluidizado; biofiltros percoladores) "
            "para nitrificação biológica; desgaseificadores em cascata para remoção de "
            "CO2 e injeção de oxigênio; sistema de ozonização ou ultravioleta para "
            "desinfecção e clarificação; reator anóxico para desnitrificação; bombas de "
            "recirculação dimensionadas para taxa de turnover entre quatro e dez vezes "
            "por dia; e sistema de controle automatizado integrado para monitoramento "
            "contínuo de oxigênio, temperatura, pH, alcalinidade e nitrogênio.",

            "Os parâmetros operacionais típicos em sistemas RAS bem dimensionados são: "
            "oxigênio dissolvido mantido acima de 5 mg/L (frequentemente acima de 7 mg/L "
            "com injeção de oxigênio puro); pH controlado entre 7,5 e 8,2 com "
            "automatização de adições de carbonato de sódio; amônia abaixo de 0,5 mg/L; "
            "nitrito abaixo de 1 mg/L; nitrato controlado por desnitrificação ou diluição; "
            "alcalinidade entre 150 e 250 mg/L. O biofiltro é o componente crítico e "
            "demanda cuidadosa partida e maturação, com período inicial de cinco a oito "
            "semanas até atingir capacidade plena.",

            "Em termos econômicos, os sistemas RAS apresentam o maior custo de "
            "investimento por unidade produtiva entre as tecnologias de carcinicultura, "
            "com estimativas que variam entre quinze e trinta vezes o investimento de um "
            "viveiro semi-intensivo equivalente em capacidade. Os custos operacionais "
            "também são elevados, com energia elétrica representando frequentemente entre "
            "vinte e quarenta por cento do custo total. Em compensação, a produtividade "
            "por unidade de área é extraordinária — biomassas finais entre vinte e "
            "cinquenta quilos por metro cúbico de tanque — e o valor agregado do produto "
            "(camarão fresco, vivo ou recém-colhido, com alta rastreabilidade) tipicamente "
            "compensa os custos.",

            "A combinação de RAS com bioflocos (sistemas híbridos RAS-BFT) tem sido "
            "explorada na literatura recente, buscando combinar a estabilidade ambiental "
            "do RAS com a contribuição nutricional e probiótica dos bioflocos. Esses "
            "sistemas híbridos requerem balanceamento cuidadoso entre os componentes "
            "autotróficos (biofiltro) e heterotróficos (bioflocos suspensos), com "
            "decisões de manejo críticas sobre níveis de sólidos suspensos, taxa de "
            "recirculação e adição de fontes de carbono.",
        ],
    },

    # 4.3 Viveiros tradicionais
    {
        "level": 2,
        "title": "4.3 Viveiros Tradicionais e Semi-Intensivos",
        "paragraphs": [
            "Os viveiros tradicionais e semi-intensivos representam, ainda hoje, a maior "
            "parte da produção mundial de camarão. Caracterizam-se por viveiros escavados "
            "em terra (frequentemente em solos argilo-arenosos próximos à costa), com "
            "áreas individuais entre dois e quinze hectares, profundidades médias entre "
            "0,8 e 1,5 metro, densidades de estocagem entre cinco e quarenta camarões por "
            "metro quadrado e aeração suplementar moderada (geralmente entre dois e oito "
            "quilowatts por hectare).",

            "A operação de um viveiro tradicional segue um ciclo que tipicamente "
            "compreende: preparação inicial (drenagem completa do ciclo anterior, "
            "secagem do fundo por dez a trinta dias, revolvimento do sedimento, calagem); "
            "enchimento (com água do mar ou estuarina filtrada por telas para excluir "
            "predadores e competidores); fertilização inicial (com fertilizantes "
            "inorgânicos — ureia, superfosfato simples — e/ou orgânicos — farelo de "
            "arroz, melaço, esterco — para estimular floração fitoplanctônica); "
            "estocagem de pós-larvas (tipicamente PL12 a PL15, em densidades "
            "pré-determinadas); ciclo de engorda (com alimentação progressiva, aeração "
            "suplementar e renovações de água conforme necessário); e despesca (com "
            "tarrafas, redes de arrasto ou drenagem completa).",

            "A duração do ciclo varia entre noventa e cento e quarenta dias, dependendo "
            "da densidade, da temperatura, da nutrição e do tamanho de despesca alvo "
            "(usualmente entre dez e quinze gramas de peso individual médio). Os índices "
            "zootécnicos típicos em viveiros semi-intensivos brasileiros são: "
            "sobrevivência entre 65% e 85%, conversão alimentar entre 1,3 e 1,8, "
            "produtividade entre dois mil e seis mil quilos por hectare por ciclo, e "
            "dois a três ciclos anuais.",

            "A qualidade de água em sistemas tradicionais é gerida primariamente pela "
            "estimulação e estabilização da floração fitoplanctônica, complementada por "
            "renovações periódicas de água (tipicamente 2% a 10% do volume por dia, "
            "dependendo da fase do ciclo). O fitoplâncton funciona como bomba biológica "
            "de remoção de amônia (por assimilação direta), como fonte de oxigênio "
            "diurno e como base de uma cadeia trófica natural que complementa a "
            "alimentação artificial. A diversidade e a estabilidade da comunidade "
            "fitoplanctônica são, portanto, indicadores importantes de saúde do sistema.",

            "Estratégias de fertilização variam conforme a fase do ciclo e a "
            "produtividade-alvo. Em fertilizações de partida, doses de quinze a trinta "
            "quilogramas de ureia e cinco a dez quilogramas de superfosfato triplo por "
            "hectare são comuns. Ao longo do ciclo, a fertilização é progressivamente "
            "reduzida e, em fases avançadas (após o sessenta dias de cultivo), "
            "frequentemente cessa, pois o aporte de nutrientes vindo da ração e das "
            "fezes torna-se suficiente. Em viveiros muito intensivos, a fertilização "
            "perde importância logo no primeiro mês.",

            "O manejo da renovação de água é uma das decisões operacionais mais "
            "delicadas em viveiros tradicionais. Renovações excessivas dispersam a "
            "comunidade fitoplanctônica estabilizada, comprometem a 'idade biológica' "
            "do viveiro (uma das vantagens dos sistemas tradicionais é justamente o "
            "amadurecimento biológico ao longo do ciclo) e podem introduzir patógenos "
            "via água de captação. Renovações insuficientes permitem o acúmulo de "
            "nitrogênio amoniacal, deterioração do sedimento, eutrofização excessiva e "
            "instabilidade do bloom. A regra prática é renovar apenas o necessário para "
            "compensar evaporação e infiltração e, eventualmente, para corrigir "
            "parâmetros específicos (excesso de amônia, salinidade elevada, ou "
            "transparência muito baixa).",

            "Os viveiros tradicionais coexistem, em muitas operações, com sistemas mais "
            "intensivos em uma estratégia escalonada conhecida como cultivo bifásico ou "
            "trifásico. Nesse modelo, as pós-larvas são inicialmente estocadas em "
            "berçários intensivos (raceways, tanques cobertos) por trinta a quarenta e "
            "cinco dias, atingindo tamanhos juvenis (um a dois gramas), e em seguida "
            "transferidas para viveiros tradicionais para a fase de engorda. Essa "
            "estratégia reduz o tempo de cultivo nos viveiros (aumentando a quantidade "
            "de ciclos anuais), melhora a sobrevivência (eliminando a fase mais "
            "vulnerável das pós-larvas) e otimiza o uso da infraestrutura.",
        ],
    },

    # 4.4 Probióticos
    {
        "level": 2,
        "title": "4.4 Probióticos e Bioremediação",
        "paragraphs": [
            "Probióticos, no contexto da carcinicultura, são microrganismos vivos que, "
            "aplicados em quantidades adequadas, conferem benefícios ao hospedeiro, "
            "ao ambiente de cultivo, ou a ambos. A utilização de probióticos em sistemas "
            "de cultivo de camarão expandiu-se vigorosamente nas últimas duas décadas, "
            "impulsionada pela necessidade de reduzir o uso de antibióticos, melhorar a "
            "qualidade da água, prevenir doenças bacterianas e estimular o crescimento "
            "dos animais.",

            "Os gêneros bacterianos mais utilizados como probióticos em carcinicultura "
            "incluem Bacillus (notadamente B. subtilis, B. licheniformis, B. cereus, "
            "B. amyloliquefaciens e B. pumilus), Lactobacillus, Pediococcus, "
            "Enterococcus, Pseudomonas, Nitrosomonas e Nitrobacter (com função "
            "bioregulatória sobre o nitrogênio), além de leveduras (Saccharomyces "
            "cerevisiae) e diversos consórcios bacterianos comerciais. A escolha do "
            "produto depende do objetivo principal: probióticos para água visam à "
            "bioregulação ambiental; probióticos para ração visam à melhoria da "
            "microbiota intestinal e do desempenho zootécnico.",

            "Os mecanismos de ação dos probióticos incluem múltiplos efeitos "
            "documentados na literatura: exclusão competitiva (probióticos ocupam "
            "nichos ecológicos que de outra forma estariam disponíveis para patógenos); "
            "produção de substâncias antimicrobianas (bacteriocinas, ácidos orgânicos, "
            "peróxido de hidrogênio); estimulação do sistema imune do hospedeiro "
            "(modulação da atividade da profenoloxidase, dos hemócitos e da expressão "
            "de péptidos antimicrobianos); melhoria da digestão e da absorção de "
            "nutrientes (via produção de enzimas digestivas); contribuição para a "
            "estabilidade da qualidade de água (degradação de matéria orgânica, "
            "nitrificação, redução de amônia e nitrito).",

            "Em termos de qualidade de água, probióticos bacterianos contendo Bacillus "
            "spp. têm sido amplamente utilizados como bioremediadores, atuando sobre "
            "matéria orgânica acumulada no sedimento, reduzindo a formação de "
            "compostos sulfurosos voláteis, acelerando a ciclagem de nitrogênio e "
            "diminuindo a carga de Vibrio. Aplicações periódicas — geralmente "
            "semanais, em doses entre cem e quinhentos gramas por hectare conforme "
            "concentração do produto — têm sido recomendadas em sistemas intensivos "
            "e em viveiros com sedimento comprometido.",

            "A pesquisa recente sobre probióticos em camarão tem avançado em direções "
            "promissoras: probióticos autóctones (isolados das próprias fazendas e "
            "selecionados por características benéficas), probióticos modificados "
            "geneticamente para expressar proteínas antivirais, probióticos formadores "
            "de biofilme em superfícies imersas (telhas de PVC, malhas plásticas), e "
            "consórcios sintéticos com composições otimizadas para objetivos "
            "específicos. A integração entre probióticos e bioflocos é particularmente "
            "fértil, com sinergias documentadas em diversos estudos.",

            "Apesar dos benefícios, a literatura também aponta limitações e desafios "
            "no uso de probióticos: variabilidade considerável entre produtos "
            "comerciais (com diferenças em viabilidade celular, identidade das cepas, "
            "estabilidade da formulação); efeito frequentemente transitório (com "
            "necessidade de aplicações repetidas); dificuldade de estabelecer "
            "colonizações estáveis no intestino do camarão (cujo trânsito digestivo "
            "é rápido); e ausência de regulamentação clara em muitos países sobre "
            "qualidade e rotulagem. Recomenda-se aos produtores a seleção criteriosa "
            "de fornecedores e a realização periódica de testes de viabilidade dos "
            "produtos utilizados.",

            "Além dos probióticos bacterianos, outras estratégias bioremediadoras têm "
            "ganhado espaço em carcinicultura: a aplicação de fitoremediação (plantas "
            "aquáticas como capim-elefante, taboas, lentilhas-d'água em bacias de "
            "polimento de efluentes); o uso de ostras e moluscos filtradores em "
            "policultivos ou em sistemas integrados (Integrated Multi-Trophic "
            "Aquaculture — IMTA); e o uso de macroalgas (Gracilaria, Ulva) para "
            "absorção de nitrogênio e fósforo dissolvidos. Esses sistemas integrados "
            "têm potencial não apenas para melhorar a qualidade do efluente, como "
            "também para gerar produtos adicionais com valor de mercado.",
        ],
    },

    # 4.5 Aeração
    {
        "level": 2,
        "title": "4.5 Aeração e Movimentação da Água",
        "paragraphs": [
            "A aeração é, em sistemas intensivos de carcinicultura, simultaneamente o "
            "principal mecanismo de aporte de oxigênio dissolvido, o principal "
            "responsável pela mistura da coluna d'água, o principal motor da circulação "
            "de sólidos e o principal componente do custo energético operacional. Sua "
            "concepção, dimensionamento e operação são, portanto, decisões técnicas de "
            "primeira importância em qualquer projeto de fazenda.",

            "Os principais tipos de aeradores utilizados em carcinicultura são: "
            "aeradores de pás horizontais (paddlewheel), aeradores tipo vertical splash, "
            "aeradores de injeção (jet aerators), aeradores submersíveis (submersíveis "
            "tipo ventilador), sopradores radiais (blowers) com difusores de bolha fina "
            "ou bolha grossa, oxigenadores de superfície (Oxidator), e injetores Venturi. "
            "Cada tipo apresenta características distintas em termos de eficiência de "
            "transferência de oxigênio, padrão de circulação, custo de aquisição e "
            "custo operacional.",

            "A eficiência de um aerador é medida pela taxa de transferência de oxigênio "
            "por unidade de energia consumida, geralmente expressa em quilogramas de "
            "oxigênio por quilowatt-hora (kg O2/kWh) em condições padrão (água doce, "
            "vinte graus Celsius, oxigênio dissolvido zero, pressão atmosférica padrão). "
            "Valores típicos variam entre 1,0 e 2,5 kg O2/kWh para aeradores de pás "
            "convencionais, entre 1,2 e 2,8 kg O2/kWh para aeradores de splash, entre "
            "1,5 e 3,5 kg O2/kWh para sopradores com difusores de bolha fina, e podem "
            "ultrapassar 4,0 kg O2/kWh em sistemas avançados com oxigenadores "
            "especializados. Na água do mar e em temperaturas tropicais, as eficiências "
            "reais são tipicamente vinte a quarenta por cento inferiores aos valores "
            "padronizados.",

            "O dimensionamento da aeração depende de múltiplos fatores: biomassa "
            "esperada de camarões, taxa de consumo metabólico em função da temperatura, "
            "demanda da comunidade microbiana (especialmente em sistemas de bioflocos), "
            "demanda química de oxigênio do sedimento, e margem de segurança para "
            "eventos críticos. Regras práticas amplamente difundidas sugerem dois a três "
            "quilowatts por hectare em viveiros semi-intensivos, seis a doze quilowatts "
            "por hectare em sistemas intensivos de média densidade, e quinze a trinta "
            "quilowatts por hectare em sistemas BFT de alta densidade.",

            "O posicionamento dos aeradores no viveiro é decisão técnica relevante. Em "
            "viveiros retangulares, recomenda-se posicionamento perimetral que gere "
            "padrão de circulação horária ou anti-horária, concentrando os sedimentos "
            "no centro do viveiro (onde podem ser removidos por drenos centrais) e "
            "mantendo as áreas perimetrais com água limpa para os camarões. Em viveiros "
            "circulares (mais raros), aeradores são posicionados para gerar circulação "
            "rotacional uniforme. Em raceways, aeradores são instalados longitudinalmente "
            "com padrão de fluxo direcional.",

            "A operação otimizada da aeração combina monitoramento contínuo do oxigênio "
            "dissolvido com automação que aciona aeradores adicionais conforme a "
            "necessidade. Em viveiros tradicionais, a operação típica utiliza apenas "
            "uma fração da capacidade instalada durante o dia (quando a fotossíntese "
            "fornece oxigênio gratuitamente) e total capacidade durante a noite. Em "
            "BFT, a aeração tipicamente opera a capacidade total durante todo o dia. "
            "A economia obtida com automação criteriosa pode reduzir o consumo "
            "energético em vinte a trinta por cento.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 5 - DOENÇAS
    # ============================================================
    {
        "level": 1,
        "title": "5. DOENÇAS RELACIONADAS À QUALIDADE DE ÁGUA",
        "paragraphs": [
            "As enfermidades infecciosas do camarão constituem a maior ameaça à "
            "sustentabilidade econômica da carcinicultura mundial. Estima-se que as "
            "perdas globais decorrentes de doenças virais e bacterianas ultrapassem "
            "vários bilhões de dólares anuais, com episódios catastróficos como a "
            "epidemia de WSSV nos anos 1990, a epizootia de Taura Syndrome Virus (TSV) "
            "nos anos 2000, e a emergência da AHPND/EMS nos anos 2010 reconfigurando "
            "repetidamente o mapa da produção. A íntima relação entre a qualidade de "
            "água e a manifestação clínica das doenças justifica que este capítulo seja "
            "tratado como parte integrante de qualquer compêndio sobre o tema.",

            "O princípio epidemiológico unificador é o de que, na maior parte dos casos, "
            "o agente etiológico — viral, bacteriano, fúngico ou parasitário — está "
            "presente no sistema em condições de portador assintomático ou de baixa "
            "carga ambiental, sendo necessária a coincidência de fatores estressores — "
            "tipicamente relacionados à qualidade da água — para que a infecção se "
            "manifeste clinicamente. Esse modelo tem implicações práticas profundas: "
            "a prevenção das doenças não se resume à eliminação do patógeno (frequentemente "
            "inviável), mas inclui também a manutenção contínua de condições ambientais "
            "que minimizem o estresse e maximizem a capacidade de resposta imune do "
            "hospedeiro. Os subcapítulos seguintes abordam as quatro principais síndromes "
            "do camarão em sua interface com a qualidade ambiental.",
        ],
    },

    # 5.1 WSSV
    {
        "level": 2,
        "title": "5.1 WSSV — Vírus da Síndrome da Mancha Branca",
        "paragraphs": [
            "O vírus da síndrome da mancha branca (White Spot Syndrome Virus — WSSV) é, "
            "talvez, o patógeno mais devastador na história da carcinicultura mundial. "
            "Identificado pela primeira vez em Taiwan em 1992, espalhou-se rapidamente "
            "pelo Sudeste Asiático e, posteriormente, pela China, Índia, América Central, "
            "América do Sul, México e Estados Unidos. O Brasil registrou seu primeiro "
            "surto em 2005 no Estado de Santa Catarina, com expansão posterior para o "
            "Nordeste, onde a doença causou perdas consideráveis e reorganizou o setor.",

            "Taxonomicamente, o WSSV é um vírus de DNA de dupla fita, único representante "
            "do gênero Whispovirus, família Nimaviridae. Apresenta envelope lipoproteico "
            "e nucleocapsídeo bacilar característico, com cerca de 300 nanômetros de "
            "comprimento. Possui um dos maiores genomas entre vírus animais — entre 290 "
            "e 305 mil pares de bases —, com mais de 180 genes preditos. Sua "
            "extraordinária estabilidade ambiental (sobrevive longos períodos em água, "
            "sedimento e tecidos congelados) e sua ampla gama de hospedeiros (inclui "
            "praticamente todos os crustáceos decápodes) configuram-no como um dos "
            "patógenos mais difíceis de erradicar uma vez introduzido em uma fazenda.",

            "Os sinais clínicos da síndrome incluem perda de apetite, letargia, natação "
            "errática próxima às bordas dos viveiros, descoloração avermelhada do "
            "corpo, hepatopâncreas pálido, e, em alguns casos, manchas brancas "
            "característicos no exoesqueleto (depósitos cálcicos resultantes da "
            "desregulação da função epidérmica). Mortalidades acumuladas em surtos "
            "agudos frequentemente ultrapassam 90% em poucos dias. O diagnóstico "
            "definitivo é realizado por PCR (reação em cadeia da polimerase) ou por "
            "histopatologia, com observação dos corpos de inclusão característicos nos "
            "núcleos das células epiteliais.",

            "A relação entre o WSSV e a qualidade de água é particularmente bem "
            "documentada. Estudos experimentais e observações de campo concordam em "
            "vários pontos: a virulência do WSSV é maior em temperaturas entre 22 °C e "
            "28 °C, decaindo significativamente em temperaturas acima de 32 °C (efeito "
            "atribuído tanto à reduzida replicação viral quanto ao aprimoramento da "
            "resposta imune do camarão em temperaturas mais altas); flutuações abruptas "
            "de temperatura, salinidade e pH atuam como gatilhos para surtos em "
            "populações que portam o vírus em estado latente; níveis subótimos de "
            "oxigênio dissolvido (abaixo de 4 mg/L crônicos) aumentam significativamente "
            "a mortalidade em desafios virais; concentrações elevadas de amônia e "
            "nitrito potencializam a virulência ao comprometer a função imunológica.",

            "Essas observações levaram ao desenvolvimento de estratégias de manejo "
            "ambiental como ferramenta de controle do WSSV. A prática conhecida como "
            "'temperatura hipertérmica' — manutenção da água do viveiro acima de 32 °C "
            "por períodos prolongados — tem sido associada a redução da mortalidade em "
            "regiões e estações de risco. O uso de estufas plásticas (especialmente em "
            "sistemas BFT) também contribui para esse controle térmico. A "
            "biossegurança rigorosa — uso de pós-larvas SPF certificadas, desinfecção "
            "de equipamentos, controle de vetores como crustáceos selvagens e aves — "
            "permanece, contudo, a principal estratégia de prevenção.",

            "Não existe vacina ou tratamento curativo eficaz para o WSSV, e as "
            "intervenções clínicas se limitam ao manejo ambiental durante surtos: "
            "redução da alimentação, intensificação da aeração, redução do estresse "
            "(evitar transferências e despescas parciais), e, em casos críticos, "
            "despesca de emergência. O descarte total do ciclo (com posterior "
            "desinfecção rigorosa do viveiro entre ciclos) é frequentemente necessário.",
        ],
    },

    # 5.2 AHPND
    {
        "level": 2,
        "title": "5.2 AHPND / EMS — Vibrio parahaemolyticus",
        "paragraphs": [
            "A doença da necrose hepatopancreática aguda (Acute Hepatopancreatic "
            "Necrosis Disease — AHPND), inicialmente conhecida como síndrome da "
            "mortalidade precoce (Early Mortality Syndrome — EMS), foi identificada na "
            "China em 2009 e rapidamente espalhou-se pelo Sudeste Asiático e, "
            "posteriormente, pelo México e por outras regiões. Causou perdas estimadas "
            "em vários bilhões de dólares e reduziu substancialmente a produção de "
            "diversos países produtores. No Brasil, casos compatíveis com AHPND têm "
            "sido reportados de forma esporádica, mas a doença não atingiu status "
            "endêmico.",

            "O agente etiológico foi identificado como uma cepa específica de Vibrio "
            "parahaemolyticus (e, posteriormente, outras espécies de Vibrio: V. campbellii, "
            "V. owensii, V. punensis) que carrega um plasmídeo (pVA1) com genes para "
            "duas toxinas binárias do tipo Pir (PirA e PirB), homólogas das toxinas "
            "Pir de Photorhabdus luminescens. As toxinas Pir destroem o epitélio "
            "tubular do hepatopâncreas, levando à atrofia massiva do órgão e à morte do "
            "animal por falência do metabolismo digestivo e imunológico.",

            "Os sinais clínicos da AHPND incluem mortalidade aguda em pós-larvas e "
            "juvenis (tipicamente nos primeiros trinta a quarenta dias após a "
            "estocagem, embora possa ocorrer em fases posteriores), com hepatopâncreas "
            "atrofiado, pálido ou esbranquiçado, estômago e intestino vazios, "
            "letargia, e mortalidades cumulativas frequentemente acima de 70%. O "
            "diagnóstico definitivo combina histopatologia (descamação do epitélio "
            "hepatopancreático na ausência de causas virais) com PCR para detecção dos "
            "genes pirA/pirB.",

            "A relação entre AHPND e qualidade de água é fundamental. Vibrio "
            "parahaemolyticus é uma bactéria halofílica naturalmente presente em águas "
            "salinas e estuarinas. Em condições ambientais favoráveis — temperaturas "
            "elevadas (acima de 28 °C), salinidades moderadas (entre 5 e 30 partes por "
            "mil), elevadas cargas orgânicas, baixo oxigênio dissolvido, presença de "
            "matéria orgânica em decomposição — as populações de Vibrio podem "
            "multiplicar-se rapidamente, atingindo densidades muito superiores às "
            "encontradas em condições naturais. A interação entre essa carga "
            "bacteriana elevada, o estresse fisiológico do animal e a presença de "
            "cepas portadoras dos genes de virulência cria as condições para os "
            "surtos.",

            "As estratégias de controle e prevenção da AHPND combinam múltiplos "
            "elementos: uso de pós-larvas de origem certificada e livres de Vibrio "
            "patogênicos; manutenção rigorosa da qualidade de água; aplicação de "
            "probióticos (notadamente Bacillus spp.) para reduzir cargas de Vibrio; "
            "alimentação controlada para evitar acúmulo de ração não consumida; "
            "drenagem e seca rigorosas entre ciclos; suplementação de imunoestimulantes "
            "(beta-glucanos, nucleotídeos) na ração; e, em alguns casos, uso de "
            "bacteriófagos específicos contra cepas patogênicas de V. parahaemolyticus. "
            "A pesquisa atual também investiga o uso de probióticos competidores que "
            "produzam toxinas antagonistas ou que ocupem nichos ecológicos antes "
            "explorados pelos vibrios virulentos.",

            "Sistemas de bioflocos têm demonstrado, em vários estudos, capacidade de "
            "reduzir significativamente os casos de AHPND, presumivelmente pela "
            "competição microbiana exercida pela comunidade diversa dos bioflocos "
            "sobre os vibrios virulentos, pela melhoria da imunidade dos animais "
            "(através da nutrição complementar e dos imunoestimulantes naturais "
            "presentes nos flocos) e pela manutenção da qualidade da água em níveis "
            "estáveis. Esse padrão tem sido um dos fortes argumentos para a "
            "adoção do BFT em regiões com pressão epidemiológica elevada.",
        ],
    },

    # 5.3 EHP
    {
        "level": 2,
        "title": "5.3 EHP — Enterocytozoon hepatopenaei",
        "paragraphs": [
            "Enterocytozoon hepatopenaei (EHP) é um microsporídio (organismo "
            "intracelular obrigatório, hoje reclassificado como fungo) que parasita o "
            "hepatopâncreas dos camarões, causando uma síndrome de crescimento "
            "retardado (Slow Growth Syndrome) sem mortalidade aguda significativa. "
            "Descrito pela primeira vez em 2009 na Tailândia, o EHP tornou-se nos "
            "últimos anos uma das principais preocupações sanitárias da carcinicultura "
            "asiática, com expansão para outras regiões. Apesar da ausência de "
            "mortalidades, as perdas econômicas decorrentes do crescimento "
            "comprometido — com lotes desuniformes e tamanhos finais abaixo do "
            "esperado — são consideráveis.",

            "O ciclo de vida do EHP inclui esporos resistentes que sobrevivem no "
            "ambiente por longos períodos (estimativas indicam meses em sedimentos "
            "secos), permitindo transmissão horizontal entre ciclos. A "
            "contaminação pode ocorrer também via reprodutores infectados, pós-larvas "
            "contaminadas, ração contaminada, ou via vetores invertebrados. O "
            "diagnóstico é realizado por PCR de tecidos do hepatopâncreas ou de "
            "fezes, com técnicas modernas permitindo quantificação da carga parasitária.",

            "A relação entre EHP e qualidade de água é menos imediata que nas "
            "doenças bacterianas e virais, mas existe. A literatura indica que "
            "ambientes com sedimentos comprometidos (alta matéria orgânica, "
            "anaerobiose), com temperaturas mais altas e com cargas de Vibrio "
            "elevadas favorecem a manifestação clínica da infecção e o "
            "comprometimento do crescimento. A coinfecção EHP-Vibrio é particularmente "
            "danosa, com potencial para mortalidades além do retardo de crescimento "
            "isolado. A prevenção baseia-se em rigorosa preparação dos viveiros "
            "entre ciclos, uso de pós-larvas certificadas livres de EHP, biossegurança "
            "e manutenção da qualidade ambiental.",

            "O tratamento curativo é limitado: não existem medicamentos efetivos "
            "registrados para EHP em camarões, embora alguns aditivos alimentares "
            "(extratos vegetais, ácido fúmico) tenham sido testados com resultados "
            "modestos. As intervenções de manejo concentram-se na prevenção e no "
            "diagnóstico precoce para evitar a propagação a outras unidades.",
        ],
    },

    # 5.4 Vibrioses
    {
        "level": 2,
        "title": "5.4 Vibrioses em Geral",
        "paragraphs": [
            "Além da AHPND, diversas outras vibrioses afetam os camarões em "
            "carcinicultura, causadas por espécies como Vibrio harveyi, V. campbellii, "
            "V. alginolyticus, V. anguillarum, V. vulnificus, V. splendidus, entre "
            "outras. Os quadros clínicos variam: desde infecções sistêmicas agudas "
            "(septicemias bacterianas) até infecções crônicas localizadas (necroses "
            "apendiculares, infecções de exoesqueleto, infecções oculares). Em "
            "larviculturas e berçários, vibrioses constituem a principal causa de "
            "mortalidade.",

            "O traço comum a todas as vibrioses é o caráter oportunista dos "
            "patógenos: V. harveyi, V. alginolyticus e outros são habitantes "
            "rotineiros da microbiota da água e do intestino dos camarões, em "
            "concentrações tipicamente baixas e sem efeito clínico. Apenas quando "
            "fatores ambientais ou hospedeiros favorecem sua multiplicação — "
            "altas temperaturas, baixo oxigênio dissolvido, alta carga orgânica, "
            "estresse do animal — é que ocorrem as manifestações de doença. A "
            "estratégia de controle é, portanto, predominantemente ambiental e "
            "imunoestimulante, com uso terapêutico de antibióticos cada vez mais "
            "restrito por razões regulatórias e de resistência microbiana.",

            "Em sistemas modernos, o monitoramento periódico das populações de "
            "Vibrio na água e no hepatopâncreas dos camarões (por contagens em "
            "meio TCBS — Thiosulfate-Citrate-Bile-Sucrose, ou por técnicas "
            "moleculares de qPCR específicas) é prática recomendada. Limiares de "
            "alerta tipicamente situam-se em torno de 10^3 UFC/mL de Vibrio totais "
            "na água e 10^4 UFC/g no hepatopâncreas. Acima desses valores, "
            "intervenções preventivas — aplicação de probióticos, ajuste do manejo "
            "alimentar, revisão da qualidade da água — devem ser consideradas.",

            "O uso de antibióticos em carcinicultura tem se reduzido drasticamente "
            "nas últimas décadas, tanto por regulamentações de segurança alimentar "
            "(presença de resíduos em produtos exportados) quanto por preocupações "
            "sobre a emergência de resistência antimicrobiana. Substitutos têm "
            "incluído probióticos, prebióticos, beta-glucanos, nucleotídeos, "
            "ácidos orgânicos, extratos vegetais (alho, orégano, gengibre, "
            "açafrão), bacteriófagos, e óleos essenciais. A combinação dessas "
            "abordagens com manejo ambiental rigoroso é a base da chamada "
            "'aquicultura sem antibióticos' que avança rapidamente em mercados "
            "premium.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 6 - MONITORAMENTO
    # ============================================================
    {
        "level": 1,
        "title": "6. MONITORAMENTO, BIOSSEGURANÇA E BOAS PRÁTICAS",
        "paragraphs": [
            "A excelência operacional em carcinicultura depende de sistemas robustos "
            "de monitoramento, da implementação rigorosa de protocolos de "
            "biossegurança e da aderência a um conjunto de boas práticas amplamente "
            "consolidadas na literatura técnica internacional. Este capítulo final "
            "sintetiza os elementos práticos que possibilitam traduzir o conhecimento "
            "técnico-científico apresentado nos capítulos anteriores em desempenho "
            "produtivo sustentável e seguro.",
        ],
    },

    {
        "level": 2,
        "title": "6.1 Programas de Monitoramento Ambiental",
        "paragraphs": [
            "Um programa eficaz de monitoramento ambiental em uma fazenda de camarão "
            "combina medições in situ (oxigênio, temperatura, pH, salinidade) com "
            "análises laboratoriais (amônia, nitrito, nitrato, alcalinidade, "
            "sólidos suspensos, clorofila) e com avaliações biológicas (contagens "
            "bacterianas, observações microscópicas do plâncton, análises "
            "histopatológicas pontuais). A frequência e a profundidade dependem da "
            "intensidade do sistema, da fase do ciclo e do nível de risco "
            "epidemiológico vigente.",

            "Em sistemas semi-intensivos tradicionais, recomenda-se monitoramento "
            "in situ duas vezes ao dia (madrugada e fim de tarde) dos parâmetros "
            "críticos (oxigênio dissolvido, temperatura, pH), com análises "
            "semanais de nitrogênio amoniacal, nitrito, alcalinidade e "
            "transparência. Em sistemas intensivos e BFT, a frequência aumenta "
            "consideravelmente, com monitoramento contínuo de oxigênio dissolvido "
            "via sondas fixas e análises diárias ou bidiárias dos demais "
            "parâmetros. Em sistemas RAS, o monitoramento é majoritariamente "
            "automatizado e contínuo.",

            "O registro sistemático dos dados — em planilhas, em softwares "
            "específicos de gestão, ou em sistemas integrados de automação — é "
            "essencial para a identificação de tendências, para a tomada de "
            "decisão informada, para a defesa documental em casos de problemas "
            "sanitários, e para a melhoria contínua dos processos. A construção "
            "de séries históricas permite, ao longo dos anos, identificar padrões "
            "sazonais, prever situações de risco e calibrar estratégias de manejo.",

            "Os equipamentos de monitoramento variam em sofisticação e custo, "
            "desde kits colorimétricos manuais (econômicos, mas com precisão "
            "limitada e demanda de tempo operacional) até sondas multiparâmetro "
            "telemétricas (alto custo inicial, baixo custo marginal, alta "
            "precisão). A escolha deve considerar o porte da operação, o "
            "orçamento disponível e a capacidade técnica da equipe. "
            "Independentemente do nível tecnológico, a calibração periódica "
            "dos equipamentos com soluções-padrão é prática inegociável.",
        ],
    },

    {
        "level": 2,
        "title": "6.2 Biossegurança em Carcinicultura",
        "paragraphs": [
            "A biossegurança em carcinicultura é o conjunto de práticas que visam "
            "minimizar a entrada, a multiplicação e a disseminação de agentes "
            "patogênicos em sistemas de produção. Os princípios são derivados da "
            "epidemiologia veterinária e foram adaptados à realidade aquícola, "
            "com elementos específicos ligados à natureza aberta dos sistemas e "
            "à elevada conectividade ecológica das águas naturais.",

            "Os principais elementos de um programa de biossegurança incluem: "
            "controle rigoroso do material genético introduzido (uso de "
            "pós-larvas certificadas SPF/SPR, com testes de PCR para os "
            "principais patógenos antes da estocagem); filtragem e desinfecção "
            "da água de abastecimento (filtros de areia, filtros telados, "
            "cloração controlada com descloração antes do uso); barreiras "
            "físicas contra vetores invertebrados e vertebrados (telas "
            "perimetrais contra crustáceos selvagens; redes contra aves "
            "piscívoras; cercas contra mamíferos); protocolos de "
            "desinfecção entre ciclos (drenagem, secagem prolongada, "
            "calagem, eventualmente uso de cal viva ou hipoclorito); "
            "controles de circulação de pessoas e equipamentos (uso de "
            "pedilúvios, desinfecção de calçados e ferramentas, restrição "
            "de visitantes); e monitoramento sanitário regular (exames "
            "histopatológicos amostrais, PCR de rotina, observação clínica).",

            "A separação entre setores (larvicultura, berçário, engorda, "
            "tratamento de efluente) deve ser estabelecida com fluxos "
            "operacionais que evitem cruzamentos entre áreas limpas e áreas "
            "sujas. Em fazendas de grande porte, divisões por unidades "
            "epidemiológicas (que podem ser isoladas em caso de surto) são "
            "recomendadas. O treinamento da equipe e a documentação dos "
            "protocolos são componentes indispensáveis.",

            "A biossegurança não é apenas defensiva mas também ativa: a "
            "vigilância epidemiológica regional, a participação em redes de "
            "alerta sanitário, a comunicação proativa com autoridades "
            "veterinárias e a cooperação entre produtores são elementos que "
            "fortalecem a capacidade coletiva de resposta a ameaças emergentes. "
            "A experiência da carcinicultura mundial tem mostrado, repetidamente, "
            "que a chegada de novos patógenos em uma região depende, em larga "
            "medida, da resposta articulada do setor.",
        ],
    },

    {
        "level": 2,
        "title": "6.3 Boas Práticas de Manejo (BMP)",
        "paragraphs": [
            "As Boas Práticas de Manejo (Best Management Practices — BMP) em "
            "carcinicultura formam um corpus técnico-normativo que orienta a "
            "operação responsável, eficiente e sustentável das fazendas. "
            "Diversas iniciativas internacionais — Global Aquaculture Alliance "
            "(GAA), Aquaculture Stewardship Council (ASC), Best Aquaculture "
            "Practices (BAP) — codificaram conjuntos de BMPs em padrões "
            "certificáveis que orientam o mercado e os produtores.",

            "Os principais grupos de práticas incluem: práticas de localização "
            "(escolha de sítios que minimizem impactos ambientais e que "
            "ofereçam condições naturais favoráveis); práticas de projeto "
            "(dimensionamento adequado de viveiros, sistemas de aeração, "
            "estruturas de captação e descarga); práticas de operação "
            "(densidades de estocagem racionais, alimentação controlada, "
            "monitoramento ambiental); práticas sanitárias (biossegurança, "
            "vigilância, uso responsável de medicamentos); práticas de "
            "tratamento de efluentes (bacias de sedimentação, "
            "fitoremediação, sistemas integrados); práticas sociais (relações "
            "trabalhistas justas, integração com comunidades locais); e "
            "práticas de rastreabilidade (documentação completa da cadeia "
            "produtiva, com registros que permitam acompanhar cada lote de "
            "produto desde a pós-larva até o cliente final).",

            "A adesão a esses padrões, embora muitas vezes percebida como "
            "custo adicional, frequentemente se reflete em vantagens "
            "competitivas: acesso a mercados premium (Estados Unidos, Europa, "
            "Japão), preços mais elevados, maior estabilidade comercial, "
            "menor incidência de problemas sanitários e ambientais, e maior "
            "atratividade para investimentos. A tendência mundial é de "
            "convergência crescente dos sistemas produtivos em direção às "
            "BMPs, com pressão tanto regulatória (legislações ambientais e "
            "sanitárias cada vez mais rigorosas) quanto de mercado "
            "(exigências dos compradores institucionais).",

            "No contexto brasileiro, a carcinicultura está sujeita a um "
            "conjunto de normas regulatórias federais (licenciamento "
            "ambiental, sanitário, fiscal) e estaduais. A Associação "
            "Brasileira de Criadores de Camarão (ABCC) e instituições de "
            "pesquisa (Embrapa Meio-Norte, IFCE, universidades federais) "
            "publicaram diretrizes técnicas adaptadas à realidade nacional, "
            "que devem ser consultadas pelos produtores. A integração entre "
            "as boas práticas globais e as especificidades regionais "
            "(climáticas, ecológicas, sociais, regulatórias) constitui um "
            "trabalho contínuo do setor.",
        ],
        "page_break": True,
    },

    # ============================================================
    # CAP 7 - CONSIDERAÇÕES FINAIS
    # ============================================================
    {
        "level": 1,
        "title": "7. CONSIDERAÇÕES FINAIS",
        "paragraphs": [
            "Este compêndio percorreu, ao longo de seis capítulos densos, o vasto "
            "território da qualidade de água em carcinicultura — desde os "
            "fundamentos físico-químicos dos parâmetros isolados até a "
            "complexidade integrada dos sistemas de cultivo modernos, passando "
            "pelas interações entre o ambiente e as enfermidades que ameaçam o "
            "sucesso da atividade. Algumas mensagens centrais merecem ser "
            "destacadas em jeito de síntese final.",

            "A primeira é a de que a qualidade de água em viveiros de camarão é "
            "um sistema, não uma coleção de variáveis isoladas. Cada parâmetro "
            "se conecta aos demais por relações químicas, biológicas e "
            "ecológicas que não podem ser ignoradas. O bom manejo nasce, antes "
            "de tudo, do entendimento dessas conexões — entre temperatura e "
            "oxigênio, entre pH e amônia, entre alcalinidade e nitrificação, "
            "entre matéria orgânica e gás sulfídrico, entre sólidos suspensos e "
            "fotossíntese, entre estresse fisiológico e suscetibilidade a "
            "doenças. Listas de valores-alvo são úteis, mas insuficientes; o "
            "técnico bem formado lê o conjunto da água como um médico lê o "
            "conjunto dos sinais de seu paciente.",

            "A segunda é a de que a tecnologia avançou consideravelmente nas "
            "duas últimas décadas, e hoje o produtor dispõe de um arsenal "
            "amplo de soluções — bioflocos, recirculação, probióticos, "
            "monitoramento contínuo, automação, biotecnologia — que tornam "
            "possíveis níveis de produtividade e de biossegurança "
            "anteriormente impensáveis. Essas tecnologias, contudo, exigem "
            "capacitação técnica, investimento e disciplina operacional para "
            "render seus benefícios; sua mera adoção não substitui a "
            "competência humana que as opera.",

            "A terceira é a de que a sanidade não se compra: ela se constrói, "
            "no cotidiano da fazenda, por meio de práticas consistentes de "
            "biossegurança, vigilância e gestão ambiental. As epizootias "
            "que reconfiguraram a carcinicultura mundial — o WSSV nos anos "
            "1990, a AHPND nos anos 2010, e os patógenos emergentes que "
            "certamente virão — demonstraram, em todas as ocasiões, que "
            "fazendas com programas robustos de biossegurança e qualidade "
            "ambiental sofrem perdas substancialmente menores que fazendas "
            "menos preparadas. O investimento em ambiente é, portanto, "
            "investimento em resistência sistêmica.",

            "A quarta é a de que a sustentabilidade ambiental da carcinicultura "
            "passa, necessariamente, pela qualidade de água — interna (do "
            "viveiro, que sustenta o animal) e externa (dos efluentes, que "
            "impactam o entorno). As tecnologias modernas tornam possível, "
            "pela primeira vez na história da atividade, conciliar elevadas "
            "produtividades com mínimo impacto ambiental. Sistemas BFT bem "
            "operados emitem efluentes com cargas de nitrogênio e fósforo "
            "ordens de magnitude inferiores às de viveiros tradicionais "
            "equivalentes; sistemas RAS aproximam-se de descarga zero. Essa "
            "convergência entre lucratividade, segurança alimentar e "
            "responsabilidade ambiental define o caminho da carcinicultura do "
            "século XXI.",

            "Finalmente, é digno de nota o caráter multidisciplinar do "
            "conhecimento envolvido. Uma fazenda de camarão moderna integra "
            "conhecimentos de biologia (fisiologia, ecologia, imunologia), "
            "química (química aquática, bioquímica), engenharia (hidráulica, "
            "elétrica, automação), microbiologia, patologia, nutrição, "
            "estatística, economia, gestão e sustentabilidade. O sucesso "
            "operacional depende da articulação competente entre esses "
            "saberes — entre o conhecimento técnico-científico que avança "
            "rapidamente nas universidades e centros de pesquisa, e a "
            "experiência prática acumulada nas fazendas, no diálogo cotidiano "
            "com a água, o sedimento e os animais. Este compêndio buscou "
            "contribuir para essa articulação, sintetizando para o leitor "
            "técnico um panorama atualizado e cientificamente embasado de "
            "um tema que está, e provavelmente seguirá estando, no coração "
            "da carcinicultura mundial.",
        ],
        "page_break": True,
    },
]
