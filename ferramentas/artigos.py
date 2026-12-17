"""
CADERNO TÉCNICO: lista de artigos e textos dos artigos gerados.

LISTA   ordem em que aparecem no caderno. A home mostra os seis primeiros publicados.
        (arquivo em blog/artigos/ sem .html, assunto, título)
TEXTOS  artigos montados pelo gerador. Os que estão em LISTA e não estão aqui foram escritos à mão em blog/artigos/.
        Campos: servico (página ligada ao artigo), desc (Google), resumo (abaixo do título), corpo (HTML),
                rascunho (True = só aparece com  gerar_paginas.py --previa)
Depois de mudar:  python3 ferramentas/gerar_paginas.py
"""

LISTA = [
    ("planejamento-icamento", "Rigging", "Planejamento de içamento: dados antes do plano"),
    ("seguranca-de-maquinas", "NR-12", "Segurança de máquinas começa pelo contexto"),
    ("inspecao-tecnica", "Laudos", "O que organiza uma inspeção técnica?"),
    ("quando-o-predio-precisa-de-avcb", "PPCI", "Quando o prédio precisa de AVCB em Minas Gerais"),
    ("linha-de-vida-o-que-o-projeto-define", "Linha de vida", "Linha de vida: o que o projeto define antes da instalação"),
    ("empresa-precisa-de-responsavel-tecnico", "RT", "Sua empresa precisa de responsável técnico no CREA?"),
    ("do-croqui-ao-desenho-de-fabricacao", "Projeto de máquinas", "Do croqui ao desenho que a oficina consegue fabricar"),
    ("projeto-hvac", "Projeto HVAC", "O que entra em um projeto HVAC — e o que fica fora dele"),
    ("ventilacao-renovacao-ar", "Ventilação", "Renovação do ar começa pela compreensão do espaço"),
    ("coordenacao-interdisciplinar", "Coordenação", "Por que as interfaces entre projetos importam"),
]

