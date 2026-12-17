/* ==========================================================================
   DPG Engenharia Mecânica — script do site (usado por todas as páginas)
   --------------------------------------------------------------------------
   Sem dependências e sem etapa de build. Blocos:
     1. Configuração (número do WhatsApp)
     2. Menu do celular
     3. Sombra do cabeçalho ao rolar
     4. Traçado dos desenhos técnicos (SVG)
     5. Revelação dos títulos ao rolar
     6. Formulário -> mensagem no WhatsApp
     7. Carrossel de serviços (home)
     8. Filtro de serviços realizados
     9. Contato rápido (botão flutuante) e mensagem pronta do WhatsApp
    10. Medição de visitas (Google Analytics), só com consentimento
   ========================================================================== */
(function () {
  "use strict";

  /* 1. Configuração ------------------------------------------------------- */
  // Para trocar o número de atendimento, altere SOMENTE esta linha
  // (e os links wa.me escritos direto no HTML).
  var WHATSAPP = "5532999042269";

  // Respeita quem pediu menos movimento no sistema operacional.
  var menosMovimento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 2. Menu do celular ---------------------------------------------------- */
  var botaoMenu = document.querySelector(".abre-menu");
  var menu = document.querySelector(".menu");

  function alternarMenu(abrir) {
    if (!botaoMenu || !menu) return;
    botaoMenu.setAttribute("aria-expanded", String(abrir));
    botaoMenu.setAttribute("aria-label", abrir ? "Fechar menu" : "Abrir menu");
    menu.classList.toggle("aberto", abrir);
    document.body.classList.toggle("menu-aberto", abrir);
  }

  if (botaoMenu && menu) {
    botaoMenu.addEventListener("click", function () {
      alternarMenu(botaoMenu.getAttribute("aria-expanded") !== "true");
    });
    // Fecha ao escolher um item ou apertar Esc.
    menu.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () { alternarMenu(false); });
    });
    document.addEventListener("keydown", function (evento) {
      if (evento.key === "Escape") alternarMenu(false);
    });
  }

  /* 3. Sombra do cabeçalho ao rolar --------------------------------------- */
  var cabecalho = document.querySelector(".cabecalho");
  function marcarRolagem() {
    if (cabecalho) cabecalho.classList.toggle("rolou", window.scrollY > 8);
  }
  window.addEventListener("scroll", marcarRolagem, { passive: true });
  marcarRolagem();

  /* 4. Traçado dos desenhos técnicos -------------------------------------- */
  // Cada <figure class="desenho"> contém um SVG. Tudo o que estiver dentro de
  // um grupo .tinta é "desenhado" linha a linha (técnica do stroke-dashoffset).
  // Elementos dentro de .tarde aparecem depois, por CSS (textos, preenchimentos).
  var GEOMETRIAS = "path, line, polyline, polygon, rect, circle, ellipse";
  var DURACAO_TOTAL = 2200; // ms para o desenho inteiro começar a aparecer
  var DURACAO_LINHA = 900;  // ms que cada linha leva para ser traçada

  function prepararDesenho(figura) {
    var linhas = figura.querySelectorAll(".tinta " + GEOMETRIAS);
    var passo = Math.min(45, DURACAO_TOTAL / Math.max(linhas.length, 1));
    // As linhas usam vector-effect: non-scaling-stroke (espessura constante na tela),
    // e nesse modo o tracejado é medido em pixels de tela. Por isso o comprimento
    // é corrigido pela escala em que o SVG está sendo exibido (+10% de folga).
    var svg = figura.querySelector("svg");
    var escala = svg && svg.viewBox.baseVal.width ? svg.getBoundingClientRect().width / svg.viewBox.baseVal.width : 1;
    var fator = Math.max(1, escala) * 1.1;
    linhas.forEach(function (linha, indice) {
      // Linhas tracejadas (eixos, retornos) não podem usar esta técnica: ficam em .tarde.
      if (linha.closest(".tarde") || typeof linha.getTotalLength !== "function") return;
      var comprimento = Math.ceil(linha.getTotalLength() * fator);
      linha.style.strokeDasharray = comprimento;
      linha.style.strokeDashoffset = comprimento;
      linha.style.transition = "stroke-dashoffset " + DURACAO_LINHA + "ms cubic-bezier(.6,0,.2,1) " + Math.round(indice * passo) + "ms";
    });
  }

  function tracarDesenho(figura) {
    figura.classList.add("tracado");
    var linhas = figura.querySelectorAll(".tinta " + GEOMETRIAS);
    linhas.forEach(function (linha) {
      if (!linha.closest(".tarde")) linha.style.strokeDashoffset = "0";
    });
    // Terminado o traçado, remove o tracejado para o desenho não abrir falhas
    // se a janela for redimensionada (ex.: girar o celular).
    setTimeout(function () {
      linhas.forEach(function (linha) {
        linha.style.transition = "none";
        linha.style.strokeDasharray = "";
        linha.style.strokeDashoffset = "";
      });
    }, DURACAO_TOTAL + DURACAO_LINHA + 300);
  }

  var desenhos = document.querySelectorAll(".desenho");
  if (menosMovimento || !("IntersectionObserver" in window)) {
    // Sem animação: mostra tudo pronto.
    desenhos.forEach(function (figura) { figura.classList.add("tracado"); });
  } else {
    desenhos.forEach(prepararDesenho);
    var observadorDesenho = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (!entrada.isIntersecting) return;
        tracarDesenho(entrada.target);
        observadorDesenho.unobserve(entrada.target);
      });
    }, { threshold: 0.25 });
    desenhos.forEach(function (figura) { observadorDesenho.observe(figura); });
  }

  /* 5. Revelação dos títulos ao rolar ------------------------------------- */
  var revelar = document.querySelectorAll(".revela");
  if (menosMovimento || !("IntersectionObserver" in window)) {
    revelar.forEach(function (item) { item.classList.add("visivel"); });
  } else {
    var observadorTitulo = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (!entrada.isIntersecting) return;
        entrada.target.classList.add("visivel");
        observadorTitulo.unobserve(entrada.target);
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    revelar.forEach(function (item) { observadorTitulo.observe(item); });
  }

  /* 6. Formulário -> WhatsApp --------------------------------------------- */
  // O site não tem servidor: o formulário apenas monta uma mensagem e abre o
  // WhatsApp. Nenhum dado é armazenado. A saudação vem do atributo
  // data-saudacao do <form>, para cada página ter a sua.
  var formulario = document.getElementById("formulario-contato");
  if (formulario) {
    formulario.addEventListener("submit", function (evento) {
      evento.preventDefault();
      if (!formulario.reportValidity()) return;

      var dados = new FormData(formulario);
      var mensagem = [
        formulario.dataset.saudacao || "Olá! Gostaria de falar com a DPG Engenharia Mecânica.",
        "",
        "Nome: " + dados.get("nome"),
        "Empresa: " + (dados.get("empresa") || "não informada"),
        "Cidade/UF: " + dados.get("cidade"),
        "Serviço: " + dados.get("servico"),
        "",
        "Descrição:",
        dados.get("mensagem")
      ].join("\n");

      var endereco = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(mensagem);
      var janela = window.open(endereco, "_blank");
      if (janela) janela.opener = null; // segurança: a nova aba não acessa esta página

      // Se o navegador bloquear a nova aba, oferece o link para o visitante clicar.
      var retorno = document.getElementById("retorno");
      if (retorno) {
        retorno.textContent = janela ? "Mensagem pronta no WhatsApp. " : "Seu navegador bloqueou a nova aba. ";
        var link = document.createElement("a");
        link.href = endereco;
        link.target = "_blank";
        link.rel = "noopener";
        link.textContent = "Abrir o WhatsApp com a mensagem";
        retorno.appendChild(link);
      }
    });
  }

  /* 7. Carrossel de serviços ---------------------------------------------- */
  // A rolagem é nativa (funciona com o dedo e sem este script). Aqui entram as setas, os
  // marcadores e a troca automática, que para de vez quando o visitante assume o controle.
  var TEMPO_SLIDE = 8000; // ms em cada slide
  var carrossel = document.querySelector(".carrossel");
  if (carrossel) {
    var trilho = carrossel.querySelector(".trilho");
    var slides = trilho.querySelectorAll(".slide");
    var pontos = carrossel.querySelector(".pontos");
    var pausa = carrossel.querySelector(".pausa");
    var atual = 0, relogio = null, naTela = true, sobre = false, tocando = !menosMovimento;

    var irPara = function (indice) {
      indice = (indice + slides.length) % slides.length;
      trilho.scrollTo({ left: indice * trilho.clientWidth, behavior: menosMovimento ? "auto" : "smooth" });
    };
    var marcar = function () { // destaca o marcador do slide visível
      atual = Math.round(trilho.scrollLeft / trilho.clientWidth);
      carrossel.classList.toggle("escuro", slides[atual].classList.contains("capa--escura"));
      pontos.querySelectorAll("button").forEach(function (b, i) { b.setAttribute("aria-current", String(i === atual)); });
      // Slide fora da tela não recebe foco pelo teclado
      slides.forEach(function (s, i) { s.inert = i !== atual; });
    };
    var agendar = function () {
      clearTimeout(relogio);
      if (tocando && naTela && !sobre && !document.hidden) relogio = setTimeout(function () { irPara(atual + 1); agendar(); }, TEMPO_SLIDE);
    };
    var tocar = function (sim) {
      tocando = sim;
      pausa.classList.toggle("parado", !sim);
      pausa.setAttribute("aria-label", sim ? "Pausar a troca automática" : "Retomar a troca automática");
      agendar();
    };

    slides.forEach(function (slide, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", slide.getAttribute("aria-label"));
      b.title = slide.getAttribute("aria-label").split(": ")[1];
      b.addEventListener("click", function () { tocar(false); irPara(i); });
      pontos.appendChild(b);
    });
    carrossel.querySelector(".seta-e").addEventListener("click", function () { tocar(false); irPara(atual - 1); });
    carrossel.querySelector(".seta-d").addEventListener("click", function () { tocar(false); irPara(atual + 1); });
    pausa.addEventListener("click", function () { tocar(!tocando); });
    trilho.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      e.preventDefault(); tocar(false); irPara(atual + (e.key === "ArrowRight" ? 1 : -1));
    });
    trilho.addEventListener("scroll", marcar, { passive: true });
    trilho.addEventListener("touchstart", function () { tocar(false); }, { passive: true });
    window.addEventListener("resize", function () { trilho.scrollTo({ left: atual * trilho.clientWidth, behavior: "auto" }); });
    carrossel.addEventListener("mouseenter", function () { sobre = true; agendar(); });
    carrossel.addEventListener("mouseleave", function () { sobre = false; agendar(); });
    carrossel.addEventListener("focusin", function (e) { if (e.target.matches(":focus-visible")) tocar(false); });
    document.addEventListener("visibilitychange", agendar);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (e) { naTela = e[0].isIntersecting; agendar(); }, { threshold: 0.4 }).observe(carrossel);
    }
    marcar();
    tocar(tocando);
  }

  // Deixa a aba do serviço atual visível na faixa (no celular ela rola de lado)
  var abaAtual = document.querySelector('.abas a[aria-current="page"]');
  if (abaAtual) abaAtual.parentNode.scrollLeft = abaAtual.offsetLeft - 40;

  /* 8. Filtro de serviços realizados --------------------------------------- */
  var botoesFiltro = document.querySelectorAll(".filtro button");
  botoesFiltro.forEach(function (botao) {
    botao.addEventListener("click", function () {
      botoesFiltro.forEach(function (b) { b.setAttribute("aria-pressed", String(b === botao)); });
      document.querySelectorAll(".realizado").forEach(function (cartao) {
        cartao.hidden = Boolean(botao.dataset.tipo) && cartao.dataset.tipo !== botao.dataset.tipo;
      });
    });
  });

  /* 9. Contato rápido ------------------------------------------------------ */
  var rapido = document.querySelector(".contato-rapido");
  if (rapido) {
    // Todo link de WhatsApp da página já abre com a mensagem começada.
    var assunto = rapido.dataset.assunto;
    var texto = "Olá! Vim pelo site da DPG" + (assunto ? " e quero falar sobre: " + assunto + "." : " e quero tirar uma dúvida.");
    document.querySelectorAll('a[href="https://wa.me/' + WHATSAPP + '"]').forEach(function (link) {
      link.href += "?text=" + encodeURIComponent(texto);
    });
    // Aparece depois da capa e some quando o formulário ou o rodapé estão na tela (para não cobrir nada).
    var capa = document.querySelector(".carrossel, .capa, .capa-interna");
    var fins = document.querySelectorAll("#contato, .rodape");
    var mostrar = function () {
      var passou = !capa || capa.getBoundingClientRect().bottom < window.innerHeight * 0.5;
      var noFim = Array.prototype.some.call(fins, function (f) {
        var c = f.getBoundingClientRect(); return c.top < window.innerHeight - 80 && c.bottom > 0;
      });
      rapido.classList.toggle("visivel", passou && !noFim);
    };
    window.addEventListener("scroll", mostrar, { passive: true });
    window.addEventListener("resize", mostrar);
    mostrar();
  }

  /* 10. Medição ------------------------------------------------------------- */
  // Desligada enquanto ANALYTICS estiver vazio em ferramentas/conteudo.py. Ligada, nada é carregado
  // do Google antes de o visitante aceitar. Eventos medidos: clique no WhatsApp e envio do formulário.
  var codigo = rapido && rapido.dataset.medicao;
  if (codigo) {
    var lerEscolha = function () { try { return localStorage.getItem("dpg-cookies"); } catch (e) { return null; } };
    var gravarEscolha = function (v) { try { localStorage.setItem("dpg-cookies", v); } catch (e) { /* navegação privada */ } };
    var ligarMedicao = function () {
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", codigo);
      var s = document.createElement("script");
      s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(codigo);
      document.head.appendChild(s);
    };
    var medir = function (evento) { if (window.gtag) window.gtag("event", evento, { servico: rapido.dataset.assunto || "geral" }); };
    document.addEventListener("click", function (e) {
      if (e.target.closest('a[href*="wa.me/"]')) medir("clique_whatsapp");
    });
    if (formulario) formulario.addEventListener("submit", function () { medir("envio_formulario"); });

    if (lerEscolha() === "sim") ligarMedicao();
    else if (lerEscolha() !== "nao") {
      var aviso = document.createElement("section");
      aviso.className = "cookies";
      aviso.setAttribute("aria-label", "Aviso de cookies");
      aviso.innerHTML = "Podemos usar cookies do Google Analytics para contar visitas e melhorar o site? Ele funciona igual se você recusar.<div><button type=\"button\">Recusar</button><button type=\"button\">Aceitar</button></div>";
      var botoes = aviso.querySelectorAll("button");
      botoes[0].addEventListener("click", function () { gravarEscolha("nao"); aviso.remove(); });
      botoes[1].addEventListener("click", function () { gravarEscolha("sim"); aviso.remove(); ligarMedicao(); });
      document.body.appendChild(aviso);
    }
  }

  /* Ano corrente no rodapé */
  var ano = document.getElementById("ano");
  if (ano) ano.textContent = String(new Date().getFullYear());
})();
