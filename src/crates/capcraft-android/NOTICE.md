# StarFrame para Android — créditos e avisos

O **StarFrame foi criado e é desenvolvido individualmente por Shark**, seu único criador e responsável pela direção, implementação, identidade e manutenção do aplicativo.

O StarFrame utiliza partes do motor do **Concat** como base técnica. O projeto Concat recebe o devido crédito por essa base. Os avisos de copyright do código herdado, incluindo a atribuição aos autores e contribuidores do Concat, são preservados nos arquivos correspondentes; o StarFrame não reivindica autoria sobre esse código original.

O StarFrame é software livre: você pode redistribuí-lo e/ou modificá-lo nos termos da GNU Affero General Public License, versão 3 ou (a seu critério) qualquer versão posterior, conforme publicada pela Free Software Foundation (`LICENSE`). Os componentes de terceiros continuam sujeitos às suas próprias licenças e atribuições. Os avisos técnicos do motor estão em `THIRD_PARTY_NOTICES.md`.

O StarFrame não é afiliado, endossado ou conectado à ByteDance ou ao CapCut.

## Componentes do aplicativo Android

| Componente | Licença | Utilização |
|---|---|---|
| Lucide icons (Lucide Contributors, partes de Cole Bemis / Feather) | ISC (`LICENSE-lucide.txt`) | Ícones do aplicativo em formato vetorial |
| Material Symbols (Google) | Apache-2.0 (`LICENSE-material-symbols.txt`) | Alguns ícones do aplicativo em formato vetorial |
| Glifo de câmera dos Material icons (Google) | Apache-2.0 (`LICENSE-material-symbols.txt`) | Ícone do aplicativo, redesenhado com o corpo vazado |
| Kotlin standard library e coroutines (JetBrains) | Apache-2.0 | Código do aplicativo |
| AndroidX, Jetpack Compose e Material 3 (Google) | Apache-2.0 | Interface do aplicativo |
| JNA (Java Native Access) | Apache-2.0 | Comunicação Kotlin com o motor |
| UniFFI (Mozilla) | MPL-2.0 | Bindings Kotlin do motor |
| `gif` e `png` crates (image-rs contributors) | MIT OR Apache-2.0 | Escrita de GIFs e imagens estáticas de quadros |
| sherpa-onnx (Xiaomi Corporation, k2-fsa) | Apache-2.0 | Execução do modelo de melhoria de voz Isolate |

Modelos baixados no primeiro uso (reconhecimento de fala, vozes, remoção de fundo e melhoria de imagem) seguem as licenças descritas em `THIRD_PARTY_NOTICES.md`. A função Isolate voice baixa GTCRN (Xiaobin Rong e contribuidores, MIT), conforme convertido e publicado pelo projeto sherpa-onnx.
