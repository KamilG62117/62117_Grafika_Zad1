import cv2
import matplotlib.pyplot

obraz = cv2.imread("obraz.jpg")
obraz_rgb = cv2.cvtColor(obraz, cv2.COLOR_BGR2RGB)

matplotlib.pyplot.figure(figsize=(8, 8))
matplotlib.pyplot.title("Oryginalny obraz")
matplotlib.pyplot.imshow(obraz_rgb)
matplotlib.pyplot.show()

obraz2 = cv2.rotate(
    cv2.cvtColor(
        cv2.resize(obraz_rgb, (obraz_rgb.shape[1] // 2, obraz_rgb.shape[0] // 2)), 
        cv2.COLOR_RGB2GRAY
    ), 
    cv2.ROTATE_90_CLOCKWISE
)

matplotlib.pyplot.figure(figsize=(8, 8))
matplotlib.pyplot.title("Obraz wynikowy")
matplotlib.pyplot.imshow(obraz2, cmap="gray")
matplotlib.pyplot.show()

matplotlib.pyplot.figure(figsize=(8, 8))
matplotlib.pyplot.title("Obraz wynikowy z macierzą pikseli")
matplotlib.pyplot.imshow(obraz2, cmap="gray")

x, y = obraz2.shape
for i in range(x):
    for j in range(y):
        color = "white" if obraz2[i, j] < 180 else "black"
        matplotlib.pyplot.text(j, i, str(obraz2[i, j]), ha='center', va='center', color=color, fontsize=8)
matplotlib.pyplot.show()