"""
CONTEÚDO DAS PÁGINAS DE SERVIÇO — é aqui que se mexe nos textos.

Depois de alterar, rode na raiz do repositório:   python3 ferramentas/gerar_paginas.py

SERVICOS    uma entrada por serviço, na ordem em que aparecem nas abas, no carrossel e na lista da home.
REALIZADOS  serviços já executados (página servicos-realizados.html).
EMPRESAS    empresas atendidas, com ou sem logo (faixa na home).
"""

# ---------------------------------------------------------------------------------------------------------------
# DADOS DO SITE. O que estiver vazio ("" ou []) simplesmente não aparece.
#   URL          endereço público, com barra no fim. Com domínio próprio (ex.: "https://dpgengenharia.com.br/") o
#                gerador cria o arquivo CNAME. Só troque depois de apontar o DNS para o GitHub Pages (ver README).
#   EMAIL        e-mail comercial: aparece no contato e no rodapé.
#   AVALIACOES   link do perfil no Google Meu Negócio.
#   ANALYTICS    código do Google Analytics ("G-XXXXXXXXXX"). Só carrega se o visitante aceitar o aviso de cookies.
#   FOTO_RT      ("arquivo em assets/", "descrição"): foto do engenheiro na home, no lugar da foto de banco de imagens.
#   DEPOIMENTOS  [("texto", "nome", "cargo e empresa")]: só depoimento real e autorizado.
URL = "https://engenhariadpg.github.io/site-consultoria/"
EMAIL = ""
AVALIACOES = ""
ANALYTICS = ""
FOTO_RT = ()
DEPOIMENTOS = []

# Descrição de cada norma citada. As páginas só usam a chave; o texto vem daqui.
NORMAS = {
    "NR-11": "Transporte, movimentação, armazenagem e manuseio de materiais",
    "NR-12": "Segurança no trabalho em máquinas e equipamentos",
    "NR-13": "Caldeiras, vasos de pressão, tubulações e tanques metálicos",
    "NR-18": "Segurança e saúde no trabalho na indústria da construção",
    "NR-35": "Trabalho em altura",
    "ABNT NBR ISO 12100": "Segurança de máquinas: apreciação e redução de riscos",
    "ABNT NBR ISO 13849-1": "Partes de sistemas de comando relacionadas à segurança",
    "ABNT NBR ISO 13850": "Função de parada de emergência",
    "ABNT NBR ISO 14119": "Dispositivos de intertravamento associados às proteções",
    "ABNT NBR ISO 4309": "Cabos de aço de equipamentos de içamento: inspeção e descarte",
    "ABNT NBR 8400": "Equipamentos de elevação e movimentação de carga",
    "ABNT NBR 8800": "Projeto de estruturas de aço",
    "ABNT NBR 16200": "Elevadores de canteiros de obras com cabina guiada verticalmente",
    "ABNT NBR 16325": "Dispositivos de ancoragem contra quedas",
    "ABNT NBR 16489": "Proteção individual para trabalho em altura: seleção, uso e manutenção",
    "Decreto MG 47.998/2020": "Regulamento de segurança contra incêndio e pânico de Minas Gerais",
    "IT 01 CBMMG": "Procedimentos administrativos e medidas exigidas",
    "IT 08 CBMMG": "Saídas de emergência em edificações",
    "IT 16 CBMMG": "Sistema de proteção por extintores",
    "IT 17 CBMMG": "Hidrantes e mangotinhos",
    "ABNT NBR 10898": "Sistema de iluminação de emergência",
    "ABNT NBR 17240": "Sistemas de detecção e alarme de incêndio",
    "ASME B30.5 · B30.9": "Guindastes móveis e lingas",
    "ISO 2768": "Tolerâncias gerais para cotas sem indicação",
    "Lei 6.496/1977": "Anotação de Responsabilidade Técnica (ART)",
    "Res. Confea 1.137": "Emissão de ART e acervo técnico",
}

