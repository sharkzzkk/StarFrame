<p align="center">
  <img src="docs/images/capcraft-512.png" alt="Ícone do StarFrame" width="128">
</p>

<h1 align="center">StarFrame para Android</h1>

<p align="center">
  <b>Um espaço independente para criar, editar e transformar vídeos e imagens diretamente no Android.</b><br>
  Criado e desenvolvido individualmente por Shark, com identidade e direção próprias.
</p>

<p align="center">
  <img alt="Motor de processamento" src="https://img.shields.io/badge/engine-Rust-lightblue?style=flat&logo=rust&logoColor=white">
  <img alt="Interface Kotlin e Jetpack Compose" src="https://img.shields.io/badge/UI-Kotlin%20%C2%B7%20Jetpack%20Compose-blue?style=flat">
  <img alt="Android mínimo 10" src="https://img.shields.io/badge/min-Android%2010%20%28API%2029%29-blue?style=flat">
  <img alt="Licença AGPL" src="https://img.shields.io/badge/license-AGPL--3.0--or--later-blue?style=flat">
  <img alt="Versão 1.0.0" src="https://img.shields.io/badge/version-1.0.0-4d9cff?style=flat">
</p>

<p align="center">
  <a href="https://github.com/sharkzzkk/StarFrame/releases">Versões e lançamentos</a> ·
  <a href="#visao-geral">Visão geral</a> ·
  <a href="#recursos-do-editor">Recursos</a> ·
  <a href="#privacidade-e-armazenamento">Privacidade</a> ·
  <a href="#compilacao">Compilação</a> ·
  <a href="#creditos-e-licencas">Créditos</a>
</p>

---

## Visão geral

O **StarFrame** é um aplicativo independente de edição de vídeo e imagem para dispositivos Android. Seu propósito é reunir, em um único ambiente, ferramentas que normalmente fazem parte de diferentes etapas de uma produção audiovisual: organização de mídia, montagem, ajustes visuais, composição em camadas, tratamento de áudio, legendagem e exportação. A proposta é oferecer um fluxo de criação compreensível, com ferramentas acessíveis a partir do próprio dispositivo e sem exigir que a pessoa mantenha uma conta em um serviço remoto para começar um projeto.

O projeto é desenvolvido e mantido por um único criador. Isso significa que a concepção do aplicativo, a definição de prioridades, a integração das ferramentas, o acompanhamento dos problemas e a evolução da experiência são conduzidos dentro de um esforço independente. O StarFrame possui identidade própria e segue decisões de produto próprias. Não é uma distribuição oficial de outro editor, não é um produto de uma grande plataforma e não pretende se apresentar como representante de qualquer empresa externa.

A edição é organizada ao redor de projetos locais. Um projeto pode reunir clipes de vídeo, imagens, textos, adesivos, efeitos, transições e elementos de áudio. A linha do tempo permite estruturar esses elementos, ajustar sua duração e posicionamento e construir uma sequência que corresponda à intenção de quem está editando. A prévia permite acompanhar a composição enquanto as alterações são realizadas, e as ferramentas contextuais apresentam operações relacionadas ao item selecionado.

O StarFrame está na versão 1.0.0. O conjunto de recursos é amplo, mas o comportamento, a apresentação e a disponibilidade de ferramentas podem mudar entre versões. A fase beta também significa que podem existir limitações, incompatibilidades específicas de aparelhos e problemas ainda não identificados. A documentação descreve a direção e os recursos presentes no projeto, mas não substitui os avisos de cada versão nem garante que todos os dispositivos apresentem resultados idênticos.

## Princípios do projeto

### Independência

O StarFrame é um projeto independente, com nome, identidade, organização e decisões próprias. A existência de referências técnicas ou de componentes derivados de outros projetos não transforma o aplicativo em produto oficial desses projetos. As contribuições externas são reconhecidas nos locais apropriados, e os avisos de licença continuam acompanhando a distribuição.

### Criação no próprio dispositivo

O fluxo principal foi pensado para trabalhar com os arquivos disponíveis no telefone. A pessoa seleciona vídeos e imagens, organiza o material e desenvolve a edição no próprio aparelho. O aplicativo não exige a criação de uma conta para utilizar o fluxo local de projetos. Recursos que precisam de arquivos adicionais, como determinados modelos de processamento, podem realizar downloads quando a ferramenta correspondente é solicitada.

