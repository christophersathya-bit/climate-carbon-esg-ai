# Climate, Carbon Markets and ESG with AI

Code for the YouTube series "Climate change, carbon markets and ESG reporting (BRSR and global frameworks) with AI".
Every file repeats the worked examples of one lecture, so you can check the numbers yourself.

| Lecture | Topic | File |
|---|---|---|
| 1 | Weather Versus Long-Term Averages | `module_1/lecture_1_averages.py` |
| 2 | Greenhouse Gases Explained | `module_1/lecture_2_co2_equivalent.py` |
| 3 | Reading Temperature Records | `module_1/lecture_3_trend.py` |
| 4 | Floods, Heatwaves and Crop Loss | `module_1/lecture_4_risk.py` |
| 1-4 | All examples in MATLAB | `module_1/module_1_matlab.m` |

Python 3 is enough for lectures 1, 2 and 4. Lecture 3 also needs NumPy: `pip install numpy`.

## Data
`module_1/data/gistemp.csv` holds the annual global means of NASA GISTEMP v4 (base period 1951-1980), taken from
https://github.com/datasets/global-temp. Original source: https://data.giss.nasa.gov/gistemp/

Farm, house and village figures are invented teaching examples.
