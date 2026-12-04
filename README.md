# Tietoliikenteen-sovellusprojekti 2026 
## Projektin tavoitteet ja lyhyt kuvaus
Tarkoituksena on suunnitella client nRF5340 laitteelle, mikä ottaa anturidataa talteen ja välittää tiedon Raspberrylle. Raspberryltä data tulee siirtää tietokantaan koulun virtuaali Linux palvelimelle. Tietokannalle tehdään TCP-socket ja API, jotta dataan päässään käsiksi. Kerätty data sovelletaan koneoppimiseen.
## Toteutus
<p align="center">
Projekti seuraa seuraavanlaista arkkitehtuuria: 
</p>

<p align="center"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/arkkitehtuurikuva.png"</p>

Projektin toteutus lähti liikkelle Nordic Semiconductorin valmiista koodista, mikä muokattiin lähettämään kiihtyvyysanturin mittausdataa Bluetoothin yli Raspberry Pi:lle, josta se edelleen ohjattiin Linux-serveriin MySQL-tietokantaan. Linux-palvelimeen tehtiin myös muokkauksia ja niistä löytyvät esimerkit omista kansiosta: mm. palomuuri, tcp-socket. Anturin mittaustietoja hyödennettiin koneoppiseen Kmeans algoritmin kautta:

<table>
  <tr>
    <td align="left">Ennen Kmeans opetusta:</td>
    <td align="left"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kmean_before.png" width="450" height="450"></td>
    <td align="right">Kmeans opetuksen jälkeen:</td>
    <td align="right"><img src="https://github.com/TeemuPP/tl-sovellusprojekti2026/blob/main/kmeans_after.png" width="500" height="500"></td>
  </tr>
</table>
Nähdään että arvotut keskipisteet ovat hieman missä sattuu annetulla alueella ja opetuksen jälkeen ne hakeutuvat datapisteiden clustereiden<sub>(vaaleat pisteet)</sub> keskelle. Ensimmäinen K-means algoritmi tehtiin pythonilla kuvitteellisella testidatalla ja siitä saadut keskipisteet siirrettiin mikrokontrollerin koodiin. K-means lisäksi tehtiin mikrokontrolleriin confusion-matrix sekä random forest luokittelija.

## Tekijät
 - Teemu Pitkäaho = [TeemuPP](https://github.com/TeemuPP/)
 - Eemeli Kangas = [EemeliKangas](https://github.com/EemeliKangas/)
