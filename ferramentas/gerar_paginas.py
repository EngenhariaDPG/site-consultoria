"""
Monta as páginas de serviço e atualiza as partes comuns do site.

    python3 ferramentas/gerar_paginas.py            gera tudo, pronto para publicar
    python3 ferramentas/gerar_paginas.py --previa   inclui também os serviços realizados marcados como rascunho

O que faz:
  1. cria/reescreve uma página por serviço de conteudo.py (não edite esses .html à mão)
  2. cria/reescreve servicos-realizados.html
  3. nas páginas escritas à mão (index, climatizacao, blog), troca só o que está entre
     <!-- AUTO:nome --> e <!-- /AUTO:nome --> : menu, abas, rodapé, carrossel, lista de serviços e formulário
  4. reescreve o sitemap.xml
"""
import json
import sys
from pathlib import Path

import gerar_hvac
import gerar_pranchas
import gerar_rigging
import gerar_servicos
import conteudo as site
from artigos import LISTA, TEXTOS
from conteudo import DUVIDAS_GERAIS, EMPRESAS, NORMAS, REALIZADOS, SERVICOS, SITUACOES, TITULO_EMPRESAS

RAIZ = Path(__file__).resolve().parent.parent
URL = site.URL
PREVIA = "--previa" in sys.argv
URLS_ANTIGAS = ("https://engenhariadpg.github.io/site-consultoria/",)   # ao trocar de domínio, o antigo entra aqui
ZAP = "https://wa.me/5532999042269"

DESENHOS = dict(gerar_servicos.DESENHOS)
DESENHOS["guindaste"] = lambda: gerar_rigging.d.svg("", oculto=True)
DESENHOS["planta"] = lambda: gerar_hvac.d.svg("", oculto=True)

ETAPAS = (("Levantamento", "Visita ou envio de fotos, desenhos e dados do equipamento ou da obra."),
          ("Proposta", "Escopo, entregas, normas de referência, prazo e valor descritos por escrito."),
          ("Execução", "Inspeção, cálculo e desenho, conforme o serviço contratado."),
          ("Entrega", "Documentos revisados e ART registrada. Acompanhamento em campo sob consulta."))


# ============================================================================= partes comuns (r = caminho até a raiz)
def menu(r, atual):
    """Menu principal. 'atual' é o nome do arquivo da página."""
    ini = "" if atual == "index.html" else r + "index.html"
    itens = ((ini + "#servicos", "Serviços"), (r + "servicos-realizados.html", "Serviços realizados"), (ini + "#normas", "Normas"),
             (ini + "#sobre", "Responsável técnico"), (r + "blog/index.html", "Caderno técnico"))
    s = "".join('        <a href="%s"%s>%s</a>\n' % (h, ' aria-current="page"' if h.endswith(atual) and atual != "index.html" else "", t) for h, t in itens)
    contato = "#contato" if atual not in ("servicos-realizados.html", "404.html") and r == "" else r + "index.html#contato"
    return '\n%s        <a class="botao" href="%s">Pedir proposta</a>\n      ' % (s, contato)


def abas(r, atual):
    """Faixa de abas, uma por serviço, logo abaixo do cabeçalho."""
    s = "".join('      <a href="%s%s"%s>%s</a>\n' % (r, v["arquivo"], ' aria-current="page"' if v["arquivo"] == atual else "", v["aba"]) for v in SERVICOS)
    return '\n  <nav class="abas" aria-label="Serviços">\n    <div class="caixa">\n%s    </div>\n  </nav>\n  ' % s


def carimbo_rodape(r):
    lista = "".join('<li><a href="%s%s">%s</a></li>' % (r, v["arquivo"], v["nome"]) for v in SERVICOS)
    return '''
      <ul class="mapa" aria-label="Todos os serviços">%s</ul>
      <div class="carimbo">
        <div><img src="%sassets/dpg-assinatura.svg" alt="DPG Engenharia Mecânica" width="240" height="120"></div>
        <div><dl><dt>Responsável técnico</dt><dd>Denys Pinto Gonçalves</dd><dt>Registro</dt><dd>CREA-MG 142398574-5</dd></dl></div>
        <div><dl><dt>Contato</dt><dd><a href="%s" target="_blank" rel="noopener">(32) 99904-2269</a></dd><dt>Base</dt><dd>Juiz de Fora, MG</dd>%s</dl></div>
        <div><dl><dt>Páginas</dt><dd><a href="%sservicos-realizados.html">Serviços realizados</a></dd><dd><a href="%sblog/index.html">Caderno técnico</a></dd></dl></div>
      </div>
      ''' % (lista, r, ZAP, '<dt>E-mail</dt><dd><a href="mailto:%s">%s</a></dd>' % (site.EMAIL, site.EMAIL) if site.EMAIL else "", r, r)


