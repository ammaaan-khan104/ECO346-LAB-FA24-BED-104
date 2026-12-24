# ECO346 Lab Exam: Robinson projection and seven classes

**Registration number:** FA24-BED-104 (Section A)
**Focus country:** row 104, Kiribati (no map unit, so Pakistan is used for the area ratio)
**Focus district:** row 104, Harnai
**World change:** W2, because 104 is even
**District change:** D2, because 104 mod 3 = 2
**Language:** Python. Run `python code/w2_robinson.py` and `python code/d2_seven_classes.py` from this folder. All data is read from the course repository.

## Q12. Predictions, written before running the code

**W2:** Africa's share will fall slightly below 22.2% and Europe's will rise above 17.1%, but far less than in Mercator. Robinson is a compromise projection: it enlarges high latitudes moderately. Pakistan's ratio will be slightly below 1.

**D2:** The two extra breaks will split the long upper tail and the crowded low group. Harnai's 10.0% will not change, but I expect its class to move from 2 to 3, because the lower classes become narrower.

## Q13. World change W2: Robinson

Share of total area, Antarctica excluded (%):

| Continent | Web Mercator | Robinson | Equal Earth |
|---|---|---|---|
| **Africa** | 10.2 | **19.2** | 22.2 |
| Asia | 14.4 | 21.9 | 23.1 |
| **Europe** | 31.1 | **20.7** | 17.1 |
| North America | 34.6 | 20.9 | 18.1 |
| Oceania | 3.3 | 5.7 | 6.3 |
| South America | 6.4 | 11.5 | 13.2 |

Pakistan's area in Robinson / its area in Equal Earth: **0.91**

![Robinson and Equal Earth](figures/q13_robinson_vs_equal_earth.svg)

**Result against prediction.** My directions were right: Africa fell from 22.2% to 19.2%, Europe rose from 17.1% to 20.7%, and Pakistan's ratio is 0.91. I underestimated the size. Africa lost 3 points, so Europe now looks larger than Africa, although it is really smaller. Robinson is a compromise projection. It shrinks places near the equator and enlarges places near the poles, less than Mercator does. The idea is projection distortion: a choropleth needs an equal-area projection, because readers notice colored area as well as color.

## Q14. District change D2: seven classes

Break values, top of each class (%). The lowest district is 0.7.

| Scheme | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Five classes | 7.5 | 14.8 | 23.0 | 32.0 | 58.8 | | |
| **Seven classes** | **4.7** | **10.4** | **16.9** | **23.9** | **32.0** | **41.1** | **58.8** |
| Districts (seven) | 18 | 37 | 30 | 25 | 11 | 3 | 2 |

Harnai: 10.0%, class 2 of 5 and **class 2 of 7**.

![Five and seven classes](figures/q14_five_vs_seven_classes.svg)

**Result against prediction.** I was right that both ends would split: the top class of five districts became three (32.0 to 41.1) and two (Barkhan and Awaran). I was wrong about Harnai. It stayed in class 2, because its 10.0% is just under the 10.4 break. That is luck: 5 of its 53 scored households are food insecure, and one more would move the share by about 2 points, into class 3. The idea is classification: the number of classes changes the map, not the data. Seven reds are also harder to tell apart.
