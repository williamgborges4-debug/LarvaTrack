# Explicação — 03_analise_final.py

Este script aplica o modelo treinado aos vídeos, conta as larvas em cada um e compara o resultado com a contagem manual de referência (10 larvas por vídeo). Produz as métricas de acurácia e os gráficos usados no relatório.

## Sobre o uso de IAGen

Ferramenta utilizada: **Claude (Anthropic)**.

As decisões deste script — como estimar a contagem a partir das detecções, quais métricas usar para avaliar a acurácia e como apresentar os resultados — partiram do que trabalhei na disciplina e da análise do comportamento do modelo. O que solicitei à IA foi a escrita do código correspondente em Python (bibliotecas OpenCV, Ultralytics, pandas e matplotlib), que não domino na sintaxe.

Um ponto importante deste script foi a definição de **como contar as larvas de um vídeo**, e vale detalhar o raciocínio, porque envolveu várias tentativas:

- A primeira ideia foi usar rastreamento (seguir cada larva ao longo do vídeo e contar os indivíduos). Testei o algoritmo ByteTrack, mas ele superestimava muito a contagem: como as larvas são pequenas, visualmente idênticas entre si e se movem de forma irregular, o rastreador perdia e recriava identidades constantemente. Descartei essa abordagem.
- A partir de diagnósticos (medindo quantas detecções havia por frame e quanto elas variavam), concluí que não era necessário rastrear: bastava usar uma medida estatística robusta do número de detecções por frame. A **mediana** das detecções por frame se mostrou a escolha certa, porque ignora as oscilações momentâneas — que ocorrem porque a larva muda de forma ao nadar, fazendo o número de detecções subir e descer de frame a frame.

Em cada uma dessas etapas, o raciocínio sobre o problema (por que o rastreamento falhava, por que a mediana resolveria) foi meu; à IA cabia escrever o código de cada tentativa e os diagnósticos que me ajudaram a decidir.

## Explicação do código

**Contagem por mediana (`contar`):** o modelo é aplicado a cada frame do vídeo e conta-se o número de larvas detectadas em cada um. A contagem final do vídeo é a mediana desses valores. A escolha da mediana (e não da média) é proposital: a média seria puxada por frames atípicos (momentos em que duas larvas se sobrepõem e são contadas como uma, ou em que uma larva esticada gera detecção dupla), enquanto a mediana reflete o valor típico, mais estável.

**Limiar de confiança (`CONFIANCA = 0.30`):** só são contadas as detecções acima desse valor de confiança. O valor foi escolhido com base na curva de F1 do modelo, que indica o limiar de melhor equilíbrio entre precisão e recall.

**Resumo por volume:** as contagens são agrupadas pelos três volumes de amostra (50, 100 e 150 mL), calculando média, desvio-padrão, mínimo e máximo de cada grupo. Isso permite verificar se o desempenho é consistente entre os diferentes volumes.

**Métricas de acurácia:** como cada vídeo tinha exatamente 10 larvas, a comparação é direta. Foram calculadas:
- **MAE (erro absoluto médio):** média de quantas larvas de diferença houve por vídeo.
- **RMSE:** penaliza mais os erros grandes.
- **Viés:** indica se o modelo tende a contar a mais ou a menos.
- **Erro percentual e taxa de acerto exato / dentro de ±1 larva:** formas complementares de expressar a acurácia.

**Gráficos:** um gráfico de dispersão (contagem do modelo vs. contagem real, com uma linha de referência para o acerto perfeito) e um boxplot da distribuição das contagens por volume. Foi aplicado um pequeno deslocamento aleatório horizontal (jitter) no gráfico de dispersão para que pontos com os mesmos valores não fiquem exatamente sobrepostos e possam ser vistos.

## Saída

- `acuracia_completa.csv` — contagem e erro de cada vídeo.
- `resumo_por_volume.csv` — estatísticas por volume.
- `dispersao_acuracia.png` e `boxplot_contagem.png` — gráficos.
