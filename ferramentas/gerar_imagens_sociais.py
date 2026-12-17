"""
Cria a imagem que aparece ao compartilhar o link de cada serviço (WhatsApp, LinkedIn): 1200 x 630 px.

    pip install playwright      (usa o Google Chrome instalado no computador)
    python3 ferramentas/gerar_imagens_sociais.py

Rode de novo ao criar um serviço ou mudar o nome ou o desenho dele; depois rode gerar_paginas.py.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

from conteudo import SERVICOS
from gerar_paginas import DESENHOS, RAIZ

CSS = (RAIZ / "styles.css").read_text(encoding="utf-8")
MARCA = (RAIZ / "assets/dpg-monograma.svg").read_text(encoding="utf-8")
PAGINA = """<style>%s
  body { width: 1200px; height: 630px; overflow: hidden; position: relative; background: %s; color: %s; }
  header { position: absolute; left: 56px; top: 44px; right: 56px; display: flex; justify-content: space-between; align-items: center; font-size: 22px; }
  header svg { height: 46px; width: auto; %s }
  h1 { position: absolute; left: 56px; top: 118px; right: 56px; font-size: %dpx; line-height: 1.04; letter-spacing: -.04em; }
  figure { position: absolute; left: 150px; top: 200px; width: 1180px; clip-path: inset(0 24.5%% 0 0); }  /* corta o quadro de dados, ilegível neste tamanho */
  figure .t { display: none; }
  footer { position: absolute; left: 0; right: 0; bottom: 0; padding: 15px 56px; background: #245BDB; color: #fff; font-size: 23px; font-weight: 700; }
</style><header>%s<span>Juiz de Fora, MG</span></header><h1>%s</h1>
<figure class="desenho desenho--capa%s">%s</figure><footer>Eng. Denys Pinto Gonçalves · CREA-MG 142398574-5</footer>"""


def main():
    destino = RAIZ / "assets/social"
    destino.mkdir(exist_ok=True)
    with sync_playwright() as w:
        nav = w.chromium.launch(channel="chrome")
        aba = nav.new_page(viewport={"width": 1200, "height": 630})
        for v in SERVICOS:
            esc = v["escuro"]
            aba.set_content(PAGINA % (CSS, "#111820" if esc else "#F2F4F7", "#fff" if esc else "#111820", "filter: invert(1);" if esc else "",
                                      68 if len(v["nome"]) < 30 else 56, MARCA, v["nome"], " desenho--escuro" if esc else "", DESENHOS[v["desenho"]]()))
            aba.screenshot(path=str(destino / (Path(v["arquivo"]).stem + ".jpg")), type="jpeg", quality=82)
        nav.close()


if __name__ == "__main__":
    main()
