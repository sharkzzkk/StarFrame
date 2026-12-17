# StarFrame 1.0.2

## Melhorias na prévia

- Substituído o anel de bitmaps de reprodução por um pool limitado que controla a propriedade dos bitmaps e evita reutilizá-los enquanto estão em decodificação, na fila, em exibição ou no intervalo de aposentadoria de dois vsyncs.
- Limitada a fila de frames prontos a dois itens para reduzir latência e consumo de memória.
- Corrigido o tratamento de look-ahead para preservar o primeiro frame futuro quando também há um frame devido aguardando.
- Movida a alocação do pool de bitmaps para fora da thread de interface e adicionados diagnósticos de FPS exibido, frames ignorados e tempos das solicitações nativas/cópias de bitmap no Logcat (`StarFrame`).
- Ajustado o dimensionamento de proxies móveis para priorizar um lado curto de pelo menos 540 px quando a fonte permite; alterada a chave do perfil de cache para não reutilizar silenciosamente proxies maiores antigos.
- Expandido `scripts/test_preview_performance.py` para testar os dois tamanhos de prévia Android e, opcionalmente, um proxy existente.

## Validação e limitações

O relatório `PREVIEW_PERFORMANCE_REPORT.md` documenta os testes de decode/scale executados neste ambiente e suas limitações. A compilação Android Gradle completa, os testes Rust e a reprodução em dispositivo Android não foram verificados no ambiente de preparação; o desempenho real varia por dispositivo e projeto.
