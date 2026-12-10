# Tietoliikenteen-sovellusprojekti 2026 
## Projektin tavoitteet ja lyhyt kuvaus
Projektissa tehtävänä oli mitata kiihtyvyysanturidataa, lähettää dataa langattomasti ja selvittää laitteen orientaatio hyödyntäen kahta eri koneoppimisalgoritmia. 
  
## Järjestelmäarkkitehtuuri
<p align="center"> 
</p>

<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/arkkitehtuurikuva.png"</p>

## Komponentit, ohjelmistot, keskeiset protokollat

- **Kehitysalustat:** Nordic nRF5340 DK
- **Kiihtyvyysanturi:** GY-61 ADXL335
- **Palvelin:** Ubuntu Linux
- **Tietokanta:** MySQL
- **Datan vastaanotto:** Raspberry PI
- **Ohjelmointikielet:** C, Python
- **IDE:** Visual Studio Code
- **Tiedonsiirto:** Bluetooth Low Energy (BLE)
- **Verkkoprotokollat:** TCP/IP, HTTP
- **Versionhallinta:** GitHub

## Järjestelmän toimintaperiaate
### 1. Datan mittaaminen

Dataa mitataan nRF5340 DK -kehitysalustalla, johon on liitetty kolmiakselinen ADXL335-kiihtyvyysanturi. 

<td align="left"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/nrf5340_sensori.jpeg" width="450" height="450"></td>
Mittauksia kerätään 100 kpl kuudesta eri suunnasta:

| Suunta | Asento | Mittauksia |
|---|---|---:|
| 0 | X ylös | 100 | 
| 1 | X alas | 100 |
| 2 | Y ylös | 100 |
| 3 | Y alas | 100 |
| 4 | Z ylös | 100 |
| 5 | Z alas | 100 |
| **Yhteensä** | | **600** |

### 2. Mittausdatan siirtäminen

Mittausdata siirretään langattomasti Bluetooth Low Energy -yhteydellä Raspberry PI:lle, jossa data vastaanotetaan Python-sovelluksella.

### 3. Tietokanta ja verkkoliikenne

Raspberry PI välittää vastaanotetun datan TCP-yhteyden kautta Linux-palvelimella sijaitsevaan MySQL-tietokantaan. Tietokantaan tallennettu data haetaan HTTP-pyynnöllä ja tallennetaan CSV-tiedostoon jatkokäsittelyä varten.

### 4. K-means -algoritmi

K-Means on koneoppimisalgoritmi, jonka avulla mittausdata jaetaan kuuteen eri klusteriin. Algoritmin toimintaperiaate:
1. Arvotaan kuusi satunnaista keskipistettä.
2. Lasketaan mittauspisteiden etäisyys keskipisteisiin.
3. Liitetään jokainen mittaus lähimpään keskipisteeseen.
4. Päivitetään keskipisteitä klustereiden keskiarvojen perusteella.
5. Prosessia toistetaan, kunnes keskipisteet eivät enää liiku.

<table>
  <tr>
    <td align="left">Ennen Kmeans opetusta:</td>
    <td align="left"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/kmean_before.png" width="450" height="450"></td>
    <td align="right">Kmeans opetuksen jälkeen:</td>
    <td align="right"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/kmeans_after.png" width="500" height="500"></td>
  </tr>
</table>

Opetetut keskipisteet tallennetaan keskipisteet.h -tiedostoon, joka viedään erilliseen C-kieliseen ohjelmaan sekoitusmatriisin (Confusion Matrix) tulostusta varten. Tulostunut sekoitusmatriisi luetaan tietokoneen sarjaportin kautta erillisellä Python-sovelluksella, joka piirtää lopputuloksena allaolevan sekoitusmatriisin.

<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/confusion_matrix.png"</p>

### 5. Random Forest -algoritmi

Random Forest on koneoppimisalgoritmi, joka muodostuu useista päätöspuista. Projektissa toteutettiin Pythonilla kymmenestä päätöspuusta koostuva satunnaismetsä. Opetuksen tuloksena syntyy random_forest_model.h, jota käytetään jälleen edellä mainitun prosessin mukaisesti sekoitusmatriisin piirtämiseen.

600:sta mittauksesta 420 kpl käytetään opetusdataan ja 180 kpl testidataan. Mittausdata jaetaan siten, että jokaisesta suunnasta käytetään 70% opetusdataan ja 30% testidataan.

<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kuvat/confusion_matrix_rf.png"</p>

### 6. Tulokset

Sekoitusmatriiseista nähdään, että molemmat algoritmit saavuttivat 100% luokittelutarkkuuden. 

## Tekijät
OAMK 2.v syksy, Tieto- ja viestintätekniikka:
 - Teemu Pitkäaho = [TeemuPP](https://github.com/TeemuPP/)
 - Eemeli Kangas = [EemeliKangas](https://github.com/EemeliKangas/)