TEXTOS = {
    "quando-o-predio-precisa-de-avcb": {
        "servico": "ppci.html",
        "desc": "O que são PSCIP, AVCB e CLCB em Minas Gerais, quando o projeto contra incêndio é exigido e o que separar antes de começar.",
        "resumo": "PSCIP, AVCB, CLCB: três siglas que aparecem juntas e significam coisas diferentes. Entender cada uma evita pagar pelo documento errado.",
        "corpo": '''
        <p>Quase sempre a conversa começa com uma exigência: o alvará, o banco, a seguradora ou o locador pediu o AVCB. O primeiro passo não é desenhar planta. É descobrir em que tipo de processo o imóvel se encaixa.</p>
        <h2>O que cada sigla significa</h2>
        <p><strong>PSCIP</strong> é o Processo de Segurança Contra Incêndio e Pânico, nome usado em Minas Gerais para o que muita gente conhece como PPCI. <strong>AVCB</strong> é o Auto de Vistoria do Corpo de Bombeiros, emitido quando a edificação está regular. <strong>CLCB</strong> é o Certificado de Licenciamento, usado em situações de licenciamento mais simples.</p>
        <h2>O que define a exigência</h2>
        <p>O uso do imóvel, a área, a altura e o nível de risco. Uma loja pequena, um galpão com depósito e um salão de festas seguem caminhos diferentes, e há casos dispensados de licenciamento. A regra está na Instrução Técnica 01 do Corpo de Bombeiros de Minas.</p>
        <h2>Quando um prédio regular deixa de estar</h2>
        <p>Ampliação, mudança de uso, alteração de layout e troca de equipamentos podem deixar o projeto aprovado desatualizado. O AVCB também tem validade, e a orientação do Estado é pedir a renovação antes do vencimento.</p>
        <h2>Quanto tempo leva</h2>
        <p>O prazo tem três partes: elaborar o projeto, adequar o prédio e passar pela análise e pela vistoria. O portal do Estado informa 30 dias para a análise e 10 dias úteis para a vistoria (consulta em dezembro de 2026). A adequação costuma ser a parte mais variável, porque depende do que falta instalar.</p>
        <p class="destaque">Para começar, separe: uso e área do imóvel, planta de arquitetura, AVCB ou projeto anterior e, se houver, a notificação recebida.</p>''',
    },
    "linha-de-vida-o-que-o-projeto-define": {
        "servico": "seguranca-do-trabalho.html",
        "desc": "Vão, cabo, ancoragem, número de usuários e zona livre de queda: o que o projeto de linha de vida precisa responder antes da instalação.",
        "resumo": "Esticar um cabo entre dois pontos é fácil. Saber se ele segura uma pessoa caindo, e se ela para antes do chão, é o que o projeto responde.",
        "corpo": '''
        <p>Uma linha de vida parece simples, e por isso é comum ver cabo preso em viga, tubo ou chumbador que ninguém calculou. O problema só aparece no dia da queda.</p>
        <h2>A força é maior do que o peso da pessoa</h2>
        <p>Na queda, o sistema precisa frear um corpo em movimento. Em uma linha horizontal, o cabo quase reto multiplica essa força nas extremidades. Por isso o ponto de ancoragem pode receber uma carga muitas vezes maior do que o peso de quem está conectado.</p>
        <h2>O que o projeto define</h2>
        <p>A distância entre postes, o diâmetro e a pré-tensão do cabo, o absorvedor de energia, a fixação e quantas pessoas podem usar ao mesmo tempo. Também verifica a estrutura que recebe tudo isso: laje, viga ou telhado.</p>
        <h2>Zona livre de queda</h2>
        <p>É a altura necessária para a pessoa parar antes de bater em algo. Soma a flecha do cabo, o talabarte, a abertura do absorvedor, a distância até os pés e uma folga. Se a altura disponível for menor, a linha segura a força, mas a pessoa atinge o piso do mesmo jeito. Aí é preciso mudar a solução.</p>
        <h2>E quando é provisória?</h2>
        <p>A queda não sabe que a linha é temporária: as forças são as mesmas. A NR-35 trata da ancoragem como assunto de profissional legalmente habilitado, e o sistema precisa de inspeção antes e durante o uso.</p>
        <p class="destaque">Para um orçamento, ajudam: fotos do local, altura, dimensões da área, tipo de serviço e número de pessoas conectadas.</p>''',
    },
    "empresa-precisa-de-responsavel-tecnico": {
        "servico": "responsabilidade-tecnica.html",
        "desc": "Quando a empresa precisa de registro no CREA e de responsável técnico, o que é ART de cargo ou função e o que o RT faz na prática.",
        "resumo": "A dúvida costuma chegar junto com uma notificação ou com um contrato parado. O critério é o que a empresa faz, não o tamanho dela.",
        "corpo": '''
        <p>Locadora de equipamentos, empresa de munck, fabricante de estruturas, oficina de manutenção industrial: muitas descobrem a exigência quando um cliente pede a certidão do CREA para liberar a entrada na obra.</p>
        <h2>O que a regra olha</h2>
        <p>A Resolução 1.121/2019 do Confea torna o registro obrigatório para a empresa que tem como atividade básica, ou que executa para terceiros, serviços de profissões fiscalizadas pelo sistema Confea/Crea. O contrato social e o serviço prestado de fato contam mais do que o nome da empresa.</p>
        <h2>Onde entra o responsável técnico</h2>
        <p>A empresa registrada indica ao menos um profissional com atribuição compatível com a atividade. O vínculo é formalizado por uma ART de cargo ou função, diferente da ART registrada em cada serviço.</p>
        <h2>O que o RT faz de verdade</h2>
        <p>Em uma locadora de elevadores de obra, por exemplo: visita os equipamentos instalados, confere montagem e dispositivos de segurança, aponta a manutenção e mantém o registro em dia. O papel assinado sem esse acompanhamento é um risco para a empresa e para o engenheiro.</p>
        <h2>Antes de contratar</h2>
        <p>Confirme se a formação do engenheiro cobre a atividade da empresa, com que frequência ele vai acompanhar o trabalho e quais ARTs estão incluídas. Na dúvida sobre o enquadramento, consulte também o CREA-MG.</p>
        <p class="destaque">Para avaliar o seu caso: atividade registrada (CNAE), serviços prestados, equipamentos, cidades de atuação e a exigência recebida.</p>''',
    },
    "do-croqui-ao-desenho-de-fabricacao": {
        "servico": "projetos-de-maquinas.html",
        "desc": "O que precisa existir entre a ideia e a fabricação de uma máquina ou peça: função, carga, material, tolerância e lista de peças.",
        "resumo": "Todo projeto de máquina começa com alguém explicando com as mãos. O trabalho é transformar essa explicação em algo que a oficina corta, usina e monta sem adivinhar.",
        "corpo": '''
        <p>Um croqui resolve muita coisa dentro da própria oficina. Quando a peça vai para outro fornecedor, precisa ser repetida ou vai segurar carga, ele deixa perguntas em aberto, e cada um responde de um jeito.</p>
        <h2>Primeiro, a função</h2>
        <p>O que a máquina precisa fazer, com que carga, quantas vezes por hora e em que ambiente. Essas respostas definem o material, o acionamento e o tamanho das peças. Mudar isso no papel custa pouco; mudar depois do aço cortado custa a peça.</p>
        <h2>Cálculo antes do detalhe</h2>
        <p>Com a carga definida, verificam-se os pontos críticos: solda, eixo, pino, parafuso, flambagem. A simulação ajuda a ver onde a tensão se concentra, mas depende de carregamento e apoio corretos.</p>
        <h2>O que faz um desenho ser fabricável</h2>
        <p>Cotas que o operador consegue medir, tolerância apertada só onde há encaixe, material especificado, solda indicada e lista de peças com o que se compra pronto. Tolerância fechada na peça inteira deixa o orçamento mais caro sem melhorar o funcionamento.</p>
        <h2>E quando a peça já existe</h2>
        <p>Na engenharia reversa, mede-se a peça atual, gasta ou quebrada. Antes de copiar, vale olhar a fratura e o desgaste: repetir a geometria pode repetir a quebra.</p>
        <p class="destaque">Para começar, bastam: fotos, croqui com medidas principais, carga ou função e a quantidade a fabricar.</p>''',
    },
}
