"""Make the (fake) Titanic data used in the Machine Learning I exercise (tu19_MachineLearning_HW).

Each of the 891 made-up passengers gets an SES score (1-100) and a fare (5-45).
Survivors (342 of them, as on the real passenger list) are drawn from distributions
with higher SES and fare than non-survivors, but the two groups overlap, so a
k-nearest-neighbors classifier does well
without being perfect, and there are mistakes to discuss.

Run from the repository root:  python Other/make_titanicMachLearn.py
"""
import numpy as np
import pandas as pd

SEED = 2027
N, N_SURVIVED = 891, 342
SES_GAP, FARE_GAP = 30, 10   # distance between the two groups' means
SES_SD, FARE_SD = 20, 8      # spread within each group

rng = np.random.default_rng(SEED)
survived = np.r_[np.zeros(N - N_SURVIVED, int), np.ones(N_SURVIVED, int)]
ses = np.where(survived == 1,
               rng.normal(50 + SES_GAP / 2, SES_SD, N),
               rng.normal(50 - SES_GAP / 2, SES_SD, N))
fare = np.where(survived == 1,
                rng.normal(25 + FARE_GAP / 2, FARE_SD, N),
                rng.normal(25 - FARE_GAP / 2, FARE_SD, N))

df = pd.DataFrame({
    "SES": np.clip(np.round(ses), 1, 100).astype(int),
    "Fare": np.clip(np.round(fare), 5, 45).astype(int),
    "Survived": survived,
})
df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)  # shuffle the rows
df.to_csv("tutorials/data/titanicMachLearn.csv", index=False)
print(df.groupby("Survived").describe().T)
