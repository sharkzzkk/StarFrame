# StarFrame 1.0.1

## Novidades e correções

- Melhorada a reprodução da prévia durante a edição. O prefetch de frames agora é sequencial, evitando concorrência entre trabalhos de frames consecutivos.
- O playback solicita proxies de vídeo para reduzir o custo de decodificação em tempo real. O app continua usando a mídia original como fallback quando o proxy ainda não está disponível.
- A conversão dos pixels da prévia para `Bitmap` foi transferida para o dispatcher de preview, evitando esse trabalho no contexto principal da interface.
- Atualizada a identidade visual e as referências de marca exibidas pelo aplicativo para StarFrame.

## Observação

A reprodução depende do desempenho do dispositivo, da resolução dos vídeos e da complexidade do projeto. Esta versão melhora o caminho de preview, mas não promete uma taxa fixa de quadros em todos os aparelhos.