def opcoes(escolhida=""):
    """Itens do campo 'Serviço' do formulário."""
    def op(t): return "                  <option%s>%s</option>\n" % (" selected" if t == escolhida else "", t)
    mec = [v["opcao"] for v in SERVICOS if "opcao" in v]
    hvac = ["Climatização / ar-condicionado", "Ventilação / exaustão", "Água gelada", "Câmara fria / refrigeração", "Rede de gases", "PMOC / laudo de climatização"]
    return ('\n                <option value="">Selecione</option>\n                <optgroup label="Mecânica e segurança">\n' + "".join(map(op, mec))
            + '                </optgroup>\n                <optgroup label="Climatização e HVAC">\n' + "".join(map(op, hvac))
            + '                </optgroup>\n                <option>Outra demanda</option>\n              ')


def contato_rapido(atual):
    """Barra fixa (celular) ou botão flutuante (computador). O script.js decide quando aparece e
    completa a mensagem do WhatsApp com o serviço da página (data-assunto)."""
    v = next((v for v in SERVICOS if v["arquivo"] == atual), None)
    alvo = "#contato" if v or atual == "index.html" else None
    return '''
  <div class="contato-rapido" data-assunto="%s"%s>
    <a class="cr-zap" href="%s" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16v12H10l-5 4v-4H4z"/></svg><span class="so-largo">Falar no&nbsp;</span>WhatsApp</a>%s
  </div>
  ''' % (v["nome"] if v else "", ' data-medicao="%s"' % site.ANALYTICS if site.ANALYTICS else "", ZAP, '\n    <a class="cr-form" href="%s">Pedir proposta</a>' % alvo if alvo else "")


def contato_extra():
    """E-mail e avaliações, abaixo do telefone (só o que estiver preenchido em conteudo.py)."""
    s = ""
    if site.EMAIL:
        s += '\n            <p class="contato-extra">Prefere e-mail? <a class="elo" href="mailto:%s">%s</a></p>' % (site.EMAIL, site.EMAIL)
    if site.AVALIACOES:
        s += '\n            <p class="contato-extra"><a class="elo" href="%s" target="_blank" rel="noopener">Ver avaliações no Google</a></p>' % site.AVALIACOES
    return s + "\n            "


def foto_rt():
    """Foto da seção "Quem assina é quem calcula"."""
    arq, alt = site.FOTO_RT or ("talha-eletrica.jpg", "Talha elétrica de ponte rolante com moitão e gancho")
    return '<img src="assets/%s" alt="%s" width="1100" height="1375" loading="lazy">' % (arq, alt)


def credito():
    return "" if site.FOTO_RT else ' Foto: <a href="https://unsplash.com/photos/yellow-industrial-overhead-crane-with-hoist-and-cables-egFfN1PX_zM">Eric Stoynov / Unsplash</a>, não representa trabalho realizado pela DPG.'


def depoimentos():
    if not site.DEPOIMENTOS:
        return ""
    mais = '<p><a class="elo" href="%s" target="_blank" rel="noopener">Ver todas no Google</a></p>' % site.AVALIACOES if site.AVALIACOES else ""
    return '''
    <section class="secao" id="depoimentos">
      <div class="caixa">
        <div class="topo-secao revela"><h2>Quem já contratou</h2>%s</div>
        <div class="depoimentos">%s
        </div>
      </div>
    </section>
    ''' % (mais, "".join("\n          <figure><blockquote>%s</blockquote><figcaption><strong>%s</strong>%s</figcaption></figure>" % d for d in site.DEPOIMENTOS))


