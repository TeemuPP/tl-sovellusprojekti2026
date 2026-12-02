import numpy as np
import matplotlib.pyplot as plt

testiData = np.zeros((600,3))

testiData[0:100,:]   = np.array([1800,1500,1500]) # X alas ja onnistuu, koska broadcasting
testiData[100:200,:] = np.array([1200,1500,1500]) # X ylos
testiData[200:300,:] = np.array([1500,1800,1500]) # Y alas
testiData[300:400,:] = np.array([1500,1200,1500]) # Y ylos
testiData[400:500,:] = np.array([1500,1500,1800]) # Z alas 
testiData[500:600,:] = np.array([1500,1500,1200]) # Z ylos

# vähän kohinaa tarpeen mukaan
testiData += 20*np.random.randn(600,3)
print("\ntestiData:")
print(testiData)

# Lasketaan kuuden mittausryhmän keskipisteet

## 2. Arvotaan keskipisteet
def arvoKeskipisteet(maara, min, max):
    return min + (max - min) * np.random.rand(maara, 3)

## 2.
keskipisteet = arvoKeskipisteet(6,1000,2000)
print("\nArvotut keskipisteet:")
print(keskipisteet)
#keskipisteet = np.zeros((6, 3))

#keskipiste = arvoKeskipisteet(1, 1000, 2000)
#print("Arvottu keskipiste:\n",keskipiste)

########################################################
### 3. Lasketaan mittausdatan etäisyydet keskipisteisiin
def laskeEtaisyydet(p1, p2):
    etaisyys = np.sqrt((p1[0] - p2[0])**2 +(p1[1] - p2[1])**2 +(p1[2] - p2[2])**2)
    return etaisyys

### 3. Funktion testaus:
#p1 = np.array([1500, 1500, 1500])
#p2 = np.array([1800, 1500, 1500])

#etaisyys = laskeEtaisyydet(p1, p2)

#print("\nEtaisyys p1-p2:", etaisyys)
#######################################################

def laskeVoittajat(data, keskipisteet):
    numberOfRows = data.shape[0] # -> shape = (600,3) -> 600 rivia

    distances = np.zeros(6)                      # keskipisteiden etaisyydet
    centerPointCumulativeSum = np.zeros((6,4))   # summat X, Y, Z, count
    
    for i in range(numberOfRows):   # kaikki mittauspisteet
        for j in range(6):
            distances[j] = laskeEtaisyydet(data[i], keskipisteet[j]) # lasketaan etaisyydet keskipisteisiin

        voittaja = np.argmin(distances) # haetaan pienin indeksi

        # lisätään mittauspisteen X,Y,Z voittajan summiin
        centerPointCumulativeSum[voittaja, 0] += data[i, 0]
        centerPointCumulativeSum[voittaja, 1] += data[i, 1]
        centerPointCumulativeSum[voittaja, 2] += data[i, 2]

        centerPointCumulativeSum[voittaja, 3] += 1  # kasvatetaan voittajan pisteiden lukumaaraa
        

    return centerPointCumulativeSum

centerPointCumulativeSum = laskeVoittajat(testiData, keskipisteet)

print("\nKumulatiiviset summat:")
print(centerPointCumulativeSum)

print("\nVoitettujen pisteiden lmk yht:")
print(np.sum(centerPointCumulativeSum[:,3]))




#######################################################

def paivitaKeskipisteet(keskipisteet, centerPointCumulativeSum):

    for i in range(6):

        count = centerPointCumulativeSum[i, 3]

        if count > 0:
            keskipisteet[i, 0] = centerPointCumulativeSum[i, 0] / count
            keskipisteet[i, 1] = centerPointCumulativeSum[i, 1] / count
            keskipisteet[i, 2] = centerPointCumulativeSum[i, 2] / count

    return keskipisteet

keskipisteet = paivitaKeskipisteet(keskipisteet, centerPointCumulativeSum)


''' Eemelin vedos
def mittaa_pisteet(keskipisteet, mittaus_data):
    matkat = [] #tyhjä taulukko
    
    for p in mittaus_data:
        pisteenmatkat=[]
        for kp in keskipisteet:
            matka = np.linalg.norm(p-kp)
            pisteenmatkat.append(matka)
        matkat.append(pisteenmatkat)
    return matkat

matkat = mittaa_pisteet(keskipisteet, testiData)
print(matkat)
'''

#for i in range(6):
#   keskipisteet[i] = np.mean(testiData[i*100:(i+1)*100, :], axis=0)



# Piirretään 3D-kuvaaja
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

suunnat = ["X alas", "X ylös", "Y alas", "Y ylös", "Z alas", "Z ylös"]
varit = ["red", "blue", "green", "orange", "purple", "cyan"]

# Tulostetaan keskipisteet
print("\nPaivitetyt keskipisteet:")
for i in range(6):
    print(f"{suunnat[i]}: {keskipisteet[i]}")

for i in range(6):
    data = testiData[i*100:(i+1)*100, :]

    # Kaikki mittauspisteet
    ax.scatter(data[:, 0], data[:, 1], data[:, 2],
               color=varit[i], alpha=1, s=10)

    # Keskipisteet
    ax.scatter(keskipisteet[i, 0],
               keskipisteet[i, 1],
               keskipisteet[i, 2],
               color=varit[i], s=50,marker='X',label=suunnat[i])

# Akselien nimet
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title("Mittauspisteet ja niiden keskipisteet")
ax.legend()

plt.show()



