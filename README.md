# DPG Engenharia Mecânica — site principal

Site estático com as duas frentes da DPG: **rigging, laudos, adequação a normas, projetos mecânicos e RT** (`index.html`) e **climatização, exaustão, água gelada, refrigeração, gases e incêndio** (`climatizacao.html`, conteúdo que antes ficava no repositório site-hvac). Responsável técnico: Eng. Denys Pinto Gonçalves, CREA-MG 142398574-5, Juiz de Fora/MG.

No ar em: https://engenhariadpg.github.io/site-consultoria/

HTML, CSS e JavaScript puros, sem framework. As páginas de serviço são montadas por um script Python (ver "Como alterar") e publicadas como arquivos prontos no GitHub Pages.

## Estrutura

| Arquivo | O que é |
| --- | --- |
| `index.html` | Página inicial: capa com desenho técnico animado, serviços, resumo de climatização, entregas, normas, processo, responsável técnico, caderno e contato |
| `plano-de-rigging.html`, `adequacao-de-maquinas.html`, `projetos-de-maquinas.html`, `laudos-de-maquinas.html`, `laudos-de-equipamentos.html`, `seguranca-do-trabalho.html`, `ppci.html`, `responsabilidade-tecnica.html` | Uma página por serviço. **Geradas**: não edite à mão |
| `servicos-realizados.html` | Serviços já executados, com fotos. **Gerada** |
| `climatizacao.html` | Frente de HVAC completa: capa, serviços, entregas, normas, processo e contato |
| `styles.css` | Folha de estilos, comentada e dividida em seções numeradas. Vale para todas as páginas |
| `script.js` | Menu do celular, animação de traçado dos desenhos, formulário que abre o WhatsApp. Vale para todas as páginas |
| `assets/` | Logo oficial (`dpg-monograma.svg`, `dpg-assinatura.svg`), fotos e imagens de compartilhamento (`capa-social.png` e `capa-social-hvac.png`) |
| `blog/` | Caderno técnico: índice e artigos |
| `ferramentas/` | Scripts Python que geram os desenhos técnicos (SVG) embutidos nas páginas |

## Identidade visual

Segue o Manual de Marca DPG (out/2026): preto `#000000`, grafite `#111820`, azul técnico `#245BDB`, branco e cinzas de apoio `#F2F4F7` / `#5B6470`; tipografia Arial; grafismo diagonal azul. As cores ficam em variáveis no topo do `styles.css` (`:root`). O logo é sempre o arquivo oficial, nunca redigitado.

A classe `capa--escura` troca a capa clara pela escura.

## Como alterar

**Textos das páginas de serviço, abas, carrossel e serviços realizados** ficam num só lugar: `ferramentas/conteudo.py`. Depois de mudar:

```
python3 ferramentas/gerar_paginas.py            # gera as páginas e atualiza menu, abas, rodapé e sitemap em todo o site
python3 ferramentas/gerar_paginas.py --previa   # idem, incluindo rascunhos (só para conferir, não publicar)
```

**Novo serviço realizado:** coloque as fotos em `assets/realizados/` e acrescente um item em `REALIZADOS`. Só publique obra, cliente e foto com autorização.

**Dúvidas frequentes, "o que mandar" e "Qual é a sua situação?"** também ficam em `conteudo.py` (`duvidas`, `envie`, `SITUACOES` e `DUVIDAS_GERAIS`).

**Artigos do caderno técnico:** `ferramentas/artigos.py` (ordem, textos e rascunhos).

**Imagem ao compartilhar o link:** `python3 ferramentas/gerar_imagens_sociais.py` cria uma por serviço em `assets/social/` (precisa do pacote Playwright e do Google Chrome).

**Logo de empresa atendida:** coloque o arquivo oficial em `assets/empresas/` e informe o nome dele em `EMPRESAS`.

Em `index.html`, `climatizacao.html` e `blog/`, o que está entre `<!-- AUTO:... -->` e `<!-- /AUTO:... -->` é reescrito pelo script; o resto é editado à mão.


- **Textos, serviços e normas:** direto no `index.html` ou no `climatizacao.html`. Cada seção tem um comentário de abertura.
- **Número do WhatsApp:** variável `WHATSAPP` no topo do `script.js` e links `wa.me` no HTML.
- **Menu, abas e rodapé:** funções no início de `ferramentas/gerar_paginas.py`.
- **Desenhos das páginas de serviço:** `ferramentas/gerar_servicos.py`.
- **Serviço de HVAC novo:** acrescente em `climatizacao.html` (com um `id`) e na grade `.sistemas` do `index.html`.
- **Cores e espaçamentos:** variáveis em `:root`, no início do `styles.css`.
- **Desenhos técnicos:** são SVG gerados por código. Na página, cada um fica entre os marcadores `<!-- DESENHO:nome -->` e `<!-- /DESENHO:nome -->`. Para mudar um desenho, edite o script e rode de novo na raiz do repositório:

```
python3 ferramentas/gerar_pranchas.py consultoria index.html   # figuras da seção "Entregas"
python3 ferramentas/gerar_hvac.py climatizacao.html            # capa da climatização
python3 ferramentas/gerar_pranchas.py hvac climatizacao.html   # figuras da climatização
```

  `ferramentas/desenho.py` é a pequena biblioteca comum (linhas, cotas com setas, balões, sólidos).
- **Novo artigo:** copie um arquivo de `blog/artigos/`, troque título, descrição e texto, e acrescente o link em `blog/index.html`, no `index.html` ou `climatizacao.html` (seção "Caderno técnico") e no `sitemap.xml`.

## Dados do site: e-mail, avaliações, foto, medição e domínio

Ficam no início de `ferramentas/conteudo.py`. Vazio = não aparece. Depois de preencher, rode `gerar_paginas.py`.

**Domínio próprio** (nesta ordem, para o site não sair do ar):
1. No painel do domínio, aponte o DNS para o GitHub Pages (registros em https://docs.github.com/pages, "custom domain").
2. Troque `URL` em `conteudo.py` e rode o gerador: ele atualiza os endereços e cria o `CNAME`.
3. Publique e, em Settings > Pages, marque "Enforce HTTPS".

## Cuidados de conteúdo

- Os desenhos e valores são ilustrativos; não representam cliente ou obra específica.
- Não publicar prazos, quantidade de projetos, certificações ou depoimentos que não possam ser comprovados.
- As normas citadas devem ser conferidas na edição vigente antes de cada revisão do site.
- Foto da talha: Eric Stoynov / Unsplash (uso livre, crédito no rodapé). Não representa trabalho da DPG.
- Em climatização, a DPG projeta e documenta; instalação e fornecimento de equipamentos não são oferecidos.
- O desenho do guindaste é original e genérico; não reproduz desenho de fabricante.

## Testar no computador

```
python3 -m http.server 8000
```

Depois abra `http://localhost:8000`.
