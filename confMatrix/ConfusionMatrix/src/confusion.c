#include <zephyr/kernel.h>
#include <math.h>
#include "confusion.h"
#include "adc.h"
#include "keskipisteet.h"
#include "random_forest_model.h"

/* 
  K-means algorithm should provide 6 center points with
  3 values x,y,z. Let's test measurement system with known
  center points. I.e. x,y,z are supposed to have only values
  1 = down and 2 = up
  
  CP matrix is thus the 6 center points got from K-means algoritm
  teaching process. This should actually come from include file like
  #include "KmeansCenterPoints.h"
  
  And measurements matrix is just fake matrix for testing purpose
  actual measurements are taken from ADC when accelerator is connected.
*/ 

/*float CP[6][3]={
	                     {1,0,0},
						 {2,0,0},
						 {0,1,0},
						 {0,2,0},
						 {0,0,1},
						 {0,0,2}
};*/

int measurements[6][3]={
	                     {1,0,0},
						 {2,0,0},
						 {0,1,0},
						 {0,2,0},
						 {0,0,1},
						 {0,0,2}
};

/*int measurements[6][3]={
	                     {1800,1500,1500},
						 {1200,1500,1500},
						 {1500,1800,1500},
						 {1500,1200,1500},
						 {1500,1500,1800},
						 {1500,1500,1200}
};*/

int CM[6][6]= {0};
int CM_RF[6][6] = {0};    // Random Forest



void printConfusionMatrix(void)
{
   // K-means confusion matrix
   printk("CM_START\n");

   for (int i = 0; i < 6; i++)
   {
      printk("%d,%d,%d,%d,%d,%d\n",
             CM[i][0], CM[i][1], CM[i][2],
             CM[i][3], CM[i][4], CM[i][5]);
   }

   printk("CM_END\n");

   // Random Forest confusion matrix
   printk("CM_RF_START\n");

   for (int i = 0; i < 6; i++)
   {
      printk("%d,%d,%d,%d,%d,%d\n",
             CM_RF[i][0], CM_RF[i][1], CM_RF[i][2],
             CM_RF[i][3], CM_RF[i][4], CM_RF[i][5]);
   }

   printk("CM_RF_END\n");
}

void makeHundredFakeClassifications(void)
{
   /*******************************************
   Jos ja toivottavasti kun teet toteutuksen paloissa eli varmistat ensin,
   että etäisyyden laskenta 6 keskipisteeseen toimii ja osaat valita 6 etäisyydestä
   voittajaksi sen lyhyimmän etäisyyden, niin silloin voit käyttää tätä aliohjelmaa
   varmistaaksesi, että etäisuuden laskenta ja luokittelu toimii varmasti tunnetulla
   itse keksimälläsi sensoridatalla ja itse keksimilläsi keskipisteillä.
   *******************************************/
   printk("Make your own implementation for this function if you need this\n");
}

void makeOneClassificationAndUpdateConfusionMatrix(int direction)
{
   if (direction < 0 || direction > 5)
   {
      printk("Valitse suunta: \n");
      return;
   }

   printk("Suoritetaan 100 mittausta suunnasta %d\n", direction);

   for (int i = 0; i < 100; i++)
   {
      // Luetaan kiihtyvyysanturin arvot
      struct Measurement m = readADCValue();

      // K-means-luokittelu
      int voittavaPiste =
         calculateDistanceToAllCentrePointsAndSelectWinner(
            m.x, m.y, m.z
         );

      // Random Forest -luokittelu
      double xyz[3] = {m.x, m.y, m.z};

      int voittavaRF = rf_predict(xyz);

      // Päivitetään K-means confusion matrix
      CM[direction][voittavaPiste]++;

      // Päivitetään Random Forest confusion matrix
      CM_RF[direction][voittavaRF]++;

      // Tulostetaan molempien algoritmien tulokset
      printk("Mittaus %d: X = %d, Y = %d, Z = %d, "
             "SUUNTA = %d, K-MEANS = %d, RF = %d\n",
             i + 1, m.x, m.y, m.z,
             direction, voittavaPiste, voittavaRF);

      k_sleep(K_MSEC(10));
   }

   printk("\n100 mittausta suoritettu.\n");
}

int calculateDistanceToAllCentrePointsAndSelectWinner(int x,int y,int z)
{
   /***************************************
   Tämän aliohjelma ottaa yhden kiihtyvyysanturin mittauksen x,y,z,
   laskee etäisyyden kaikkiin 6 K-means keskipisteisiin ja valitsee
   sen keskipisteen, jonka etäisyys mittaustulokseen on lyhyin.
   ***************************************/

   float lyhinMatka = 3000;
   int voittavaPiste = 0;

   for (int i = 0; i < 6; i++)
   {
     //np.sqrt((p1[0] - p2[0])**2 +(p1[1] - p2[1])**2 +(p1[2] - p2[2])**2)

      float matka = sqrtf(
         (x - CP[i][0]) * (x - CP[i][0]) + (y - CP[i][1]) * (y - CP[i][1]) + (z - CP[i][2]) * (z - CP[i][2]));
   
      if (matka < lyhinMatka)
      {
         lyhinMatka = matka;
         voittavaPiste = i;
      }
   }
   
   return voittavaPiste;
}

void resetConfusionMatrix(void)
{
   for (int i = 0; i < 6; i++)
   {
      for (int j = 0; j < 6; j++)
      {
         CM[i][j] = 0;
         CM_RF[i][j] = 0;
      }
   }
}

