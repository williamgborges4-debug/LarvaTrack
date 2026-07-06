# Explicação — 02_treino_vlab.ipynb

Treinamento do detector YOLOv11, executado no cluster VLAB@UFSC (GPU NVIDIA H100). A explicação segue a ordem das células do notebook.

## Sobre o uso de IAGen

Ferramenta utilizada: Claude (Anthropic).

A escolha das ferramentas e a interpretação dos resultados vieram do que estudei na disciplina, foi ali que aprendi o que é o YOLO, o que significam as métricas (mAP, precisão, recall), o que observar na matriz de confusão e nas curvas, e o papel de cada etapa do treinamento. O que solicitei à IA foi a escrita do código correspondente em Python e o auxílio na resolução de problemas práticos que surgiram no cluster, já que não domino a sintaxe da linguagem nem da biblioteca Ultralytics.

Os pedidos à IA, célula a célula, estão descritos abaixo junto com a explicação de cada uma.

---

## Célula 1 — Seleção da GPU

O que faz: consulta a memória livre de cada uma das GPUs do cluster e seleciona a que está mais desocupada.

Por quê: o VLAB é compartilhado entre vários usuários. Nas primeiras tentativas, o treino falhava por falta de memória porque a GPU padrão estava ocupada por outra pessoa. A solução foi verificar, antes de treinar, qual GPU tinha mais memória livre e usar essa.

IAGen: pedi um trecho que consultasse a memória livre das GPUs e escolhesse automaticamente a mais vazia, para contornar o problema de falta de memória no cluster compartilhado. A identificação do problema partiu do erro que estava ocorrendo comigo, onde o treinamento falhava durante o processo por falta de memória.

## Célula 2 — Configuração de caminhos

O que faz: define as pastas de trabalho.

IAGen: pedi para definir os caminhos base do projeto dentro da pasta persistente do VLAB.

## Célula 3 — Download do conjunto de dados

O que faz: baixa o conjunto anotado do Roboflow (versão 2) no formato YOLO e mostra quantas imagens ficaram em cada divisão (treino, validação e teste).

Por quê: o dataset foi anotado e versionado no Roboflow. A versão 2 é a que inclui os frames extras de larvas pequenas. Conferir a divisão treino/validação/teste é importante para garantir que o conjunto de validação tem exemplos suficientes (incluindo larvas pequenas), pois é nele que o desempenho é medido.

IAGen: o próprio Roboflow fornece o trecho de download. Pedi à IA para complementá-lo com a verificação da quantidade de imagens em cada divisão, para eu confirmar que a validação estava adequada.

## Célula 4 — Treinamento

**O que faz:** treina o YOLOv11s a partir dos pesos pré-treinados no COCO, com os parâmetros definidos.

**Por quê (decisões conceituais, da disciplina):**
- **Partir de pesos pré-treinados** (`yolo11s.pt`) em vez de treinar do zero — aproveita o que a rede já aprendeu em um conjunto grande de imagens, o que é vantajoso quando se tem poucos dados próprios.
- **`imgsz=1536` (resolução alta)** — as larvas são objetos pequenos na imagem; uma resolução maior preserva mais detalhes delas, ajudando na detecção.
- **`epochs=100` com `patience=30`** — 100 épocas como teto, mas com parada antecipada se o desempenho estabilizar, para não treinar à toa nem arriscar sobreajuste.
- **`seed=42`** — semente fixa, para que o treino seja reproduzível.
- **augmentation** (`scale`, `mosaic`, `copy_paste`, etc.) — variações artificiais nas imagens de treino que aumentam a diversidade e ajudam o modelo a generalizar.

**IAGen:** eu sabia quais parâmetros queria ajustar e por quê (resolução alta pelas larvas pequenas, semente fixa para reprodutibilidade, early stopping para eficiência), a partir do que vi na disciplina. Pedi à IA para montar a chamada de treinamento da biblioteca Ultralytics com esses parâmetros e ajustá-los ao longo dos testes.

## Célula 5 — Validação

**O que faz:** avalia o modelo treinado no conjunto de validação, gerando as métricas e as figuras.

**Por quê:** é aqui que se mede a qualidade do modelo. As métricas (mAP, precisão, recall) e as figuras (curvas de precisão-recall, F1, e a matriz de confusão) são o que permite julgar se o modelo está bom e onde ele erra. Interpretar esses resultados foi parte do que aprendi na disciplina.

**IAGen:** a validação é uma única chamada da biblioteca (`model.val()`); pedi à IA para incluí-la e imprimir as métricas principais de forma legível.

## Célula 6 — Salvar as figuras do treino

**O que faz:** copia as imagens geradas pelo treino e o arquivo de resultados para uma pasta separada e compacta em um zip.

**Por quê:** as figuras e o `results.csv` são usados no relatório. Reuni-los em uma pasta e zipar facilita baixar tudo de uma vez do VLAB para o computador.

**IAGen:** pedi um trecho que copiasse as figuras e o csv para uma pasta e gerasse um zip para download.

## Célula 7 — Liberar a GPU

**O que faz:** limpa a memória da GPU ao final.

**Por quê:** como o cluster é compartilhado, é boa prática liberar a memória e encerrar os kernels ao terminar, para não manter a GPU ocupada desnecessariamente.

**IAGen:** pedi o comando para liberar a memória da GPU ao final do trabalho.

---

## Observação sobre os experimentos

O modelo final apresentado aqui (YOLOv11s sobre o conjunto v2) foi o selecionado após uma série de experimentos comparativos, nos quais foram testadas outras configurações — uma variação de arquitetura com camada adicional para objetos pequenos (P2) e o conjunto de dados original (v1), além de um treino estendido para 150 épocas. Esses experimentos, cujos resultados constam no relatório, seguiram exatamente a mesma estrutura de código desta célula de treinamento, alterando apenas a versão do dataset, a arquitetura ou o número de épocas. Optou-se por manter neste notebook apenas o modelo final, para clareza.
