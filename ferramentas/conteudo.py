"""
CONTEÚDO DAS PÁGINAS DE SERVIÇO — é aqui que se mexe nos textos.

Depois de alterar, rode na raiz do repositório:   python3 ferramentas/gerar_paginas.py

SERVICOS    uma entrada por serviço, na ordem em que aparecem nas abas, no carrossel e na lista da home.
REALIZADOS  serviços já executados (página servicos-realizados.html).
EMPRESAS    empresas atendidas, com ou sem logo (faixa na home).
"""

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
    },
    # Climatização tem página própria, escrita à mão (climatizacao.html): aqui só entram abas, carrossel e lista.
    {
        "arquivo": "climatizacao.html", "aba": "Climatização", "nome": "Climatização e exaustão", "desenho": "planta", "escuro": True, "manual": True,
        "titulo": "O ar do prédio, resolvido antes da obra.",
        "texto": "Projetos de climatização, exaustão, água gelada, câmaras frias, redes de gases e PMOC, compatibilizados e com ART.",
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