### Ferramentas em um só fluxo

A montagem de um vídeo envolve decisões de imagem, ritmo, áudio, texto e composição. Por isso, o StarFrame reúne ferramentas de linha do tempo, edição de clipes, sobreposições, filtros, efeitos, transições, legendas, som e exportação. O objetivo é reduzir a necessidade de alternar constantemente entre aplicativos diferentes durante uma edição comum.

### Evolução contínua

O aplicativo é desenvolvido de forma incremental. Correções, melhorias de desempenho, ajustes de interface e novas possibilidades podem ser introduzidos ao longo do tempo. Nem toda ideia planejada representa um recurso já concluído, e a indicação de beta deve ser considerada ao utilizar o aplicativo em trabalhos importantes.

## Interface e fluxo de trabalho

<p align="center">
  <img src="docs/images/home.png" alt="Tela inicial do StarFrame" width="250">
  <br>
  <sub>Tela inicial, projetos recentes e atalhos para ferramentas.</sub>
</p>

A tela inicial funciona como ponto de entrada para a criação e para a retomada de trabalhos existentes. A partir dela, é possível iniciar um projeto com mídia do dispositivo, abrir projetos recentes e acessar ferramentas auxiliares. A organização busca manter as ações frequentes próximas, sem exigir que a pessoa percorra uma sequência extensa de telas antes de começar a editar.

Ao iniciar um projeto, a mídia escolhida é incorporada ao contexto de edição. O material pode ser organizado na linha do tempo e manipulado individualmente. A seleção de um clipe ou de uma camada disponibiliza ferramentas relacionadas àquele elemento, mantendo o espaço de prévia e a estrutura do projeto como referências centrais.

<p align="center">
  <img src="docs/images/editor.png" alt="Área principal do editor StarFrame" width="250">
  <br>
  <sub>Prévia, controles de reprodução, linha do tempo e ferramentas do editor.</sub>
</p>

A interface do editor combina uma área de visualização com controles de reprodução e uma linha do tempo composta por faixas. Essa estrutura permite acompanhar o resultado e, ao mesmo tempo, compreender como os elementos estão distribuídos no projeto. A pessoa pode navegar pela sequência, selecionar itens e aplicar operações sem perder a referência geral da montagem.

## Recursos do editor

### Linha do tempo e montagem

A linha do tempo é a estrutura central de organização do projeto. Ela permite trabalhar com os trechos que formam a sequência, controlar sua posição e ajustar a duração de cada elemento. As operações disponíveis incluem aparar, mover, dividir, excluir, duplicar e substituir clipes. A seleção múltipla facilita operações em mais de um item, enquanto os recursos de desfazer e refazer ajudam a experimentar alterações sem tornar cada decisão irreversível.

O zoom da linha do tempo permite alternar entre uma visão mais ampla da montagem e uma visão mais detalhada de um trecho específico. Essa possibilidade é importante quando há cortes próximos, camadas sobrepostas ou elementos curtos que exigem posicionamento cuidadoso. O comportamento de zoom e navegação pode variar de acordo com o tamanho do projeto e com a capacidade do dispositivo.

### Velocidade e movimento

Os controles de velocidade permitem alterar o ritmo de reprodução de um clipe. Além de ajustes uniformes, o projeto inclui curvas de velocidade para criar variações ao longo do trecho. Congelar um quadro, inverter a reprodução, controlar volume e aplicar fades são operações que ampliam as possibilidades de ritmo e acabamento.

Os quadros-chave permitem animar propriedades ao longo do tempo. Com eles, transformações podem evoluir durante a reprodução, em vez de permanecerem estáticas. O uso de keyframes possibilita criar movimentos e mudanças graduais em elementos compatíveis com esse sistema.

### Recorte, enquadramento e composição

Ferramentas de corte, máscara e chroma key ajudam a controlar a área visível de um elemento e a integrá-lo à composição. O enquadramento pode ser adaptado a diferentes proporções de tela, e os fundos ajudam a preencher áreas que não são ocupadas pela mídia original. Esses recursos são úteis para preparar conteúdo destinado a formatos verticais, horizontais ou quadrados.

