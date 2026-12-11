import argparse
import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

RAIZ = Path(__file__).parent
DATA = RAIZ / 'data'
SALIDA = RAIZ / 'resultados'
VIDEOS = ['ruta_1', 'ruta_2']

AZUL = (255, 0, 0)    # BGR: así escribe cv2.VideoWriter
ESCALA_VENTANA = 0.5  # tamaño de la ventana de visualización

# TODO (prototipo): parámetros de Canny, ROI y HoughLinesP.


def imshow(img, new_fig=True, title=None, color_img=False, blocking=False, colorbar=False, ticks=False):
    if new_fig:
        plt.figure()
    if color_img:
        plt.imshow(img)
    else:
        plt.imshow(img, cmap='gray')
    plt.title(title)
    if not ticks:
        plt.xticks([]), plt.yticks([])
    if colorbar:
        plt.colorbar()
    if new_fig:
        plt.show(block=blocking)


def procesar_frame(frame):
    # TODO: bordes -> ROI -> HoughLinesP -> líneas izquierda y derecha -> dibujo en azul.
    return frame


def procesar_video(nombre, mostrar=True):
    cap = cv2.VideoCapture(str(DATA / f'{nombre}.mp4'))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f'\n=== {nombre}: {width}x{height}, {fps} fps, {n_frames} frames')

    archivo_salida = SALIDA / f'{nombre}_carril.mp4'
    out = cv2.VideoWriter(str(archivo_salida), cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

    procesados = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        resultado = procesar_frame(frame)
        out.write(resultado)
        procesados += 1

        if mostrar:
            chico = cv2.resize(resultado, dsize=None, fx=ESCALA_VENTANA, fy=ESCALA_VENTANA)
            cv2.imshow(nombre, chico)
            if cv2.waitKey(25) & 0xFF == ord('q'):
                break

    cap.release()
    out.release()
    if mostrar:
        cv2.destroyAllWindows()
    print(f'> Frames procesados: {procesados}/{n_frames}')
    print(f'> Video guardado en {archivo_salida.relative_to(RAIZ)}')


def main(videos=VIDEOS, mostrar=True):
    SALIDA.mkdir(exist_ok=True)
    for nombre in videos:
        procesar_video(nombre, mostrar)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='TP3 PDI: detección de carril.')
    parser.add_argument('video', nargs='?', choices=VIDEOS, help='video a procesar (por defecto, ambos)')
    parser.add_argument('--sin-ventanas', action='store_true', help='no muestra ventanas, solo guarda los resultados')
    args = parser.parse_args()
    main([args.video] if args.video else VIDEOS, mostrar=not args.sin_ventanas)
