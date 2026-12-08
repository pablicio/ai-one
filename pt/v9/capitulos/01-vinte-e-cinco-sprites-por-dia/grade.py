from capivara.sprites import carrega, grade, rgba

indices, classes, paleta = carrega()
x = rgba(indices[:64], paleta)
print(x.shape, x.dtype, x.min(), x.max())
print("pixel (0, 0) do sprite 18: ", x[18, :, 0, 0])
print("pixel (9, 20) do sprite 18:", x[18, :, 9, 20].round(3))
grade(x, "grade.png")