As camadas e sobreposições permitem combinar diferentes mídias em uma mesma composição. Propriedades como opacidade, transformação e modos de mesclagem ajudam a definir como cada elemento aparece em relação aos demais. A organização em faixas torna possível construir composições mais elaboradas sem tratar todo o conteúdo como um único clipe.

### Filtros e ajustes de imagem

<p align="center">
  <img src="docs/images/filters.png" alt="Painel de filtros" width="250">
  <br>
  <sub>Filtros com visualização aplicada ao material.</sub>
</p>

Os filtros oferecem estilos visuais que podem ser avaliados na própria mídia. A intensidade permite controlar o quanto o efeito participa do resultado. Além dos filtros, há ferramentas de ajuste que incluem controles de cor e tonalidade, HSL, curvas e rodas de cor. O objetivo é oferecer tanto alterações rápidas quanto controles mais específicos para quem deseja refinar a aparência da imagem.

Os ajustes devem ser avaliados em conjunto com o material original e com o destino da exportação. A aparência percebida na tela pode variar entre dispositivos, configurações de brilho e características do arquivo de origem. Uma prévia é uma referência de edição, não uma garantia de reprodução idêntica em todos os ecrãs.

### Efeitos e transições

<p align="center">
  <img src="docs/images/effects.png" alt="Painel de efeitos de vídeo" width="250">
  <br>
  <sub>Efeitos visuais organizados por categorias.</sub>
</p>

Os efeitos de vídeo podem ser aplicados a clipes ou organizados em faixas próprias, de acordo com o tipo de efeito e com a estrutura da edição. As categorias incluem diferentes abordagens visuais, como movimento, luz, distorção, aparência retrô, estilização e desfoque. A prévia ajuda a comparar o efeito com a mídia selecionada antes de finalizar a montagem.

<p align="center">
  <img src="docs/images/transitions.png" alt="Painel de transições" width="250">
  <br>
  <sub>Transições visualizadas com os clipes da sequência.</sub>
</p>

As transições controlam a passagem entre trechos consecutivos. Dissolução, desfoque, zoom, deslize, giro, glitch, separação RGB, wipes e outras opções permitem estabelecer diferentes relações entre uma cena e a seguinte. A escolha de uma transição deve considerar o ritmo e o contexto da montagem: uma transição chamativa pode funcionar em uma sequência dinâmica, enquanto uma passagem discreta pode preservar a continuidade de uma cena.

### Texto, títulos e elementos gráficos

<p align="center">
  <img src="docs/images/text.png" alt="Ferramentas de texto" width="250">
  <br>
  <sub>Modelos, fontes, estilos, efeitos, animações e balões de texto.</sub>
</p>

O sistema de texto permite adicionar títulos, chamadas, legendas manuais e elementos tipográficos à composição. Modelos prontos ajudam a iniciar uma criação, enquanto fontes e estilos permitem ajustar a identidade visual. Efeitos, animações e balões ampliam as possibilidades de apresentação. O texto pode funcionar como informação, destaque, identificação de uma cena ou parte integrante da linguagem visual do vídeo.

### Adesivos, etiquetas e desenho

<p align="center">
  <img src="docs/images/stickers.png" alt="Painel de adesivos e etiquetas" width="250">
  <br>
  <sub>Adesivos, etiquetas e elementos gráficos.</sub>
</p>

Adesivos, etiquetas, formas e elementos desenhados podem complementar a composição. Esses itens ajudam a criar destaques, apontar informações ou adicionar personalidade ao conteúdo. Como os demais elementos do projeto, podem ser posicionados e ajustados dentro do fluxo de edição.

### Legendas e transcrição

<p align="center">
  <img src="docs/images/captions.png" alt="Ferramentas de legendas" width="250">
  <br>
  <sub>Legendas criadas no dispositivo, modelos e importação de legendas.</sub>
</p>

O StarFrame inclui ferramentas para inserir legendas manualmente, gerar legendas automaticamente a partir de fala, utilizar modelos e importar arquivos de legenda compatíveis. O processamento de fala é realizado por componentes executados no dispositivo, com os arquivos necessários obtidos quando a funcionalidade é utilizada. A precisão de uma transcrição pode variar conforme idioma, qualidade da gravação, ruído de fundo, velocidade da fala e características do modelo.

