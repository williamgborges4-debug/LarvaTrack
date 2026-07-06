# Explicação — 01_extracao_frames.py

## O que o script faz

Este script extrai quadros (frames) dos vídeos de ensaio para montar o conjunto de imagens que foi anotado no Roboflow e usado para treinar o detector.

Ele roda em duas partes:

Parte 1: extrai 8 frames de cada vídeo, formando o conjunto inicial (v1).
Parte 2: extrai 6 frames adicionais apenas dos vídeos que contêm larvas de ínstar inicial (as menores), reforçando o conjunto nesse caso específico (expansão para v2).

Essa divisão reflete o que aconteceu no projeto, o conjunto inicial foi treinado primeiro, e depois ao analisar onde o modelo mais errava percebi que os erros se concentravam nas larvas pequenas. Por isso voltei aos vídeos e extraí mais frames desses casos para aprimorar o treinamento.

## Sobre o uso de IAGen

Ferramenta utilizada: Claude (Anthropic)

A IA foi usada na escrita do código em Python. As decisões sobre o que o script deveria fazer partiram do que vi na disciplina, o que solicitei à IA foi o código funcional, já que não domino a sintaxe do Python e da biblioteca OpenCV.

Os pedidos feitos à IA foram no seguinte sentido:

- Escrever um script que percorresse os vídeos e extraísse um número fixo de frames de cada um, distribuídos ao longo do vídeo e não em sequência, porque frames consecutivos são quase idênticos e não acrescentariam variedade ao conjunto de anotação. Também pedi para descartar os primeiros e últimos segundos já que esses trechos costumam ter movimento de manuseio da câmera e podem não resultar em imagens úteis. 
- Depois de identificar, a partir da análise dos falsos negativos (Histograma com essa informação esta no relatório), que o modelo errava mais nas larvas pequenas, pedi para adaptar o script de forma a extrair frames adicionais apenas dos vídeos com ínstar inicial, reforçando esse caso no conjunto. A lista desses vídeos foi levantada por mim, a partir da inspeção do material.

Em todos os casos, o que a IA forneceu foi o código correspondente ao comportamento que eu descrevia; a definição do critério de extração, a escolha de reforçar as larvas pequenas e a identificação de quais vídeos as continham foram feitas com base no que estudei no curso e na leitura dos resultados.

## Explicação técnica

Ignorar os primeiros 4 segundos e os últimos 2: o começo dos vídeos costuma ter movimento de manuseio (ajuste do recipiente e da câmera), e o final também. Descartar esses trechos evita frames com ruído que não representam bem a cena de contagem.

Distribuir os frames em vez de pegar consecutivos: frames seguidos de um vídeo são praticamente idênticos. Anotá-los seria trabalho repetido sem ganho. Espalhar os frames ao longo do vídeo garante que cada um capture um momento diferente, com as larvas em posições distintas.

Pular direto para o frame desejado (`cap.set(cv2.CAP_PROP_POS_FRAMES, ...)`): em vez de ler o vídeo inteiro o código salta direto para a posição do frame que interessa (Depois de descartar os segundos iniciais e finais os frames restantes são espaçados igualmente e assimo frame é recortado).

Menos frames na parte 2 (6) que na parte 1 (8): a segunda extração era um reforço, não uma nova coleta completa. Com 17 vídeos e 6 frames cada, chega-se a cerca de 100 imagens novas, o suficiente para reforçar as larvas pequenas.

