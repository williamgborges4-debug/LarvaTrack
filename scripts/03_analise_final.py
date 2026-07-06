import cv2
import numpy as np
import pandas as pd
from pathlib import Path
from ultralytics import YOLO
import matplotlib.pyplot as plt

# aplica o modelo treinado nos videos, conta as larvas e compara
# com a contagem real (10 larvas por video)

MODELO = "best.pt"          # modelo final (padrao v2), baixado do VLAB
CONFIANCA = 0.30            # limiar de confianca das deteccoes
REAL = 10                  # cada video tinha 10 larvas

model = YOLO(MODELO)
print("modelo carregado:", model.names)


# ---------- contagem ----------
# roda o modelo em todo frame do video e conta quantas larvas aparecem.
# a contagem final do video e a MEDIANA de deteccoes por frame, que e
# robusta a variacoes: como a larva muda de forma ao se mover, o numero
# de deteccoes oscila um pouco de frame a frame, e a mediana ignora esses
# picos e vales, ficando no valor tipico. 
def contar(video_path):
    cap = cv2.VideoCapture(str(video_path))
    por_frame = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        r = model(frame, conf=CONFIANCA, verbose=False)[0]
        por_frame.append(len(r.boxes))
    cap.release()
    return int(np.median(por_frame))


videos = sorted(Path("videos").glob("**/*.mp4"))
print(f"analisando {len(videos)} videos...")

resultados = []
for caminho in videos:
    volume = caminho.parent.name
    amostra = caminho.stem
    n = contar(caminho)
    resultados.append({"amostra": amostra, "volume_ml": volume, "larvas": n})
    print(f"  {volume}/{amostra}: {n}")

df = pd.DataFrame(resultados)


# ---------- resumo por volume ----------
resumo = df.groupby("volume_ml")["larvas"].agg(
    n="count", media="mean", desvio="std", minimo="min", maximo="max"
).round(2)
# ordena por volume numerico (50, 100, 150) e nao alfabetico
resumo["o"] = resumo.index.str.replace("mls", "").astype(int)
resumo = resumo.sort_values("o").drop(columns="o")
print("\nresumo por volume:")
print(resumo)


# ---------- acuracia ----------
# compara a contagem do modelo com o valor real (10)
df["erro"] = df["larvas"] - REAL
df["erro_abs"] = df["erro"].abs()

mae = df["erro_abs"].mean()                        # erro absoluto medio
rmse = np.sqrt((df["erro"] ** 2).mean())
vies = df["erro"].mean()                           # tendencia a sub/superestimar
erro_perc = (mae / REAL) * 100
exato = (df["larvas"] == REAL).mean() * 100        # % de videos com contagem exata
ate_1 = (df["erro_abs"] <= 1).mean() * 100         # % dentro de +-1 larva

print("\nacuracia da contagem:")
print(f"  MAE:              {mae:.2f} larvas")
print(f"  RMSE:             {rmse:.2f} larvas")
print(f"  vies:             {vies:+.2f} larvas")
print(f"  erro percentual:  {erro_perc:.1f}%")
print(f"  contagem exata:   {exato:.1f}% dos videos")
print(f"  dentro de +-1:    {ate_1:.1f}% dos videos")

df.to_csv("acuracia_completa.csv", index=False)
resumo.to_csv("resumo_por_volume.csv")


# ---------- grafico: dispersao detectado vs real ----------
fig, ax = plt.subplots(figsize=(7, 6))
cores = {"50mls": "#4C72B0", "100mls": "#DD8452", "150mls": "#55A868"}
for vol, cor in cores.items():
    sub = df[df["volume_ml"] == vol]
    jitter = np.random.uniform(-0.15, 0.15, len(sub))   # espalha os pontos pra nao sobrepor
    ax.scatter([REAL] * len(sub) + jitter, sub["larvas"],
               label=vol, color=cor, alpha=0.7, s=80, edgecolors="white")

ax.plot([8, 12], [8, 12], "k--", alpha=0.5, label="contagem ideal")
ax.set_xlabel("contagem real")
ax.set_ylabel("contagem do modelo")
ax.set_title("contagem automatica vs real")
ax.set_xlim(9, 11)
ax.set_ylim(8, 12)
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("dispersao_acuracia.png", dpi=150, bbox_inches="tight")
plt.show()


# ---------- grafico: boxplot por volume ----------
fig, ax = plt.subplots(figsize=(8, 5))
volumes = sorted(df["volume_ml"].unique(), key=lambda x: int(x.replace("mls", "")))
dados = [df[df["volume_ml"] == v]["larvas"].values for v in volumes]
bp = ax.boxplot(dados, labels=volumes, patch_artist=True)
for p in bp["boxes"]:
    p.set_facecolor("#4C72B0")
    p.set_alpha(0.7)
ax.set_xlabel("volume")
ax.set_ylabel("larvas detectadas")
ax.set_title("distribuicao da contagem por volume")
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("boxplot_contagem.png", dpi=150, bbox_inches="tight")
plt.show()

print("\nconcluido")