As legendas devem ser revisadas antes da exportação. Nomes próprios, termos técnicos, falas sobrepostas e gravações com ruído podem exigir correções manuais. O resultado automático é um ponto de partida para edição, não uma certificação de transcrição perfeita.

### Áudio e som

As ferramentas de áudio permitem adicionar sons, extrair áudio de mídia, gravar voz, controlar volume e fades, aplicar efeitos de voz e trabalhar com redução ou isolamento de ruído. Esses recursos ajudam a equilibrar música, fala, ambiente e efeitos sonoros. O resultado depende da qualidade do arquivo original, das condições de gravação e da combinação dos elementos utilizados.

### Ferramentas auxiliares

O aplicativo também reúne ferramentas de apoio para tarefas como AutoCut, retoque, ferramentas de foto, gravação, melhoria automática, criação de capas, remoção de fundo, ajuste de velocidade e operações relacionadas a áudio. Algumas ferramentas podem exigir processamento adicional ou download de modelos. Quando um recurso depende de arquivos externos, o aplicativo pode buscá-los sob demanda, em vez de incluir todos os modelos no pacote inicial.

## Exportação

<p align="center">
  <img src="docs/images/export.png" alt="Configurações de exportação" width="250">
  <br>
  <sub>Configurações de vídeo, GIF e imagem.</sub>
</p>

A exportação transforma a composição do projeto em um arquivo final que pode ser salvo na galeria ou compartilhado com outros aplicativos. As opções de vídeo incluem resoluções de 480p até 4K e taxas de quadros de 24 a 60 fps, além de controle de bitrate. Também há opções para gerar GIF ou imagem, conforme o tipo de conteúdo e o formato desejado.

A escolha de resolução, taxa de quadros e bitrate afeta o tamanho do arquivo, o tempo de processamento e a aparência final. Uma resolução maior pode preservar mais detalhes, mas também aumenta o custo de processamento e armazenamento. Um bitrate mais alto pode reduzir artefatos de compressão, mas produz arquivos maiores. A configuração adequada depende do material de origem, do destino do vídeo e das limitações do dispositivo.

Durante a exportação, o processamento pode continuar em segundo plano com indicação de progresso por notificação, quando suportado pelo sistema. O tempo necessário varia conforme duração, resolução, quantidade de camadas, efeitos, complexidade da composição e desempenho do aparelho.

## Privacidade e armazenamento

O StarFrame foi concebido em torno de projetos locais. A edição comum não exige uma conta de usuário e os projetos são armazenados no dispositivo. Isso dá à pessoa controle direto sobre seus arquivos, mas também significa que a preservação de cópias de segurança é responsabilidade de quem utiliza o aplicativo.

O aplicativo solicita permissões de mídia para permitir a seleção de vídeos, imagens e áudio. A permissão de microfone é utilizada para recursos de gravação de voz. O acesso à internet é necessário para operações específicas, como obter modelos de processamento quando uma ferramenta que depende deles é acionada. A presença dessa permissão não significa que todos os projetos sejam enviados automaticamente para um servidor.

Antes de conceder uma permissão, considere qual ferramenta está sendo utilizada e por que o acesso é necessário. Se uma permissão for negada, o Android pode apresentar seletores de sistema ou limitar a disponibilidade de determinadas operações. O comportamento também pode variar conforme a versão do Android.

Recomenda-se manter cópias dos vídeos, imagens e projetos importantes fora do dispositivo. Desinstalar um aplicativo, limpar seus dados ou perder o acesso ao armazenamento pode tornar arquivos locais indisponíveis. A documentação não deve ser interpretada como promessa de recuperação automática de projetos apagados ou de dados perdidos.

## Estado do desenvolvimento

O StarFrame está na versão 1.0.0 e seu conjunto de ferramentas evolui ao longo do tempo. A tabela abaixo resume o escopo funcional indicado nesta distribuição. A marcação de um recurso como disponível não elimina a possibilidade de limitações específicas, erros ou diferenças de desempenho entre dispositivos.

