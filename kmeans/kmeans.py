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



### 3. Lasketaan mittausdatan etäisyydet keskipisteisiin
def laskeEtaisyydet(p1, p2):
    etaisyys = np.sqrt((p1[0] - p2[0])**2 +(p1[1] - p2[1])**2 +(p1[2] - p2[2])**2)
    return etaisyys

################# 3. Funktion testaus:  ###############
#p1 = np.array([1500, 1500, 1500])
#p2 = np.array([1800, 1500, 1500])

#etaisyys = laskeEtaisyydet(p1, p2)

#print("\nEtaisyys p1-p2:", etaisyys)
#######################################################

def laskeVoittajat(data, keskipisteet):
    numberOfRows = 600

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

#######################################################

def paivitaKeskipisteet(keskipisteet, centerPointCumulativeSum):

    uudetKeskipisteet = np.zeros((6, 3))

    for i in range(6):

        count = centerPointCumulativeSum[i, 3] # voittaneiden pisteiden lukumaara

        if count > 0: 
            uudetKeskipisteet[i, 0] = centerPointCumulativeSum[i, 0] / count
            uudetKeskipisteet[i, 1] = centerPointCumulativeSum[i, 1] / count
            uudetKeskipisteet[i, 2] = centerPointCumulativeSum[i, 2] / count

        else: # arvotaan uusi keskipiste, jos yhtaan mittauspistetta ei voitettu
            uudetKeskipisteet[i] = arvoKeskipisteet(1, 1000, 2000)[0]

    return uudetKeskipisteet


def opetus(testiData, keskipisteet):
    maxKierrokset = 100

    for kierros in range(maxKierrokset):

        centerPointCumulativeSum = laskeVoittajat(testiData, keskipisteet)

        uudetKeskipisteet = paivitaKeskipisteet(keskipisteet, centerPointCumulativeSum)

        muutos = np.linalg.norm(uudetKeskipisteet - keskipisteet, axis=1)

        maxMuutos = np.max(muutos)

        print("\nKierros ",kierros+1," Suurin muutos: ",maxMuutos)

        keskipisteet = uudetKeskipisteet

        if maxMuutos < 0.01:
            print("Kaydyt kierrokset: ",kierros+1)
            break

    else:
        print("maxKierrokset saavutettu")

    return keskipisteet

####################################

def jarjestaKeskipisteet(keskipisteet):

    jarjestetyt = np.zeros((6,3))

    jarjestetyt[0] = keskipisteet[np.argmax(keskipisteet[:, 0])] # haetaan keskipisteistä rivi, missä suurin x
    jarjestetyt[1] = keskipisteet[np.argmin(keskipisteet[:, 0])] # .. pienin x

    jarjestetyt[2] = keskipisteet[np.argmax(keskipisteet[:, 1])]
    jarjestetyt[3] = keskipisteet[np.argmin(keskipisteet[:, 1])]

    jarjestetyt[4] = keskipisteet[np.argmax(keskipisteet[:, 2])]
    jarjestetyt[5] = keskipisteet[np.argmin(keskipisteet[:, 2])]

    return jarjestetyt

def tallennaTiedostoon(keskipisteet):
    
    with open("keskipisteet.h", "w") as tiedosto:
        tiedosto.write("static const float keskipisteet[6][3] = {\n")

        for i in range(6):
            tiedosto.write(f"    {{{keskipisteet[i,0]}, {keskipisteet[i,1]}, {keskipisteet[i,2]}}},\n")

        tiedosto.write("};\n")

    print("\nKeskipisteet tallennettu keskipisteet.h tiedostoon")
        

## 2.
keskipisteet = arvoKeskipisteet(6,1000,2000)
print("\nArvotut keskipisteet:")
print(keskipisteet)

keskipisteet = opetus(testiData, keskipisteet)
print("\nUudet keskipisteet:")
print(keskipisteet)

keskipisteet = jarjestaKeskipisteet(keskipisteet)
print("\nJarjestetyt keskipisteet:")
print(keskipisteet)

tallennus = tallennaTiedostoon(keskipisteet)

# Piirretään 3D-kuvaaja
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

suunnat = ["X alas", "X ylös", "Y alas", "Y ylös", "Z alas", "Z ylös"]
varit = ["red", "blue", "green", "orange", "purple", "cyan"]


for i in range(6):
    data = testiData[i*100:(i+1)*100, :]

    # Kaikki mittauspisteet
    ax.scatter(data[:, 0], data[:, 1], data[:, 2],
               color=varit[i], alpha=0.3, s=10)

    # Keskipisteet
    ax.scatter(keskipisteet[i, 0],
               keskipisteet[i, 1],
               keskipisteet[i, 2],
               color="black", s=50,marker='X',label=f"Keskipiste{i}")

# Akselien nimet
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title("Mittauspisteet ja niiden keskipisteet")
ax.legend()

plt.show()



