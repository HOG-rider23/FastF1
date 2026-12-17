from matplotlib import pyplot as plt

import fastf1
import fastf1.plotting

import os

from requests_cache import session

os.environ['F1_USERNAME'] = 'jernej.hribernik.01@gmail.com'
os.environ['F1_PASSWORD'] = 'NevemZakajRabmGeslo!123'

session = fastf1.get_session(2022, "Hungary", "R")
session.load()
laps = session.laps

drivers = session.drivers
print(drivers)

drivers = [session.get_driver(driver)["Abbreviation"]for driver in drivers]
print(drivers)

stints = laps[["Driver", "Stint", "Compound", "LapNumber"]]
stints = stints.groupby(["Driver", "Stint", "Compound"])
stints = stints.count().reset_index()
stints = stints.rename(columns={"LapNumber": "StintLenght"})
print(stints)

fig, ax = plt.subplots(figsize=(5,10))

for driver in drivers:
        driver_stints = stints.loc[stints["Driver"] == driver]

        previous_stint_end = 0
        for _idx, row in driver_stints.iterrows():
            compound_color = fastf1.plotting.get_compound_color(row["Compound"], session = session)

            plt.barh(
                y = driver,
                width = row["StintLenght"],
                left = previous_stint_end,
                color = compound_color,
                edgecolor = "black",
                fill = True
            )
            previous_stint_end += row["StintLenght"]

plt.title("2022 Hugarian Grand Prix Strategies")
plt.xlabel("Lap Number")
plt.grid(False)
ax.invert_yaxis()

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)

plt.tight_layout()
plt.show()