# Campos de cada serviço:
#   arquivo, aba (nome curto), nome, opcao (item do formulário), desenho (função em gerar_servicos.py), escuro (capa escura?)
#   titulo, texto (capa) | resumo, tags (lista da home) | seo_titulo, seo_desc
#   itens [(título, texto)] | quando [situações] | entrega [documentos] | normas [(chave de NORMAS, onde aparece)]
#   figura (opcional): (função em gerar_pranchas.py, título, tipo, legenda, escura?)
#   envie [o que o cliente deve ter em mãos] | duvidas [(pergunta, resposta)]
#   artigo (opcional): (arquivo, assunto, título)
SERVICOS = [
    {
        "arquivo": "plano-de-rigging.html", "aba": "Rigging", "nome": "Plano de rigging e içamento", "opcao": "Plano de rigging / içamento",
        "desenho": "guindaste", "escuro": False,
        "titulo": "Plano de rigging para içar sem improviso.",
        "texto": "Estudo da carga, do guindaste, da amarração e do terreno, com elevação, planta, memorial de cálculo e ART.",
        "resumo": "Estudo da carga, do raio e da capacidade do guindaste, amarração, patolamento e sequência da operação, em elevação e planta.",
        "tags": ["NR-11", "NR-18", "NBR ISO 4309", "ASME B30.5"],
        "seo_titulo": "Plano de Rigging e Içamento de Cargas em Juiz de Fora",
        "seo_desc": "Plano de rigging com cálculo de carga, raio, patolamento e amarração, em elevação e planta, com ART. Juiz de Fora e Minas Gerais.",
        "itens": [
            ("Estudo da carga", "Peso, centro de gravidade, pontos de pega e acessórios somados à carga bruta."),
            ("Escolha e posição do guindaste", "Raio, comprimento de lança, ângulo e capacidade na tabela da máquina que vai para a obra."),
            ("Patolamento e solo", "Reação em cada sapata e dimensionamento dos dormentes ou placas para a resistência do terreno."),
            ("Amarração", "Lingas, manilhas e balancins dimensionados para o ângulo real de trabalho."),
            ("Instalação de equipamentos em obra", "Acesso, descarga e posicionamento de chillers, geradores, máquinas e estruturas, com as interferências resolvidas no desenho."),
        ],
        "quando": ["O equipamento vai para a cobertura ou passa por cima de área ocupada", "Há rede elétrica, prédio vizinho ou pouco espaço para patolar", "Dois guindastes içam a mesma carga", "A construtora ou a indústria exige o plano para liberar a entrada"],
        "entrega": ["Elevação e planta cotadas", "Memorial de cálculo", "Sequência da operação", "ART registrada"],
        "normas": [("NR-11", "Operação e equipamentos de içamento"), ("NR-18", "Movimentação de cargas em obra"), ("ABNT NBR ISO 4309", "Condição dos cabos de aço"), ("ABNT NBR 8800", "Balancins, bases e suportes"), ("ASME B30.5 · B30.9", "Guindaste móvel e amarração")],
        "artigo": ("planejamento-icamento", "Rigging", "Planejamento de içamento: dados antes do plano"),
        "envie": ["Peso e dimensões da carga", "Altura e distância até o ponto final", "Fotos do local e da rua", "Modelo do guindaste, se já estiver definido"],
        "duvidas": [
            ("Já contratei o guindaste. Ainda dá para fazer o plano?", "Dá. O plano é feito com a tabela de carga da máquina contratada. Se ela não atender ao raio ou ao peso, você fica sabendo antes do dia do içamento."),
            ("Não sei o peso exato da carga. E agora?", "Comece com o que tiver: placa, manual, desenho ou dimensões e material. O peso pode ser calculado, e a incerteza entra como margem no plano."),
            ("O plano serve para mais de um içamento?", "Serve quando carga, guindaste, posição e terreno são os mesmos. Se um deles mudar, o plano precisa ser revisado."),
        ],
    },
    {
        "arquivo": "adequacao-de-maquinas.html", "aba": "Adequação NR-12", "nome": "Adequação de máquinas à NR-12", "opcao": "Adequação de máquina / NR-12",
        "desenho": "serra", "escuro": False,
        "titulo": "A máquina protegida, e ainda produzindo.",
        "texto": "Apreciação de riscos e projeto de proteções, intertravamentos e comandos para adequar máquinas novas, usadas ou antigas à NR-12.",
        "resumo": "Apreciação de riscos, projeto de proteções e dispositivos de segurança e plano de adequação com prioridades.",
        "tags": ["NR-12", "NBR ISO 12100", "NBR ISO 13849-1"],
        "seo_titulo": "Adequação de Máquinas à NR-12 em Juiz de Fora",
        "seo_desc": "Adequação de máquinas à NR-12: apreciação de riscos, projeto de proteções, intertravamentos e laudo com ART. Juiz de Fora e Minas Gerais.",
        "itens": [
            ("Apreciação de riscos", "Perigos levantados na máquina em uso, com estimativa antes e depois de cada medida."),
            ("Proteções fixas e móveis", "Grades, coifas e enclausuramentos desenhados para fabricar, com acesso para limpeza e manutenção."),
            ("Comandos e intertravamentos", "Definição de chaves, cortinas de luz, comando bimanual, parada de emergência e categoria exigida."),
            ("Plano de adequação", "Correções em ordem de prioridade, para a empresa programar custo e parada de máquina."),
            ("Verificação final", "Conferência do que foi instalado e laudo de conformidade quando os requisitos estiverem atendidos."),
        ],
        "quando": ["A empresa foi notificada ou quer se antecipar à fiscalização", "A máquina é antiga e não tem proteção nem manual", "Houve acidente ou quase acidente", "Uma máquina usada foi comprada ou mudou de lugar"],
        "entrega": ["Apreciação de riscos", "Projeto das proteções", "Plano de adequação", "Laudo e ART"],
        "normas": [("NR-12", "Requisitos da máquina e da instalação"), ("ABNT NBR ISO 12100", "Apreciação de riscos"), ("ABNT NBR ISO 13849-1", "Circuito de segurança"), ("ABNT NBR ISO 13850", "Botões e cabos de emergência"), ("ABNT NBR ISO 14119", "Chaves das proteções móveis")],
        "figura": ("prensa", "Adequação de uma prensa", "Projeto de proteções", "Cortina de luz, proteções fixas, comando bimanual e emergência definidos pela apreciação de riscos.", False),
        "artigo": ("seguranca-de-maquinas", "NR-12", "Segurança de máquinas começa pelo contexto"),
        "envie": ["Fotos da máquina por todos os lados", "Marca, modelo e ano, se houver placa", "O que a máquina produz e quem opera", "Notificação ou laudo anterior, se existir"],
        "duvidas": [
            ("Recebi uma notificação. O que faço primeiro?", "Separe o documento e veja o prazo que ele dá. Com a notificação e as fotos da máquina já dá para definir o escopo e a ordem das correções."),
            ("A máquina precisa parar durante a adequação?", "O levantamento costuma ser feito com ela em uso. A parada fica para a instalação das proteções, que pode ser programada por etapas."),
            ("Vale a pena adequar máquina antiga?", "Depende do custo das proteções frente ao valor e ao uso da máquina. A apreciação de riscos mostra isso antes de você gastar com fabricação."),
        ],
    },
    {
        "arquivo": "projetos-de-maquinas.html", "aba": "Projetos de máquinas", "nome": "Projetos de máquinas e componentes", "opcao": "Projeto ou reprojeto mecânico",
        "desenho": "mesa", "escuro": True,
        "titulo": "Da necessidade ao desenho que a oficina fabrica.",
        "texto": "Projeto de máquinas, dispositivos e estruturas metálicas, com cálculo, simulação e detalhamento para fabricação.",
        "resumo": "Máquinas, dispositivos e peças: cálculo, simulação estrutural, engenharia reversa e desenho para fabricação.",
        "tags": ["NBR 8400", "NBR 8800", "ISO 2768"],
        "seo_titulo": "Projetos de Máquinas e Estruturas Metálicas em Juiz de Fora",
        "seo_desc": "Projeto de máquinas, dispositivos e estruturas metálicas, com simulação, engenharia reversa e desenho de fabricação. Juiz de Fora e Minas Gerais.",
        "itens": [
            ("Máquinas e dispositivos especiais", "Equipamentos feitos para um processo específico, do conceito ao conjunto detalhado."),
            ("Estruturas, bases e suportes", "Balancins, plataformas, suportes e bases de equipamento dimensionados para a carga real."),
            ("Engenharia reversa", "Levantamento de peças sem desenho, para repor, corrigir ou nacionalizar."),
            ("Simulação estrutural", "Tensões e deformações verificadas antes de cortar o aço."),
            ("Automatização", "Definição de acionamentos, sensores e sequência de funcionamento junto com a mecânica."),
        ],
        "quando": ["O equipamento de mercado não atende ao processo", "A peça quebra sempre no mesmo lugar", "O fabricante não existe mais e falta desenho", "A oficina precisa de desenho para orçar e fabricar"],
        "entrega": ["Conjunto e detalhamento", "Lista de materiais", "Memorial de cálculo", "ART do projeto"],
        "normas": [("ABNT NBR 8800", "Estruturas, bases e suportes"), ("ABNT NBR 8400", "Equipamentos de elevação"), ("ABNT NBR ISO 12100", "Segurança desde o projeto"), ("NR-12", "Requisitos para máquinas novas"), ("ISO 2768", "Desenhos de fabricação")],
        "figura": ("flange", "Desenho de fabricação", "Detalhamento em CAD", "Vistas, cortes, tolerâncias e notas para a peça sair certa da usinagem.", False),
        "artigo": ("do-croqui-ao-desenho-de-fabricacao", "Projeto de máquinas", "Do croqui ao desenho que a oficina consegue fabricar"),
        "envie": ["O que a máquina ou a peça precisa fazer", "Carga, dimensões e espaço disponível", "Fotos, croqui ou a peça atual", "Quantidade a fabricar"],
        "duvidas": [
            ("Tenho só uma ideia ou um croqui. Serve?", "Serve. O projeto começa pela definição do que o equipamento precisa fazer, e o croqui já mostra espaço, carga e movimento."),
            ("Posso fabricar em qualquer oficina?", "Sim. Os desenhos saem com cotas, materiais, tolerâncias e lista de peças, para você orçar com quem preferir."),
            ("Dá para copiar uma peça que quebrou?", "Dá, por engenharia reversa. Antes de repetir a peça, vale entender por que ela quebrou, para não fabricar o mesmo problema."),
        ],
    },
    {
        "arquivo": "laudos-de-maquinas.html", "aba": "Laudos de máquinas", "nome": "Laudos de máquinas", "opcao": "Laudo de máquina",
        "desenho": "torno", "escuro": False,
        "titulo": "O estado da máquina, por escrito e assinado.",
        "texto": "Inspeção de tornos, prensas, serras, injetoras e outras máquinas, com registro fotográfico, desvios apontados e conclusão técnica.",
        "resumo": "Inspeção de tornos, prensas, serras e linhas de produção, com fotos, desvios por item de norma e conclusão técnica.",
        "tags": ["NR-12", "NBR ISO 12100"],
        "seo_titulo": "Laudo de Máquinas NR-12 em Juiz de Fora",
        "seo_desc": "Laudo técnico de máquinas conforme a NR-12: inspeção, registro fotográfico, não conformidades e ART. Juiz de Fora e Minas Gerais.",
        "itens": [
            ("Laudo de conformidade NR-12", "Verificação das proteções, comandos, sinalização e documentação da máquina."),
            ("Laudo de estado e funcionamento", "Condição mecânica, desgaste, folgas e testes em operação."),
            ("Avaliação para compra ou venda", "Vistoria de máquina usada antes de fechar negócio, com os custos de correção à vista."),
            ("Análise de falha", "Investigação de quebra ou desgaste anormal, com causa provável e recomendação."),
        ],
        "quando": ["A fiscalização, o cliente ou a seguradora pediu o laudo", "A máquina vai mudar de dono ou de planta", "O equipamento voltou de reforma", "É preciso provar que a adequação foi concluída"],
        "entrega": ["Laudo com fotos", "Desvios por item da norma", "Recomendações priorizadas", "ART registrada"],
        "normas": [("NR-12", "Base do laudo de conformidade"), ("ABNT NBR ISO 12100", "Riscos identificados na inspeção"), ("ABNT NBR ISO 13849-1", "Circuitos de segurança"), ("ABNT NBR ISO 13850", "Teste das paradas de emergência")],
        "artigo": ("inspecao-tecnica", "Laudos", "O que organiza uma inspeção técnica?"),
        "envie": ["Quantidade e tipo de máquinas", "Fotos e dados da placa", "Para quem é o laudo", "Endereço e horário para a visita"],
        "duvidas": [
            ("O laudo pode sair com não conformidades?", "Pode. O laudo descreve o que foi encontrado. Se houver desvio, ele vem com a correção recomendada, e a conformidade só é atestada quando os requisitos estiverem atendidos."),
            ("O laudo vem com ART?", "Sim. A ART registra no CREA quem é o responsável pelo serviço."),
            ("Dá para fazer só por fotos?", "As fotos servem para o orçamento. Para concluir o laudo é preciso inspecionar a máquina."),
        ],
    },
    {
        "arquivo": "laudos-de-equipamentos.html", "aba": "Laudos de equipamentos", "nome": "Laudos de equipamentos", "opcao": "Laudo de equipamento (içamento, vaso de pressão)",
        "desenho": "ponte", "escuro": True,
        "titulo": "Equipamento inspecionado antes de receber carga.",
        "texto": "Laudos de pontes rolantes, talhas, guindastes, caminhões munck, plataformas, elevadores de obra e vasos de pressão.",
        "resumo": "Pontes rolantes, talhas, guindastes, munck, elevadores de obra e vasos de pressão inspecionados, ensaiados e documentados.",
        "tags": ["NR-11", "NR-13", "NR-18", "NBR 8400"],
        "seo_titulo": "Laudo de Ponte Rolante, Munck e Vaso de Pressão em Juiz de Fora",
        "seo_desc": "Laudos de ponte rolante, talha, guindaste, caminhão munck, elevador de obra e vaso de pressão, com ensaio e ART. Juiz de Fora e MG.",
        "itens": [
            ("Pontes rolantes, pórticos e talhas", "Estrutura, cabos, ganchos, freios e limitadores, com ensaio de carga quando aplicável."),
            ("Guindastes e caminhões munck", "Lança, cilindros, estabilizadores, fixação ao chassi e dispositivos de segurança."),
            ("Elevadores de cremalheira e balancins", "Montagem, ancoragens, freio de segurança e fins de curso, por obra e por etapa."),
            ("Vasos de pressão e compressores", "Inspeção de segurança, dispositivos de alívio e prontuário."),
            ("Equipamentos sem documentação", "Levantamento as built e verificação estrutural de equipamentos artesanais ou sem placa."),
        ],
        "quando": ["O equipamento vai entrar em uma obra ou indústria", "Venceu o prazo da inspeção", "Houve sobrecarga, batida ou reparo estrutural", "Não há manual, placa ou projeto"],
        "entrega": ["Laudo com fotos", "Relatório de ensaio", "Plano de correções", "ART registrada"],
        "normas": [("NR-11", "Equipamentos de içamento e movimentação"), ("NR-13", "Vasos de pressão"), ("NR-18", "Equipamentos em canteiro de obras"), ("ABNT NBR 8400", "Estrutura e mecanismos"), ("ABNT NBR ISO 4309", "Descarte de cabos de aço"), ("ABNT NBR 16200", "Elevadores de cremalheira")],
        "artigo": ("inspecao-tecnica", "Laudos", "O que organiza uma inspeção técnica?"),
        "envie": ["Tipo, marca e capacidade", "Fotos do equipamento e da placa", "Laudo ou prontuário anterior", "Local e data em que ele precisa estar liberado"],
        "duvidas": [
            ("De quanto em quanto tempo preciso inspecionar?", "Depende do tipo de equipamento, do uso e da norma aplicável. O laudo indica a data recomendada para a próxima inspeção."),
            ("Meu equipamento não tem placa nem manual. Tem como regularizar?", "Em geral, sim: com levantamento de medidas, verificação por cálculo e ensaio. Se a estrutura não passar, o laudo aponta o reforço ou a nova capacidade."),
            ("Precisa de carga de teste?", "Quando o ensaio de carga se aplica, sim. O peso e quem fornece a carga são combinados na proposta."),
        ],
    },
    {
        "arquivo": "seguranca-do-trabalho.html", "aba": "Segurança do trabalho", "nome": "Engenharia para segurança do trabalho", "opcao": "Segurança do trabalho / linha de vida",
        "desenho": "linha_de_vida", "escuro": False,
        "titulo": "Segurança que se calcula antes de alguém subir.",
        "texto": "Linhas de vida, pontos de ancoragem e documentação técnica de máquinas e equipamentos para a equipe de segurança da sua empresa.",
        "resumo": "Linhas de vida e pontos de ancoragem, além da documentação técnica de máquinas e equipamentos para obra, indústria e licitação.",
        "tags": ["NR-35", "NR-18", "NBR 16325"],
        "seo_titulo": "Projeto de Linha de Vida NR-35 em Juiz de Fora",
        "seo_desc": "Projeto de linha de vida e pontos de ancoragem conforme a NR-35, e documentação técnica de máquinas e equipamentos, com ART. Juiz de Fora e MG.",
        "itens": [
            ("Linhas de vida", "Horizontais e verticais, provisórias ou permanentes, com força no cabo e zona livre de queda calculadas."),
            ("Pontos de ancoragem", "Dimensionamento da fixação em concreto ou aço e verificação da estrutura que recebe a carga."),
            ("Andaimes suspensos", "Projeto de instalação de balancins, com ancoragem, contrapeso e distribuição na fachada."),
            ("Documentação técnica de equipamentos", "Laudos, checklists e planos de movimentação organizados para entrada em obra ou licitação."),
            ("Apoio ao SESMT e ao técnico de segurança", "Cálculo e ART da parte mecânica, para completar a documentação de segurança da empresa."),
        ],
        "quando": ["Há trabalho em telhado, fachada ou cobertura sem ponto de ancoragem", "A obra exige projeto e ART da linha de vida", "A licitação pede a documentação de máquinas e veículos", "O ponto existente não tem projeto nem identificação"],
        "entrega": ["Projeto cotado", "Memorial de cálculo", "Orientação de montagem e uso", "ART registrada"],
        "normas": [("NR-35", "Sistemas de ancoragem e trabalho em altura"), ("NR-18", "Canteiro de obras e andaimes suspensos"), ("ABNT NBR 16325", "Dispositivos de ancoragem"), ("ABNT NBR 16489", "Escolha do sistema e zona livre de queda"), ("ABNT NBR 8800", "Postes e suportes metálicos")],
        "artigo": ("linha-de-vida-o-que-o-projeto-define", "Linha de vida", "Linha de vida: o que o projeto define antes da instalação"),
        "envie": ["Tipo de serviço em altura e quantas pessoas", "Altura e dimensões da área", "Fotos da cobertura, fachada ou estrutura", "Projeto estrutural, se houver"],
        "duvidas": [
            ("Posso prender o cinto em qualquer viga ou cano?", "Não. O ponto precisa suportar a força de uma queda, e isso só se sabe verificando a estrutura e a fixação."),
            ("A linha de vida provisória também precisa de projeto?", "Ela recebe as mesmas forças de uma permanente. O projeto define vãos, cabo, fixação, número de pessoas e altura livre necessária."),
            ("Vocês fazem a instalação?", "O escopo é definido em proposta. O projeto já sai com a orientação de montagem e uso para a equipe instaladora."),
        ],
    },
    {
        "arquivo": "responsabilidade-tecnica.html", "aba": "RT", "nome": "Responsabilidade técnica (RT)", "opcao": "Responsabilidade técnica (RT)",
        "desenho": "cremalheira", "escuro": False,
        "titulo": "Um engenheiro que responde, e aparece na obra.",
        "texto": "RT em engenharia mecânica para locadoras, fabricantes, transportadoras e empresas de manutenção, com acompanhamento e ART.",
        "resumo": "RT para empresas de locação de equipamentos, movimentação de cargas, fabricação e manutenção, com emissão das ARTs correspondentes.",
        "tags": ["Lei 6.496/1977", "Res. Confea 1.137"],
        "seo_titulo": "Responsável Técnico (RT) Engenheiro Mecânico em Juiz de Fora",
        "seo_desc": "Engenheiro mecânico como responsável técnico (RT) para locadoras, fabricantes e empresas de manutenção, com ART. Juiz de Fora e Minas Gerais.",
        "itens": [
            ("Locadoras de equipamentos", "Elevadores de cremalheira, balancins, guinchos e máquinas de obra, com inspeção periódica."),
            ("Movimentação de cargas", "Empresas de munck, guindaste e transporte que precisam de engenheiro no quadro técnico."),
            ("Fabricação e manutenção", "Responsabilidade por projeto, execução e reforma de máquinas e estruturas metálicas."),
            ("Rotina de inspeção", "Visitas programadas, checklist, apontamento de manutenção e livro do equipamento em dia."),
            ("Registro no CREA", "Indicação como responsável técnico e ART de cargo ou função."),
        ],
        "quando": ["O CREA exige responsável técnico para a empresa", "O cliente só contrata com ART", "A frota cresceu e falta controle de inspeção", "A empresa quer entrar em licitações"],
        "entrega": ["ART de cargo ou função", "Plano de inspeções", "Relatório de cada visita", "ART por serviço, quando aplicável"],
        "normas": [("Lei 6.496/1977", "Base legal da ART"), ("Res. Confea 1.137", "Registro da responsabilidade"), ("NR-11", "Equipamentos de movimentação"), ("NR-18", "Equipamentos em obra"), ("ABNT NBR 16200", "Elevadores de cremalheira")],
        "artigo": ("empresa-precisa-de-responsavel-tecnico", "RT", "Sua empresa precisa de responsável técnico no CREA?"),
        "envie": ["Atividade da empresa (CNAE)", "Equipamentos ou serviços que oferece", "Cidade de atuação", "Exigência recebida do CREA ou do cliente"],
        "duvidas": [
            ("O que o RT faz no dia a dia?", "Acompanha a parte técnica da empresa: inspeções programadas, procedimentos, apontamento de manutenção e emissão das ARTs dos serviços."),
            ("É só para assinar?", "Não. A responsabilidade é real, por isso a RT inclui visitas e acompanhamento. Assinatura sem acompanhamento expõe a empresa e o engenheiro."),
            ("Ainda não tenho registro no CREA. Dá para começar?", "Dá. A indicação do responsável técnico faz parte do registro da empresa, e os documentos necessários são levantados no início."),
        ],
    },
    {
        "arquivo": "ppci.html", "aba": "PPCI", "nome": "PPCI: projeto contra incêndio", "opcao": "PPCI / PSCIP (projeto contra incêndio)",
        "desenho": "incendio", "escuro": False,
        "titulo": "PPCI: o projeto que leva o prédio ao AVCB.",
        "texto": "Projeto de prevenção e proteção contra incêndio, chamado PSCIP em Minas Gerais, com plantas, memoriais e acompanhamento no Corpo de Bombeiros.",
        "resumo": "Projeto de prevenção contra incêndio (PSCIP em Minas Gerais), do levantamento ao acompanhamento da análise e da vistoria para o AVCB.",
        "tags": ["Decreto MG 47.998", "IT CBMMG", "NBR 13714"],
        "seo_titulo": "PPCI, PSCIP e AVCB em Juiz de Fora",
        "seo_desc": "Projeto contra incêndio (PPCI / PSCIP) para comércio, indústria e condomínio, com ART e acompanhamento no CBMMG até o AVCB. Juiz de Fora e MG.",
        "itens": [
            ("Enquadramento da edificação", "Uso, área, altura e carga de incêndio, para saber quais medidas o Corpo de Bombeiros exige."),
            ("Saídas, sinalização e iluminação", "Rotas de fuga, larguras, distâncias até a saída, placas e luminárias de emergência em planta."),
            ("Extintores, hidrantes e alarme", "Distribuição dos equipamentos e cálculo da rede, da bomba e da reserva técnica de incêndio."),
            ("Pressurização e controle de fumaça", "Escadas pressurizadas e extração de fumaça, quando a edificação exigir."),
            ("Regularização de prédio existente", "Levantamento do que está instalado, atualização do projeto e lista do que falta adequar."),
            ("Acompanhamento no CBMMG", "Protocolo do processo, resposta às notificações da análise e apoio na vistoria."),
        ],
        "quando": ["O alvará, o banco, a seguradora ou o locador pediu o AVCB", "O prédio foi ampliado ou mudou de uso", "O AVCB venceu ou o projeto aprovado está desatualizado", "O Corpo de Bombeiros notificou a edificação"],
        "entrega": ["Plantas do PSCIP", "Memoriais e cálculos", "Lista de adequações", "ART registrada"],
        "normas": [("Decreto MG 47.998/2020", "Base do processo no Estado"), ("IT 01 CBMMG", "Enquadramento e tramitação"), ("IT 08 CBMMG", "Rotas de fuga e saídas"), ("IT 16 CBMMG", "Extintores"), ("IT 17 CBMMG", "Rede de hidrantes"), ("ABNT NBR 10898", "Iluminação de emergência"), ("ABNT NBR 17240", "Detecção e alarme")],
        "figura": ("escada", "Pressurização de escada", "Proteção contra incêndio", "A escada fica livre de fumaça enquanto o prédio é evacuado.", True),
        "artigo": ("quando-o-predio-precisa-de-avcb", "PPCI", "Quando o prédio precisa de AVCB em Minas Gerais"),
        "envie": ["Uso e área do imóvel", "Planta de arquitetura, se houver", "AVCB ou projeto anterior", "Notificação do Corpo de Bombeiros, se houver"],
        "duvidas": [
            ("PPCI, PSCIP e AVCB são a mesma coisa?", "Não. PPCI é o nome mais comum do projeto contra incêndio, que em Minas Gerais se chama PSCIP. O AVCB é o documento que o Corpo de Bombeiros emite depois da vistoria."),
            ("Todo imóvel precisa de projeto completo?", "Não. O tipo de processo depende do uso, da área, da altura e do risco da edificação. O enquadramento é a primeira coisa que se define."),
            ("Em quanto tempo sai o AVCB?", "Depende do porte, das adequações no prédio e da análise do Corpo de Bombeiros. A proposta informa o prazo da parte que cabe à DPG."),
        ],
    },
    # Climatização tem página própria, escrita à mão (climatizacao.html): aqui só entram abas, carrossel e lista.
    {
        "arquivo": "climatizacao.html", "aba": "Climatização", "nome": "Climatização e exaustão", "desenho": "planta", "escuro": True, "manual": True,
        "titulo": "O ar do prédio, resolvido antes da obra.",
        "texto": "Projetos de climatização, exaustão, água gelada, câmaras frias, redes de gases e PMOC, compatibilizados e com ART.",
        "envie": ["Planta de arquitetura", "Uso dos ambientes e número de pessoas", "Fase da obra", "Sistema desejado, se já houver preferência"],
        "duvidas": [
            ("Em que fase devo contratar o projeto de climatização?", "Quanto antes, melhor: ainda na arquitetura, para reservar espaço para dutos, casa de máquinas e condensadoras sem quebrar nada depois."),
            ("A DPG também instala?", "Não. A DPG projeta e documenta. Você recebe o projeto pronto para orçar com as instaladoras que preferir."),
            ("Quem precisa de PMOC?", "Edifícios de uso público e coletivo com sistemas de climatização, conforme a Lei 13.589/2018."),
        ],
    },
]

