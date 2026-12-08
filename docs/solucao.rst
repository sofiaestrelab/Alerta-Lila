A solução proposta
==================

A Lila é uma plataforma de **prevenção, orientação e comunidade digital**, com um agente de IA especializado em golpes, pensado para oferecer uma experiência humanizada e acessível.

Três pilares
------------

.. raw:: html

   <div class="lila-grid">
     <div class="lila-card"><h4>Prevenção</h4><p>Ensinar a reconhecer sinais de alerta e evitar novas fraudes.</p></div>
     <div class="lila-card"><h4>Apoio pós-golpe</h4><p>Orientar a usuária com um plano de ação adaptado ao tipo de incidente.</p></div>
     <div class="lila-card"><h4>Comunidade</h4><p>Promover troca de experiências e acolhimento por meio de relatos sob pseudônimo.</p></div>
   </div>

Como a Lila atua
----------------

1. **Reconhece o perfil:** identifica o perfil de vulnerabilidade de cada mulher. Perfis previstos: consumidora digital frequente, protetora familiar e empreendedora.
2. **Orienta em segundos:** avalia o link ou a mensagem e explica, em linguagem simples, o que fazer.
3. **Conecta à comunidade:** relatos anônimos alimentam alertas reais, com base nos boletins do CERT.br.

Jornadas de usuária (personas)
------------------------------

**Mariana, 19 anos, consumidora digital frequente.**
Começou a lidar com dinheiro agora e adora comprar na Shopee. Tem familiaridade com tecnologia, mas está mais exposta a golpes de compras online. Recebe um link suspeito, conhece a Lila nas redes sociais e cria um login anônimo por pesquisa de perfil. O agente identifica o golpe antes de ela agir e a Lila segue alertando de acordo com o perfil dela (prevenção contínua).

**Amélia, 60 anos, mãe da Mariana.**
No dia seguinte, Amélia cai em um golpe. Mariana compartilha a Lila com a mãe, que relata o golpe de forma anônima, recebe o auxílio necessário e o passo a passo da denúncia. Depois, publica a experiência na central de golpes, e a comunidade reconhece o relato e ajuda outras mulheres a evitar o mesmo golpe.

Funcionalidades do protótipo
----------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Funcionalidade
     - O que faz
   * - Acesso sem cadastro obrigatório
     - Modo visitante para consultar orientações e relatos, sem exigir dados pessoais.
   * - Identidade por pseudônimo
     - Nome de usuário gerado pela plataforma (com opção de sortear outro), senha escolhida pela usuária e catálogo de avatares.
   * - Triagem de golpes
     - Relato por texto, ditado por voz, envio de prints ou seleção do tipo de golpe.
   * - Orientação personalizada
     - Plano de ação conforme o tipo de incidente e o tempo aproximado desde o ocorrido.
   * - Kit pós-golpe
     - Roteiro para falar com o banco, modelo de boletim de ocorrência, glossário de termos técnicos e checklist de providências.
   * - Alertas contextuais
     - Avisos sobre tentativas de um segundo golpe, como falsas promessas de recuperação do dinheiro.
   * - Rede de confiança
     - Geração de mensagens para pedir ajuda a familiares ou pessoas próximas pelo WhatsApp.
   * - Mural de apoio
     - Consulta de relatos por categoria, reações de acolhimento e publicação por usuárias cadastradas sob pseudônimo.
   * - PWA
     - Instalação em navegadores compatíveis, sem depender de loja de aplicativos.

**Categorias iniciais de golpe:** fraudes por Pix, clonagem de WhatsApp, golpes amorosos e chantagem, e compras ou boletos falsos.

Central de alertas da comunidade
--------------------------------

- **Padrões reais:** alertas gerados a partir de relatos verificados.
- **Boletins oficiais:** integração com os boletins do CERT.br.
- **Triagem segura:** regras de segurança para evitar desinformação e links maliciosos.
