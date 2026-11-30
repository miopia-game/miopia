"""Reconstrói os atlas de Mimo, Nira e Véspera a partir das pinturas registradas."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops, ImageFilter

RAIZ = Path(__file__).resolve().parents[1]
FONTES = RAIZ / "docs/arte/fontes/npcs-quadros"
DESTINO = RAIZ / "assets/arte/moradores"


def preparar():
    registro = json.loads((FONTES / "registro.json").read_text())
    largura, altura = registro["celula"]
    medidas = {}
    DESTINO.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=DESTINO) as pasta:
        temp = Path(pasta)
        for nome, dados in registro["folhas"].items():
            pessoa, _ = nome.split("-")
            atlas = Image.new("RGBA", (4*largura, 4*altura))
            if len(dados["quadros"]) != 16:
                raise ValueError(f"{nome} precisa de 16 desenhos")
            with Image.open(FONTES / f"{nome}.png") as arte:
                for i, (x0,y0,x1,y1,x,y) in enumerate(dados["quadros"]):
                    desenho = arte.crop((x0,y0,x1,y1)).convert("RGBA")
                    # Remove a névoa residual no vazio da folha. O contorno conserva
                    # sua margem de antialias e os pigmentos internos da pintura.
                    alfa = desenho.getchannel("A")
                    silhueta = alfa.point(lambda v: 255 if v >= 145 else 0)
                    desenho.putalpha(ImageChops.multiply(alfa,silhueta.filter(ImageFilter.MaxFilter(3))))
                    tamanho = tuple(round(v*dados["escala"]) for v in desenho.size)
                    if min(x,y)<0 or x+tamanho[0]>largura or y+tamanho[1]>altura:
                        raise ValueError(f"{nome}/{i} fora da célula")
                    linha, coluna = divmod(i,4)
                    desenho = desenho.resize(tamanho,Image.Resampling.LANCZOS)
                    if dados.get("espelhar"):
                        desenho = desenho.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                        x = largura-x-tamanho[0]
                    atlas.paste(desenho,
                                (coluna*largura+x,linha*altura+y))
                    raio = max(largura/2-x, x+tamanho[0]-largura/2)
                    medidas[pessoa] = max(medidas.get(pessoa,0), raio)
            atlas.save(temp / f"{nome}.png")
        # A amplitude de todos os gestos define uma única escala para o retrato.
        (temp / "medidas.json").write_text(json.dumps(medidas, indent=2)+"\n")
        for arquivo in temp.iterdir():
            arquivo.replace(DESTINO / arquivo.name)


if __name__ == "__main__":
    preparar()
