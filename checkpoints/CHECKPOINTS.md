# Checkpoints da Rede Neural — LarvaTrack

## Modelo final

O modelo final do projeto é um YOLOv11s (biblioteca Ultralytics), treinado sobre o conjunto de dados v2 (377 imagens anotadas).

Arquivo: `best.pt`
Localização: [inserir link — GitHub `checkpoints/best.pt` ou link externo]
Tamanho: ~19 MB
Arquitetura: YOLOv11s (detector padrão, sem cabeça P2)
Classe: única: `larva`

## Hiperparâmetros de treinamento

Parâmetro | Valor |

Modelo base | yolo11s.pt (pré-treinado em COCO) |
Épocas | 100 |
Resolução de imagem (imgsz) | 1536 |
Batch size | 16 |
Otimizador | AdamW (automático) |
Learning rate | cosseno (cos_lr=True) |
Patience (early stopping) | 30 |
Seed | 42 |
box | 9.0 |
scale (augmentation) | 0.9 |
copy_paste | 0.3 |
close_mosaic | 15 |

## Ambiente de treinamento

Infraestrutura: cluster VLAB@UFSC (NVIDIA DGX H100)
GPU: 1× NVIDIA H100 80GB
Biblioteca: Ultralytics 8.3.33
Framework: PyTorch 2.5.1 (CUDA 12.4)

## Desempenho do modelo final

Avaliado no conjunto de validação da v2 (79 imagens, 780 instâncias):

Métrica | Valor |

mAP@0.5 | 0,764 |
mAP@0.5:0.95 | 0,309 |
Precisão | 0,779 |
Recall | 0,679 |

Desempenho na tarefa final de contagem (34 vídeos, referência de 10 larvas/vídeo):

Métrica | Valor |

Acurácia (erro percentual) | 97,4% |
Erro absoluto médio (MAE) | 0,26 larva |
Vídeos dentro de ±1 larva | 100% |

## Outros modelos treinados (experimentos)

Durante o desenvolvimento, foram treinados quatro modelos, comparando arquitetura (padrão vs. P2) e versão do dataset (v1 vs. v2). A tabela comparativa completa (todos validados no mesmo conjunto) está em `resultados/csv/comparacao_final.csv`. O modelo Padrão v2 foi selecionado como final por apresentar o melhor equilíbrio de métricas na avaliação.

## Como carregar o modelo

```python
from ultralytics import YOLO
model = YOLO("best.pt")
resultado = model("caminho/para/imagem_ou_video.mp4", conf=0.30)
```
