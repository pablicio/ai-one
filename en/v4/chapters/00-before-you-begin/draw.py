from mnist import load

images, labels = load("train")
print(f"{len(images):,} images; the first is {labels[0]}")
SHADES = " .:-=+*#%@"            # from paper to the darkest ink
for row in images[0]:
    text = "".join(SHADES[int(v) * 10 // 256] for v in row)
    if text.strip():          # skip the blank rows
        print(text.rstrip())