# ---------------------------------------------------------------------------------------------------------------
# SERVIÇOS REALIZADOS
#   titulo, tipo (precisa ser igual ao campo "aba" de um serviço), local, texto
#   fotos: lista de (arquivo em assets/realizados/, descrição da foto). Use fotos com no máximo 1600 px de largura.
#   rascunho: True -> NÃO vai para o site; só aparece com  gerar_paginas.py --previa
# Só publique obra, cliente e foto com autorização.
REALIZADOS = [
    # {"titulo": "Nome da obra", "tipo": "Rigging", "local": "Cidade, UF", "texto": "O que foi feito.", "fotos": [("arquivo.jpg", "descrição")]},
]

# ---------------------------------------------------------------------------------------------------------------
# EMPRESAS (faixa na seção "Responsável técnico" da home)
#   (nome, ramo, logo)   logo = arquivo em assets/empresas/ (SVG, ou PNG com fundo transparente); "" mostra o nome escrito.
# Use somente o arquivo oficial enviado pela empresa e com autorização dela.
TITULO_EMPRESAS = "Empresas atendidas"
EMPRESAS = [
    ("Empilhatech", "Movimentação de cargas", ""),
    ("JF Locação", "Locação de equipamentos", ""),
    ("Transmovimento", "Transporte e movimentação", ""),
    ("Rocha Equipamentos", "Movimentação e içamento", ""),
]

