
import serial
import numpy as np
import matplotlib.pyplot as plt

ser = serial.Serial("COM8", 115200)

matrix = []
reading = None

CM = None
CM_RF = None

print("Odotetaan confusion matrixeja...")

# =======================================
# 1. VASTAANOTETAAN MATRIISIT
# =======================================

while True:
    line = ser.readline().decode("utf-8").strip()

    if line == "CM_START":
        matrix = []
        reading = "KMEANS"

    elif line == "CM_END" and reading == "KMEANS":
        CM = np.array(matrix)
        reading = None

        print("Vastaanotettu K-means confusion matrix:")
        print(CM)

    elif line == "CM_RF_START":
        matrix = []
        reading = "RF"

    elif line == "CM_RF_END" and reading == "RF":
        CM_RF = np.array(matrix)
        reading = None

        print("Vastaanotettu Random Forest confusion matrix:")
        print(CM_RF)

    elif reading is not None:
        row = [int(value) for value in line.split(",")]
        matrix.append(row)

    if CM is not None and CM_RF is not None:
        break

ser.close()

# Tarkistetaan matriisien koko
if CM.shape != (6, 6) or CM_RF.shape != (6, 6):
    raise ValueError("Vastaanotetun matriisin koko on virheellinen.")

# =======================================
# 2. LASKETAAN LUOKITTELUTARKKUUDET
# =======================================

accuracy_kmeans = (
    np.trace(CM) / np.sum(CM) * 100
    if np.sum(CM) > 0 else 0
)

accuracy_rf = (
    np.trace(CM_RF) / np.sum(CM_RF) * 100
    if np.sum(CM_RF) > 0 else 0
)

print(f"K-means tarkkuus: {accuracy_kmeans:.2f} %")
print(f"Random Forest tarkkuus: {accuracy_rf:.2f} %")

directions = ["X ylös", "X alas", "Y ylös",
              "Y alas", "Z ylös", "Z alas"]

# Yhteinen väriasteikko molemmille kuvaajille
max_value = max(CM.max(), CM_RF.max(), 1)

# =======================================
# 3. KUVAJAN PIIRTOFUNKTIO
# =======================================

def plotConfusionMatrix(ax, matrix, title, cmap, accuracy):

    image = ax.imshow(
        matrix,
        cmap=cmap,
        vmin=0,
        vmax=max_value
    )

    fig.colorbar(image, ax=ax)

    ax.set_xticks(range(6))
    ax.set_yticks(range(6))

    ax.set_xticklabels(directions, rotation=45)
    ax.set_yticklabels(directions)

    ax.set_xlabel("Tunnistettu suunta")
    ax.set_ylabel("Todellinen suunta")

    ax.set_title(f"{title}")

    for i in range(6):
        for j in range(6):
            ax.text(
                j, i, matrix[i][j],
                ha="center",
                va="center",
                color="white"
                if matrix[i][j] > max_value / 2
                else "black"
            )

# =======================================
# 4. PIIRRETÄÄN MOLEMMAT MATRIISIT
# =======================================
# =======================================
# 4. PIIRRETÄÄN RANDOM FOREST -MATRIISI
# =======================================

fig, ax = plt.subplots(figsize=(7, 6))

plotConfusionMatrix(
    ax,
    CM_RF,
    "Random Forest",
    "Greens",
    accuracy_rf
)

plt.tight_layout()
plt.show()

'''
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

plotConfusionMatrix(
    axes[0],
    CM,
    "K-means",
    "Blues",
    accuracy_kmeans
)

plotConfusionMatrix(
    axes[1],
    CM_RF,
    "Random Forest",
    "Greens",
    accuracy_rf
)


plt.tight_layout()
plt.show()
'''