| Área | Estado nesta base |
|---|---|
| Projetos locais, criação, autosave, renomear, duplicar e excluir | Disponível |
| Linha do tempo, cortes, divisão, movimentação, seleção múltipla, desfazer e refazer | Disponível |
| Velocidade, curvas, congelamento, reversão e volume | Disponível |
| Camadas, sobreposições, opacidade, transformação e mesclagem | Disponível |
| Filtros, ajustes, efeitos e transições | Disponível |
| Texto, fontes, modelos, adesivos, formas e desenho | Disponível |
| Legendas manuais, automáticas, modelos e importação | Disponível |
| Efeitos sonoros, voz, extração e ferramentas de áudio | Disponível |
| Remoção de fundo com modelo obtido sob demanda | Disponível |
| Proporções, fundos, capas, AutoCut e colagem | Disponível |
| Exportação de vídeo, GIF e imagem | Disponível |
| Biblioteca de música, efeitos e modelos para download | Não iniciada nesta base |
| Contas, armazenamento em nuvem e recursos generativos online | Fora do escopo atual |

## Requisitos e compatibilidade

- Android 10 (API 29) ou superior.
- Espaço livre suficiente para mídia de origem, projetos, cache, modelos opcionais e arquivos exportados.
- O desempenho depende do processador, memória, GPU, armazenamento e resolução dos arquivos utilizados.
- A remoção de fundo e recursos de fala podem exigir downloads adicionais e espaço livre.
- A exportação em resoluções elevadas pode exigir mais memória e tempo de processamento.

Esses requisitos descrevem a base técnica do aplicativo, não uma garantia de que todos os recursos funcionarão com a mesma velocidade em qualquer aparelho. Dispositivos de entrada, arquivos com codecs incomuns, projetos longos e composições com muitas camadas podem apresentar maior tempo de resposta.

## Compilação

A compilação Android utiliza Gradle para coordenar a construção da interface Kotlin e do motor Rust, além de gerar as ligações necessárias entre as duas partes. O ambiente de desenvolvimento precisa ter as ferramentas Android e Rust instaladas, bem como os componentes nativos de mídia e processamento utilizados por esta base.

### Ferramentas necessárias

- Linux ou macOS; no Windows, utilizar WSL.
- Rustup e a versão Rust definida pelo arquivo `rust-toolchain.toml`.
- Target Rust `aarch64-linux-android`.
- `cargo-ndk` na versão indicada pelo projeto.
- Android SDK com API 37 e Android NDK 29.0.14206865.
- JDK 17 ou superior.
- CMake, Make, Clang, libclang-dev e curl.
- Espaço livre suficiente para dependências, ferramentas nativas, artefatos intermediários e bibliotecas compiladas.

### Preparação das dependências nativas

A partir do diretório `src`, com `ANDROID_HOME` apontando para o Android SDK, prepare as dependências móveis:

```bash
scripts/ffmpeg-mobile.sh aarch64-linux-android
scripts/sherpa-mobile.sh aarch64-linux-android
eval "$(scripts/mobile-env.sh aarch64-linux-android)"
```

Depois, entre no diretório Android do aplicativo e execute a tarefa de compilação:

```bash
cd crates/capcraft-android/android
./gradlew assembleRelease
```

A primeira compilação pode demorar porque ferramentas e dependências precisam ser preparadas. Compilações seguintes podem reutilizar parte dos artefatos locais. Os passos exatos devem ser conferidos com os scripts e arquivos de configuração presentes nesta versão do repositório.

### Identificador do aplicativo

O identificador Android desta distribuição é:

```text
com.dev.starframe
```

Esse identificador é utilizado pelo Android para reconhecer o pacote instalado. Alterar o identificador pode fazer com que o sistema trate a nova compilação como um aplicativo separado de outra distribuição que utilize um identificador diferente. Isso também afeta atualização, instalação lado a lado e localização dos dados privados do aplicativo.

## Estrutura do projeto

O repositório reúne o aplicativo Android, o código Rust, bibliotecas internas, recursos gráficos, fontes, modelos e documentação. A interface é implementada com Kotlin e Jetpack Compose. O processamento nativo é integrado por meio de bibliotecas Rust e das ligações geradas para comunicação entre a camada Android e o motor.

