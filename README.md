# Climate, Carbon Markets and ESG with AI

Python examples with practical numbers for climate, carbon markets and ESG reporting (BRSR and global frameworks).
Every file repeats the worked examples of one lecture, so you can check the numbers yourself.

| Lecture | Topic | File |
|---|---|---|
| 1 | Weather Versus Long-Term Averages | `module_1/lecture_1_averages.py` |
| 2 | Greenhouse Gases Explained | `module_1/lecture_2_co2_equivalent.py` |
| 3 | Reading Temperature Records | `module_1/lecture_3_trend.py` |
| 4 | Floods, Heatwaves and Crop Loss | `module_1/lecture_4_risk.py` |
| 1-4 | All examples in MATLAB | `module_1/module_1_matlab.m` |
| 5 | How Machines Learn | `module_2/lecture_5_train_and_test.py` |
| 6 | Prompting a Chatbot Well | `module_2/lecture_6_prompt_and_check.py` |
| 7 | First Python Model | `module_2/lecture_7_first_model.py` |
| 8 | Catching Hallucinations and Bias | `module_2/lecture_8_check_claims.py` |

Python 3 is enough for lectures 1, 2, 4, 6 and 8. Lectures 3, 5 and 7 also need NumPy: `pip install numpy`.

## Data
`module_1/data/gistemp.csv` holds the annual global means of NASA GISTEMP v4 (base period 1951-1980), taken from
https://github.com/datasets/global-temp. Original source: https://data.giss.nasa.gov/gistemp/

Farm, house, village, factory and office figures are invented teaching examples.
