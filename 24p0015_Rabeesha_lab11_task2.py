import numpy as np

image = np.random.randint(0,256,(10,10))
print("Image:\n",image)

brightest = np.max(image)
darkest = np.min(image)

print("\nBrightest pixel: \n",brightest)
print("\nDarkest pixel:\n ",darkest)

normalized = np.interp(image, (darkest, brightest), (0, 1))
print("\nNormalized:\n",normalized)

reshaped = normalized.reshape(5,20)
print("\nReshaped Image (5x20):\n",reshaped)

broadcasted = image+20
print("\nBroadcasted:\n",broadcasted)

below_255 = broadcasted<255
print("\nBelow 255:\n",below_255)

brightened = np.clip(image, 0, 255)
print("\nBrightened Image (+20, clipped at 255):\n", brightened)
