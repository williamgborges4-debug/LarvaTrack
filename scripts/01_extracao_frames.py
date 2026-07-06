import cv2
from pathlib import Path

# extrai frames dos videos pra montar o dataset de anotacao
# roda em duas partes: primeiro todos os videos (dataset inicial),
# depois so os que tem larva pequena, pra reforcar esse caso

Path("dataset/imagens").mkdir(parents=True, exist_ok=True)


def extrair(videos, n_frames, corta_inicio=4, corta_fim=2):
    total = 0
    for caminho in videos:
        cap = cv2.VideoCapture(str(caminho))
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        nome = f"{caminho.parent.name}_{caminho.stem}"

        # ignora o comeco (manuseio da camera) e o final do video
        ini = int(fps * corta_inicio)
        fim = n - int(fps * corta_fim)

        # pega n_frames espalhados nesse intervalo, pra nao pegar frames repetidos
        pos = [ini + int((fim - ini) * i / (n_frames - 1)) for i in range(n_frames)]

        for i, p in enumerate(pos):
            cap.set(cv2.CAP_PROP_POS_FRAMES, p)
            ok, frame = cap.read()
            if ok:
                cv2.imwrite(f"dataset/imagens/{nome}_f{i:02d}.jpg", frame)
                total += 1

        cap.release()
        print(f"  {nome}: {n_frames} frames")
    return total


# parte 1 - todos os videos, 8 frames cada
videos = sorted(Path("videos").glob("**/*.mp4"))
print(f"extraindo de {len(videos)} videos...")
t1 = extrair(videos, n_frames=8)

# parte 2 - so os videos com larva de instar pequeno (identificados na mao)
# esses receberam mais 6 frames pra reforcar o dataset, ja que o modelo
# errava mais nas larvas pequenas
com_larva_pequena = [
    "videos/50mls/A3.mp4",  "videos/50mls/A4.mp4",  "videos/50mls/A8.mp4",
    "videos/50mls/A9.mp4",  "videos/50mls/A10.mp4", "videos/50mls/A11.mp4",
    "videos/100mls/A4.mp4", "videos/100mls/A5.mp4", "videos/100mls/A6.mp4",
    "videos/100mls/A9.mp4", "videos/100mls/A12.mp4","videos/100mls/A13.mp4",
    "videos/100mls/A14.mp4",
    "videos/150mls/A1.mp4", "videos/150mls/A7.mp4", "videos/150mls/A9.mp4",
    "videos/150mls/A10.mp4",
]
videos_pq = [Path(v) for v in com_larva_pequena if Path(v).exists()]
print(f"\nreforcando {len(videos_pq)} videos com larva pequena...")
t2 = extrair(videos_pq, n_frames=6)

print(f"\ntotal: {t1 + t2} frames em dataset/imagens/")