Os diretórios de crates agrupam responsabilidades técnicas distintas. Há componentes voltados a texto, efeitos, projeto, visão computacional, áudio, processamento e integração Android. Os recursos gráficos e fontes utilizados pela interface são mantidos junto ao código e acompanhados pelos respectivos avisos de licença. Essa organização permite que o aplicativo reúna bibliotecas de diferentes origens sem apagar a autoria ou os termos aplicáveis a cada componente.

## Relato de problemas e contribuições

Ao relatar um problema, inclua, sempre que possível:

1. A versão do StarFrame instalada.
2. O modelo do dispositivo e a versão do Android.
3. A operação que estava sendo realizada.
4. Uma sequência curta de passos para reproduzir o comportamento.
5. Se o problema acontece sempre ou apenas em determinadas condições.
6. Informações sobre o arquivo utilizado, sem compartilhar mídia privada ou dados pessoais.
7. Uma captura de tela ou registro técnico, quando isso ajudar a compreender o problema.

Sugestões também são úteis quando descrevem o objetivo pretendido e o contexto em que a ferramenta seria utilizada. Uma proposta pode ser avaliada considerando clareza de uso, impacto no desempenho, compatibilidade, manutenção e relação com a direção geral do projeto.

O StarFrame é mantido por um único criador; por isso, o tempo de resposta e a implementação de sugestões podem variar. O envio de uma sugestão não representa compromisso de implementação, prazo ou inclusão em uma versão específica.

## Sobre o criador

<p align="center">
  <img src="docs/images/creator.jpg" alt="Imagem de apresentação do criador do StarFrame" width="220">
  <br>
  <sub>Imagem de apresentação utilizada na seção Sobre do aplicativo.</sub>
</p>

O StarFrame foi criado por **Shark**, seu criador solo, que também conduz a direção, o desenvolvimento e a manutenção deste projeto independente. A imagem acima é utilizada como identificação visual na seção Sobre; ela não representa uma equipe, organização ou empresa.

## Créditos e licenças

O **StarFrame foi criado e é desenvolvido individualmente por Shark**. Shark é o único criador responsável pela identidade, direção, desenvolvimento, integração, personalização e manutenção do aplicativo. O projeto utiliza o **Concat** como base para partes do motor e reconhece expressamente essa origem. O crédito ao Concat e os avisos de copyright do código herdado são preservados; isso não altera a autoria do StarFrame nem transforma o Concat em responsável pelo desenvolvimento do aplicativo StarFrame. Os componentes e trechos derivados continuam sujeitos às respectivas licenças e avisos aplicáveis.

O StarFrame é um projeto independente que desenvolve sua própria identidade e evolução a partir dessa base. Os créditos não substituem as licenças: cada componente de terceiros continua sujeito aos termos aplicáveis, e os arquivos de licença e avisos distribuídos no repositório devem ser mantidos ao redistribuir o software.

O projeto é distribuído sob a **GNU Affero General Public License, versão 3 ou posterior (AGPL-3.0-or-later)**, observadas as licenças específicas dos componentes incorporados. Consulte `LICENSE`, `THIRD_PARTY_NOTICES.md`, `NOTICE.md` e os arquivos de licença junto aos recursos para obter os termos e atribuições completos.

O StarFrame não é afiliado, patrocinado, endossado ou oficialmente conectado à ByteDance ou ao CapCut. Referências a nomes de produtos de terceiros servem apenas para contexto e identificação.

## Aviso sobre a fase beta

Esta versão deve ser considerada uma versão de desenvolvimento. Faça cópias de segurança de projetos importantes, evite utilizar versões de teste como única ferramenta para trabalhos que não podem ser perdidos e verifique as notas de cada lançamento antes de atualizar. Alterações internas podem afetar compatibilidade, desempenho, organização dos dados ou comportamento de ferramentas específicas.

A documentação será atualizada conforme o projeto amadurecer. A intenção é que ela sirva como referência de funcionamento, instalação, desenvolvimento e atribuição de créditos, sem ocultar dependências ou prometer capacidades que ainda não estejam presentes.

---

<p align="center">
  <b>StarFrame</b><br>
  Projeto independente de edição para Android.
</p>
