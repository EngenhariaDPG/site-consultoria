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
    ("projeto-hvac", "Projeto HVAC", "O que entra em um projeto HVAC — e o que fica fora dele"),
    ("ventilacao-renovacao-ar", "Ventilação", "Renovação do ar começa pela compreensão do espaço"),
    ("coordenacao-interdisciplinar", "Coordenação", "Por que as interfaces entre projetos importam"),
]

TEXTOS = {}
