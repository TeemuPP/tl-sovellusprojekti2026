# Tietoliikenteen-sovellusprojekti 2026 
## Projektin tavoitteet ja lyhyt kuvaus
Tarkoituksena on suunnitella client nRF5340 laitteelle, mikä ottaa anturidataa talteen ja välittää tiedon Raspberrylle. Raspberryltä data tulee siirtää MySQL-tietokantaan koulun virtuaali Linux palvelimelle. Tietokannalle tehdään TCP-socket ja API, jotta dataan päästään käsiksi. Kerätty data sovelletaan koneoppimiseen esimerkiksi Random forest- ja Kmeans-algoritmille.
## Toteutus
<p align="center">
Projekti seuraa seuraavanlaista arkkitehtuuria: 
</p>

<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/arkkitehtuurikuva.png"</p>

Projektin toteutus lähtee liikkelle Nordic Semiconductorin valmiista koodista, mikä muokatataan lähettämään kiihtyvyysanturin mittausdataa Bluetoothin yli Raspberry Pi:lle, josta se edelleen ohjataan Linux-serveriin MySQL-tietokantaan. Linux-palvelimeen tehdään myös muokkauksia ja niistä löytyvät esimerkit omista kansiosta: mm. palomuuri, tcp-socket. Anturin mittaustietoja hyödennetään koneoppiseen Kmeans algoritmin kautta.
### Data, mittaus ja käsittely
<table>
  <tr>
    <td align="left">Ennen Kmeans opetusta:</td>
    <td align="left"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/kmean_before.png" width="450" height="450"></td>
    <td align="right">Kmeans opetuksen jälkeen:</td>
    <td align="right"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/kmeans_after.png" width="500" height="500"></td>
  </tr>
</table>
Nähdään että arvotut keskipisteet ovat hieman missä sattuu annetulla alueella ja opetuksen jälkeen ne hakeutuvat datapisteiden clustereiden<sub>(vaaleat pisteet)</sub> keskelle. Ensimmäinen K-means algoritmi tehdään pythonilla kuvitteellisella testidatalla ja siitä saadut keskipisteet siirretään mikrokontrollerin koodiin. K-means lisäksi tehdään mikrokontrolleriin confusion-matrix sekä Random Forest-luokittelija. Seuraavaksi kuva Kmeans confusion matriisista:
<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/confusion_matrix.png"</p>

Kuvaaja kertoo, että laite tunnistaa suunnan oikein.
Teemme myös suunnan tunnistuksen Random Forest -algoritmilla. Seuraavaksi Random Forest confusion matriisi, joka on opetettu mittausdatalla:
<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/confusion_matrix_rf.png"</p>

## Komponentit, ohjelmistot, keskeiset protokollat
  [nRF5340 DK](https://www.nordicsemi.com/Products/Development-hardware/nRF5340-DK) 
  
  [ADXL335(GY-61)](https://www.analog.com/media/en/technical-documentation/data-sheets/ADXL335.pdf)
  
  [RaspberryPi 3](https://www.raspberrypi.com/products/raspberry-pi-3-model-b/)
  
  [Visual Studio Code](https://code.visualstudio.com/) <sub>Koodikielet: C, Python</sub>
  
  [Bluetooth LE](https://www.bluetooth.com/bluetooth-le-primer/)

   **Ubuntu Linux**

## Tekijät
OAMK 2.v syksy, Tieto- ja viestintätekniikka:
 - Teemu Pitkäaho = [TeemuPP](https://github.com/TeemuPP/)
 - Eemeli Kangas = [EemeliKangas](https://github.com/EemeliKangas/)