# ---------------------------------------------------------------------------------------------------------------
# "QUAL É A SUA SITUAÇÃO?" (home): o visitante escolhe pelo problema, não pelo nome do serviço.
SITUACOES = [
    ("Vou içar uma carga ou um equipamento", "plano-de-rigging.html"),
    ("Fui notificado por causa de uma máquina", "adequacao-de-maquinas.html"),
    ("Pediram o laudo de uma máquina", "laudos-de-maquinas.html"),
    ("Meu munck, ponte rolante ou vaso precisa de laudo", "laudos-de-equipamentos.html"),
    ("Minha equipe vai trabalhar em altura", "seguranca-do-trabalho.html"),
    ("O CREA ou o cliente exige um responsável técnico", "responsabilidade-tecnica.html"),
    ("O prédio precisa do AVCB", "ppci.html"),
    ("Preciso projetar ou corrigir uma máquina ou peça", "projetos-de-maquinas.html"),
    ("Preciso de projeto de ar-condicionado ou exaustão", "climatizacao.html"),
]

# Dúvidas gerais da home
DUVIDAS_GERAIS = [
    ("Quanto custa?", "Depende do equipamento, do local e do que precisa ser entregue. Com fotos e uma descrição curta pelo WhatsApp já dá para definir o escopo e enviar a proposta por escrito."),
    ("Atende fora de Juiz de Fora?", "Sim, na região e em outras localidades sob consulta. Parte do trabalho, como cálculo e projeto, é feita a distância."),
    ("Todo serviço tem ART?", "Laudos, projetos e responsabilidade técnica saem com ART registrada no CREA. Ela identifica quem responde pelo serviço."),
    ("Não sei qual serviço eu preciso. Como faço?", "Descreva o problema ou mande a exigência que você recebeu. O engenheiro responde qual documento ou projeto resolve."),
]
