import seaborn as sns
from matplotlib import pyplot as plt

import fastf1
import fastf1.plotting
import os

os.environ['F1_USERNAME'] = 'jernej.hribernik.01@gmail.com'
os.environ['F1_PASSWORD'] = 'NevemZakajRabmGeslo!123'

fastf1.plotting.setup_mpl(mpl_timedelta_support=False, color_scheme="fastf1")

race = fastf1.get_session(2024, 1, "R")
race.load()
laps = race.laps.pick_quicklaps()

transfromed_laps = laps.copy()
transfromed_laps.loc[:, "LapTime (s)"] = laps["LapTime"].dt.total_seconds()

team_order = (
    transfromed_laps[["Team", "LapTime (s)"]]
    .groupby("Team")
    .median()["LapTime (s)"]
    .sort_values()
    .index
)
print(team_order)

team_palette = {team: fastf1.plotting.get_team_color(team, session= race)
                for team in team_order}

fig, ax = plt.subplots(figsize=(15, 10))
sns.boxplot(
    data=transfromed_laps,
    x="Team",
    y="LapTime (s)",
    hue = "Team",
    order = team_order,
    palette=team_palette,
    whiskerprops= {"color": "white"},
    boxprops= {"edgecolor": "white"},
    medianprops= {"color": "grey"},
    capprops= {"color": "white"},
)
plt.title("2023 British Grand Prix")
plt.grid(visible=False)

ax.set(xlabel=None)
plt.tight_layout()
plt.show()
