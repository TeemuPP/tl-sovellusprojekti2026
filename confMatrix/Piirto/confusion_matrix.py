import serial
import numpy as np
import matplotlib.pyplot as plt

ser = serial.Serial("COM8", 115200)

matrix = []
reading = False

print("Odotetaan confusion matrixia...")

while True:
    line = ser.readline().decode("utf-8").strip()

    if line == "CM_START":
        matrix = []
        reading = True

    elif line == "CM_END" and reading:
        reading = False

        CM = np.array(matrix)

        print("Vastaanotettu confusion matrix:")
        print(CM)

        break

    elif reading:
        row = [int(value) for value in line.split(",")]
        matrix.append(row)

ser.close()

directions = ["X ylös", "X alas", "Y ylös",
              "Y alas", "Z ylös", "Z alas"]

plt.imshow(CM, cmap="Blues")

plt.colorbar()

plt.xticks(range(6), directions, rotation=45)
plt.yticks(range(6), directions)

plt.xlabel("Tunnistettu suunta")
plt.ylabel("Todellinen suunta")
plt.title("Confusion matrix")

for i in range(6):
    for j in range(6):
        plt.text(j, i, CM[i][j], ha="center", va="center",
                 color="white" if CM[i][j] > CM.max() / 2 else "black")

plt.tight_layout()
plt.show()