def confianca():
    """Quatro fatos que respondem "posso confiar?" logo abaixo da capa."""
    return '''
    <div class="confianca"><div class="caixa"><ul>
      <li><strong>Direto com o engenheiro</strong>Sem intermediário</li>
      <li><strong>CREA-MG 142398574-5</strong>Registro que você pode consultar</li>
      <li><strong>ART registrada</strong>Responsável identificado</li>
      <li><strong>Proposta por escrito</strong>Escopo, prazo e valor definidos</li>
    </ul></div></div>'''


def duvidas(lista, titulo="Dúvidas frequentes"):
    """Perguntas em <details> + dados estruturados (FAQPage) para os buscadores."""
    dados = {"@context": "https://schema.org", "@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in lista]}
    return '''
    <section class="secao" id="duvidas">
      <div class="caixa duvidas">
        <h2 class="revela">%s</h2>
        <div>%s
          <p class="duvidas-fim">Ficou outra dúvida? <a class="elo" href="%s" target="_blank" rel="noopener">Pergunte ao engenheiro</a></p>
        </div>
      </div>
      <script type="application/ld+json">%s</script>
    </section>
    ''' % (titulo, "".join("\n          <details><summary>%s</summary><p>%s</p></details>" % q for q in lista), ZAP, json.dumps(dados, ensure_ascii=False))


def faixa_envio(v):
    """Chamada no meio da página: diz o que mandar, para a pessoa não travar no "não sei o que falar"."""
    return '''
    <section class="faixa-envio">
      <div class="caixa">
        <div><h2>Para receber a proposta, mande</h2><p>Não tem tudo? Mande o que tiver.</p></div>
        <ul>%s</ul>
        <a class="botao" href="%s" target="_blank" rel="noopener">Enviar pelo WhatsApp</a>
      </div>
    </section>
    ''' % ("".join("<li>%s</li>" % e for e in v["envie"]), ZAP)


def situacoes():
    """Atalhos da home pelo problema do visitante."""
    s = "".join('\n          <li><a href="%s">%s</a></li>' % (a, t) for t, a in SITUACOES)
    return '''
    <section class="secao secao--apoio" id="situacao">
      <div class="caixa">
        <div class="topo-secao revela"><h2>Qual é a sua situação?</h2><p>Escolha a frase mais parecida com o seu caso e veja o que resolve.</p></div>
        <ul class="situacoes">%s
          <li class="situacao-zap"><a href="%s" target="_blank" rel="noopener">Não sei o que preciso, quero perguntar</a></li>
        </ul>
      </div>
    </section>
    ''' % (s, ZAP)


def figura_capa(v):
    return '<figure class="desenho desenho--capa%s" aria-label="Ilustração técnica: %s, com valores de exemplo.">%s</figure>' % (
        " desenho--escuro" if v["escuro"] else "", v["nome"].lower(), DESENHOS[v["desenho"]]())


# ============================================================================= home
def carrossel():
    """Um slide por serviço. O primeiro mantém o h1 da página (importante para o Google)."""
    s = ""
    for k, v in enumerate(SERVICOS):
        titulo = "<h1>Plano de Rigging e Engenharia Mecânica: cada içamento começa no papel.</h1>" if k == 0 else "<h2>%s</h2>" % v["titulo"]
        s += '''
        <article class="capa slide%s" aria-roledescription="slide" aria-label="%d de %d: %s">
          <div class="diagonal" aria-hidden="true"></div>
          <div class="caixa">
            <div class="capa-texto">
              %s
              <p>%s</p>
              <div class="capa-acoes">
                <a class="botao" href="%s">%s</a>
                <a class="botao botao--fio" href="#contato">Pedir proposta</a>
              </div>
            </div>
            %s
          </div>
        </article>''' % (" capa--escura" if v["escuro"] else "", k + 1, len(SERVICOS), v["nome"], titulo, v["texto"], v["arquivo"], "Ver " + v["nome"][0].lower() + v["nome"][1:] if len(v["nome"]) < 30 and ":" not in v["nome"] and "(" not in v["nome"] else "Ver o serviço", figura_capa(v))
    return s + "\n      "


def lista_servicos():
    """Lista em linhas da home (climatização tem seção própria logo abaixo)."""
    return "".join('''
          <article class="servico">
            <h3><a href="%s">%s</a></h3>
            <p>%s</p>
            <ul aria-label="Normas de referência">%s</ul>
          </article>''' % (v["arquivo"], v["nome"], v["resumo"], "".join("<li>%s</li>" % t for t in v["tags"])) for v in SERVICOS if "resumo" in v) + "\n        "


def cartao(o):
    if o["fotos"]:
        fotos = "".join('<img src="assets/realizados/%s" alt="%s" loading="lazy">' % f for f in o["fotos"])
    else:
        fotos = '<div class="sem-foto"><img src="assets/dpg-monograma.svg" alt="" width="120" height="46"><span>Foto a incluir</span></div>'
    return '''
          <article class="realizado" data-tipo="%s">
            <div class="realizado-fotos"%s>%s</div>
            <div class="realizado-texto"><span>%s%s</span><h3>%s</h3><p>%s</p></div>
          </article>''' % (o["tipo"], ' tabindex="0" aria-label="Fotos, role para o lado"' if len(o["fotos"]) > 1 else "", fotos, o["tipo"], " · " + o["local"] if o["local"] else "", o["titulo"], o["texto"])


OBRAS = [o for o in REALIZADOS if PREVIA or not o.get("rascunho")]


def realizados_home():
    """Três últimos serviços na home. Sem nenhum publicado, a seção não aparece."""
    if not OBRAS:
        return ""
    return '''
    <section class="secao" id="realizados">
      <div class="caixa">
        <div class="topo-secao revela">
          <h2>Serviços realizados</h2>
          <p><a class="elo" href="servicos-realizados.html">Ver todos os serviços realizados</a></p>
        </div>
        <div class="realizados">%s
        </div>
      </div>
    </section>
    ''' % "".join(map(cartao, OBRAS[:3]))


def empresas():
    """Faixa de empresas: logo quando houver arquivo, senão o nome escrito."""
    def marca(nome, logo):
        return '<img src="assets/empresas/%s" alt="%s" loading="lazy">' % (logo, nome) if logo else "<strong>%s</strong>" % nome
    return '\n        <h3 class="clientes-titulo">%s</h3>\n        <ul class="clientes">%s\n        </ul>\n        ' % (
        TITULO_EMPRESAS, "".join("\n          <li>%s<small>%s</small></li>" % (marca(n, logo), ramo) for n, ramo, logo in EMPRESAS))


# ============================================================================= páginas completas
def dados_estruturados(d):
    """Bloco JSON-LD lido pelos buscadores."""
    return '\n  <script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", **d}, ensure_ascii=False)


def trilha(*itens):
    """Trilha de navegação (BreadcrumbList). itens = (nome, caminho)."""
    return dados_estruturados({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": n, "item": URL + c} for k, (n, c) in enumerate((("Início", ""),) + itens)]})


def imagem_social(arquivo):
    """Imagem mostrada ao compartilhar o link (gerar_imagens_sociais.py cria uma por serviço)."""
    img = "assets/social/%s.jpg" % Path(arquivo).stem
    return img if (RAIZ / img).exists() else "assets/capa-social.png"


def pagina(arquivo, titulo, desc, miolo, extra="", r="", tipo="website", social=None):
    """Casca de uma página gerada (cabeçalho, miolo e rodapé). r = caminho até a raiz; extra = itens do <head>."""
    return '''<!doctype html>
<!-- PÁGINA GERADA por ferramentas/gerar_paginas.py. Para mudar o texto, edite ferramentas/conteudo.py -->
<html lang="pt-BR" class="sem-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titulo} | DPG Engenharia Mecânica</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#111820">
  <link rel="canonical" href="{URL}{arquivo}">
  <meta property="og:type" content="{tipo}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:title" content="{titulo} | DPG Engenharia Mecânica">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{URL}{arquivo}">
  <meta property="og:image" content="{URL}{social}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{r}styles.css">{extra}
  <script>document.documentElement.className = "js";</script>
</head>
<body>
  <a class="pular" href="#conteudo">Pular para o conteúdo</a>

  <header class="cabecalho">
    <div class="caixa">
      <a class="marca" href="{r}index.html" aria-label="DPG Engenharia Mecânica — início">
        <img src="{r}assets/dpg-monograma.svg" alt="DPG" width="79" height="30">
        <span><strong>Engenharia Mecânica</strong>Rigging, laudos e HVAC</span>
      </a>
      <button class="abre-menu" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
      <nav class="menu" id="menu" aria-label="Navegação principal">{menu}</nav>
    </div>
  </header>
  {abas}
  <main id="conteudo">{miolo}
  </main>

  <footer class="rodape">
    <div class="caixa">{rodape}<div class="creditos">
        <p>© <span id="ano">2026</span> DPG Engenharia Mecânica. Desenhos ilustrativos, com valores de exemplo.</p>
        <a href="#conteudo">Voltar ao topo</a>
      </div>
    </div>
  </footer>

{rapido}<script src="{r}script.js"></script>
</body>
</html>
'''.format(rapido=contato_rapido(arquivo), titulo=titulo, desc=desc, URL=URL, arquivo=arquivo, menu=menu(r, arquivo), abas=abas(r, arquivo), rodape=carimbo_rodape(r), r=r, tipo=tipo, extra=extra, social=social or imagem_social(arquivo), miolo=miolo)


def pagina_servico(v):
    itens = "".join('\n          <article class="servico"><h3>%s</h3><p>%s</p></article>' % i for i in v["itens"])
    quando = "".join("<li>%s</li>" % q for q in v["quando"])
    entrega = "".join("<li>%s</li>" % e for e in v["entrega"])
    normas = "".join('\n            <tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (n, NORMAS[n], onde) for n, onde in v["normas"])
    etapas = "".join("\n          <li><h3>%s</h3><p>%s</p></li>" % e for e in ETAPAS)
    fig = ""
    if "figura" in v:
        f, t, tipo, leg, escura = v["figura"]
        fig = '''
        <div class="pranchas pranchas--unica">
          <figure class="prancha prancha--larga%s"><div class="desenho%s">%s</div>
            <figcaption><strong>%s</strong><span>%s</span><small>%s Figura ilustrativa.</small></figcaption></figure>
        </div>''' % (" prancha--escura" if escura else "", " desenho--escuro" if escura else "", getattr(gerar_pranchas, f)(), t, tipo, leg)
    art = ""
    if "artigo" in v and v["artigo"][0] in [a[0] for a in publicados()]:
        art = '''
        <div class="artigos leitura"><a href="blog/artigos/%s.html"><span>Caderno técnico: %s</span><strong>%s</strong><em>Ler artigo</em></a></div>''' % v["artigo"]
    obras = [o for o in OBRAS if o["tipo"] == v["aba"]]
    sec_obras = '''
    <section class="secao"><div class="caixa">
      <div class="topo-secao revela"><h2>Já realizados</h2><p><a class="elo" href="servicos-realizados.html">Ver todos</a></p></div>
      <div class="realizados">%s</div>
    </div></section>''' % "".join(map(cartao, obras[:3])) if obras else ""
    return pagina(v["arquivo"], v["seo_titulo"], v["seo_desc"], '''
    <!-- ===================== CAPA ===================== -->
    <section class="capa%s" id="inicio">
      <div class="diagonal" aria-hidden="true"></div>
      <div class="caixa">
        <p class="trilha trilha--capa"><a href="index.html">Início</a> / %s</p>
        <div class="capa-texto">
          <h1>%s</h1>
          <p>%s</p>
          <div class="capa-acoes">
            <a class="botao" href="#contato">Pedir proposta</a>
            <a class="botao botao--fio" href="#escopo">Ver o que inclui</a>
          </div>
        </div>
        %s
        <p class="capa-rt">Eng. Mecânico Denys Pinto Gonçalves, CREA-MG 142398574-5. Juiz de Fora, MG. Desenho ilustrativo, com valores de exemplo.</p>
      </div>
    </section>

%s
    <!-- ===================== ESCOPO ===================== -->
    <section class="secao" id="escopo">
      <div class="caixa">
        <div class="topo-secao revela"><h2>O que a DPG faz</h2><p>O escopo é fechado em proposta, conforme o equipamento, o local e as atribuições profissionais aplicáveis.</p></div>
        <div class="servicos servicos--escopo">%s
        </div>
      </div>
    </section>

    <!-- ===================== QUANDO CONTRATAR E ENTREGA ===================== -->
    <section class="secao secao--apoio">
      <div class="caixa">
        <div class="duas-listas">
          <div><h2 class="revela">Quando contratar</h2><ul>%s</ul></div>
          <div><h2 class="revela">O que você recebe</h2><ul>%s</ul></div>
        </div>%s
      </div>
    </section>

%s
    <!-- ===================== NORMAS ===================== -->
    <section class="secao secao--escura" id="normas">
      <div class="caixa">
        <div class="topo-secao revela"><h2>Normas de referência</h2><p>Citadas no documento na edição vigente, junto do item verificado.</p></div>
        <table class="normas">
          <caption>Normas de referência</caption>
          <thead><tr><th scope="col">Norma</th><th scope="col">Assunto</th><th scope="col">Onde aparece</th></tr></thead>
          <tbody>%s
          </tbody>
        </table>
      </div>
    </section>

    <!-- ===================== PROCESSO ===================== -->
    <section class="secao" id="processo">
      <div class="caixa">
        <div class="topo-secao revela"><h2>Do levantamento à ART</h2><p>Quatro etapas, com escopo e prazo combinados antes de começar.</p></div>
        <ol class="etapas">%s
        </ol>%s
      </div>
    </section>
%s%s
    <!-- ===================== CONTATO ===================== -->
    <section class="secao secao--escura" id="contato">
      <div class="caixa">
        <div class="contato">
          <div class="contato-texto">
            <h2 class="revela">Conte o que você precisa</h2>
            <p>Diga qual é o equipamento ou a obra, onde fica e o prazo. Com isso já dá para definir o escopo e devolver uma proposta.</p>
            <a class="zap" href="%s" target="_blank" rel="noopener">(32) 99904-2269</a>
            <small>WhatsApp direto com o engenheiro.</small>%s
          </div>
          <!-- Monta a mensagem e abre o WhatsApp; nada é enviado a servidor (ver script.js) -->
          <form class="formulario" id="formulario-contato" data-saudacao="Olá! Vim pelo site da DPG e gostaria de uma proposta.">
            <label>Seu nome<input name="nome" autocomplete="name" required></label>
            <label>Empresa (opcional)<input name="empresa" autocomplete="organization"></label>
            <label>Cidade / UF<input name="cidade" autocomplete="address-level2" required></label>
            <label>Serviço
              <select name="servico" required>%s</select>
            </label>
            <label class="inteiro">O que precisa ser feito<textarea name="mensagem" required placeholder="Equipamento, local, prazo..."></textarea></label>
            <button class="botao" type="submit">Enviar pelo WhatsApp</button>
            <p class="aviso">Nenhum dado fica armazenado neste site.</p>
            <p id="retorno" role="status"></p>
          </form>
        </div>
      </div>
    </section>''' % (" capa--escura" if v["escuro"] else "", v["nome"], v["titulo"], v["texto"], figura_capa(v), confianca(), itens, quando, entrega, fig, faixa_envio(v), normas, etapas, art, sec_obras, duvidas(v["duvidas"]), ZAP, contato_extra(), opcoes(v["opcao"])),
        extra=trilha((v["nome"], v["arquivo"])) + dados_estruturados({
            "@type": "Service", "name": v["nome"], "description": v["seo_desc"], "url": URL + v["arquivo"], "serviceType": v["nome"],
            "areaServed": [{"@type": "City", "name": "Juiz de Fora"}, {"@type": "State", "name": "Minas Gerais"}],
            "provider": {"@type": "ProfessionalService", "name": "DPG Engenharia Mecânica", "url": URL, "telephone": "+55 32 99904-2269",
                         "address": {"@type": "PostalAddress", "addressLocality": "Juiz de Fora", "addressRegion": "MG", "addressCountry": "BR"}}}))


def publicados():
    """Artigos que podem aparecer nesta geração."""
    return [a for a in LISTA if PREVIA or not TEXTOS.get(a[0], {}).get("rascunho")]


def lista_artigos(pre, limite=None):
    s = "".join('\n          <a href="%sartigos/%s.html"><span>%s</span><strong>%s</strong><em>Ler artigo</em></a>' % ((pre,) + a) for a in publicados()[:limite])
    if limite and len(publicados()) > limite:
        s += '\n          <a href="%sindex.html"><span>Caderno técnico</span><strong>Ver todos os artigos</strong><em>Abrir</em></a>' % pre
    return s + "\n        "


def pagina_artigo(slug, assunto, titulo):
    """Artigo do caderno técnico, com chamada para o serviço relacionado."""
    a = TEXTOS[slug]; v = next(v for v in SERVICOS if v["arquivo"] == a["servico"]); arquivo = "blog/artigos/%s.html" % slug
    return pagina(arquivo, titulo, a["desc"], '''
    <section class="capa-interna">
      <div class="diagonal" aria-hidden="true"></div>
      <div class="caixa">
        <p class="trilha"><a href="../../index.html">Início</a> / <a href="../index.html">Caderno técnico</a> / %s</p>
        <h1>%s</h1>
        <p>%s</p>
      </div>
    </section>
    <section class="secao">
      <div class="caixa">
        <article class="texto">%s
        <p class="ressalva">Material educativo geral. Não substitui avaliação técnica nem a consulta às normas vigentes.</p>
        </article>
        <div class="texto-fim">
          <a class="botao" href="../../%s">Ver o serviço: %s</a>
          <a class="botao botao--fio" href="../index.html">Todos os artigos</a>
        </div>
      </div>
    </section>''' % (assunto, titulo, a["resumo"], a["corpo"], v["arquivo"], v["aba"]), r="../../", tipo="article", social=imagem_social(v["arquivo"]),
        extra=trilha(("Caderno técnico", "blog/"), (titulo, arquivo)) + dados_estruturados({
            "@type": "Article", "headline": titulo, "description": a["desc"], "inLanguage": "pt-BR", "mainEntityOfPage": URL + arquivo,
            "author": {"@type": "Person", "name": "Denys Pinto Gonçalves", "jobTitle": "Engenheiro Mecânico"}, "publisher": {"@type": "Organization", "name": "DPG Engenharia Mecânica"}}))


def pagina_realizados():
    tipos = [v["aba"] for v in SERVICOS if any(o["tipo"] == v["aba"] for o in OBRAS)]
    filtro = ('<div class="filtro" role="group" aria-label="Filtrar por serviço"><button type="button" aria-pressed="true" data-tipo="">Todos</button>%s</div>'
              % "".join('<button type="button" aria-pressed="false" data-tipo="%s">%s</button>' % (t, t) for t in tipos)) if len(tipos) > 1 else ""
    corpo = '%s\n        <div class="realizados">%s\n        </div>' % (filtro, "".join(map(cartao, OBRAS))) if OBRAS else \
        '<p class="vazio">Os registros de serviços executados estão sendo organizados para publicação. Para conhecer trabalhos parecidos com o seu, <a class="elo" href="%s" target="_blank" rel="noopener">fale com o engenheiro</a>.</p>' % ZAP
    return pagina("servicos-realizados.html", "Serviços Realizados", "Serviços de engenharia mecânica realizados pela DPG: rigging, adequação de máquinas, laudos, projetos, linhas de vida e climatização.", '''
    <section class="capa-interna">
      <div class="diagonal" aria-hidden="true"></div>
      <div class="caixa">
        <p class="trilha"><a href="index.html">Início</a> / Serviços realizados</p>
        <h1>Serviços realizados</h1>
        <p>Trabalhos executados pela DPG, com o tipo de serviço, o local e o que foi entregue.</p>
      </div>
    </section>
    <section class="secao">
      <div class="caixa">
        %s
      </div>
    </section>''' % corpo)


# ============================================================================= gravação
def trocar(html, nome, novo):
    """Substitui o trecho entre <!-- AUTO:nome --> e <!-- /AUTO:nome -->."""
    ini, fim = "<!-- AUTO:%s -->" % nome, "<!-- /AUTO:%s -->" % nome
    a, b = html.index(ini) + len(ini), html.index(fim)
    return html[:a] + novo + html[b:]


def main():
    tipos = {v["aba"] for v in SERVICOS}
    for o in REALIZADOS:                                               # evita erro de digitação no tipo ou foto faltando
        assert o["tipo"] in tipos, "Tipo desconhecido em REALIZADOS: " + o["tipo"]
        for f, _ in o["fotos"]:
            assert (RAIZ / "assets/realizados" / f).exists(), "Foto não encontrada: " + f

    for nome, _, logo in EMPRESAS:
        assert not logo or (RAIZ / "assets/empresas" / logo).exists(), "Logo não encontrada: " + logo

    for v in SERVICOS:
        if not v.get("manual"):
            (RAIZ / v["arquivo"]).write_text(pagina_servico(v), encoding="utf-8")
    (RAIZ / "servicos-realizados.html").write_text(pagina_realizados(), encoding="utf-8")

    # Página de erro: caminhos absolutos, porque o GitHub a mostra em qualquer endereço do site
    erro = pagina("404.html", "Página não encontrada", "Página não encontrada.", '''
    <section class="capa-interna"><div class="caixa">
      <h1>Essa página não existe mais</h1>
      <p>O endereço pode ter mudado. Escolha abaixo o que você procura.</p>
    </div></section>''' + situacoes())
    (RAIZ / "404.html").write_text(erro.replace("<head>\n", '<head>\n  <base href="%s">\n  <meta name="robots" content="noindex">\n' % URL, 1).replace('href="#conteudo"', 'href="404.html#conteudo"'), encoding="utf-8")

    for a in LISTA:
        if a[0] in TEXTOS:
            destino = RAIZ / "blog/artigos" / (a[0] + ".html")
            if a in publicados():
                destino.write_text(pagina_artigo(*a), encoding="utf-8")
            else:
                destino.unlink(missing_ok=True)                        # rascunho não fica no site

    manuais = [RAIZ / "index.html", RAIZ / "climatizacao.html", RAIZ / "blog/index.html"] + [RAIZ / "blog/artigos" / (a[0] + ".html") for a in LISTA if a[0] not in TEXTOS]
    for p in manuais:
        r = "../" * (len(p.relative_to(RAIZ).parts) - 1)
        html = p.read_text(encoding="utf-8")
        atual = str(p.relative_to(RAIZ))
        html = trocar(html, "menu", menu(r, atual)); html = trocar(html, "abas", abas(r, atual)); html = trocar(html, "rodape", carimbo_rodape(r))
        for antiga in URLS_ANTIGAS:                                    # canonical, og:url e dados estruturados
            html = html.replace(antiga, URL)
        html = trocar(html, "rapido", contato_rapido(atual))
        if atual == "blog/index.html":
            html = trocar(html, "artigos", lista_artigos(""))
        if atual in ("index.html", "climatizacao.html"):
            html = trocar(html, "contato-extra", contato_extra())
        if atual == "climatizacao.html":
            v = next(v for v in SERVICOS if v["arquivo"] == atual)
            html = trocar(html, "confianca", confianca()); html = trocar(html, "envio", faixa_envio(v)); html = trocar(html, "duvidas", duvidas(v["duvidas"]))
        if atual == "index.html":
            html = trocar(html, "foto-rt", foto_rt()); html = trocar(html, "credito", credito()); html = trocar(html, "artigos", lista_artigos("blog/", 6)); html = trocar(html, "depoimentos", depoimentos())
            html = trocar(html, "confianca", confianca()); html = trocar(html, "situacoes", situacoes()); html = trocar(html, "duvidas", duvidas(DUVIDAS_GERAIS))
            html = trocar(html, "carrossel", carrossel()); html = trocar(html, "servicos", lista_servicos())
            html = trocar(html, "realizados", realizados_home()); html = trocar(html, "opcoes", opcoes()); html = trocar(html, "empresas", empresas())
        p.write_text(html, encoding="utf-8")

    urls = ["", *[v["arquivo"] for v in SERVICOS], "servicos-realizados.html", "blog/", *["blog/artigos/" + p.name for p in sorted((RAIZ / "blog/artigos").glob("*.html"))]]
    if not OBRAS:
        urls.remove("servicos-realizados.html")                        # página ainda sem conteúdo não vai para o Google
    (RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join("  <url><loc>%s%s</loc></url>\n" % (URL, u) for u in urls) + "</urlset>\n", encoding="utf-8")
    # Domínio próprio: o GitHub Pages lê o endereço do arquivo CNAME
    dominio = URL.split("/")[2]
    if dominio.endswith("github.io"):
        (RAIZ / "CNAME").unlink(missing_ok=True)
    else:
        (RAIZ / "CNAME").write_text(dominio + "\n", encoding="utf-8")
    (RAIZ / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % URL, encoding="utf-8")
    print("ok: %d páginas de serviço, %d serviços realizados%s" % (sum(not v.get("manual") for v in SERVICOS), len(OBRAS), " (PRÉVIA: não publique)" if PREVIA else ""))


if __name__ == "__main__":
    main()
