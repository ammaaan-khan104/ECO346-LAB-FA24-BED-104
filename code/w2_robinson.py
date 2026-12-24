# ECO346 Lab Exam, Q13 - world change W2: Robinson beside Equal Earth
# FA24-BED-104
# Needs: pip install geopandas pandas matplotlib
# Run from the main folder of the repository:  python code/w2_robinson.py

import os
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
os.makedirs("figures", exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"

GRAY = "#c9c9c9"
ORANGES = ["#feedde", "#fdbe85", "#fd8d3c", "#d94701", "#7f2704"]
BREAKS = [0, 1, 5, 10, 20, 40.01]                       # same classes as Assignment 3
LABELS = ["0 to 1", "1 to 5", "5 to 10", "10 to 20", "20 to 40"]
EQUAL_EARTH, ROBINSON, MERCATOR = "EPSG:8857", "ESRI:54030", "EPSG:3857"
KEY = "ISO_A3_EH"                                       # best key in Assignment 3

# ---------------------------------------------------------------- data, as in Assignment 3
world = gpd.read_file(BASE + "geo/world_ne110.gpkg")
solar = pd.read_csv(BASE + "external/owid_energy_solar.csv")
countries = pd.read_csv(BASE + "countries.csv")

s23 = solar[(solar["year"] == 2023) & solar["solar_share_elec"].notna() & solar["iso_code"].notna()]
s23 = s23[~s23["iso_code"].str.startswith("OWID_")]
m = world.merge(s23[["iso_code", "solar_share_elec"]], left_on=KEY, right_on="iso_code", how="left")
m = m[m["ADMIN"] != "Antarctica"]
print("Map units with a 2023 value:", m["solar_share_elec"].notna().sum())

# ---------------------------------------------------------------- each continent's share of area
table = pd.DataFrame({name: m.to_crs(crs).area.groupby(m["CONTINENT"]).sum()
                      for name, crs in [("Web Mercator", MERCATOR), ("Robinson", ROBINSON),
                                        ("Equal Earth", EQUAL_EARTH)]})
table = 100 * table / table.sum()
print("\nShare of total area, Antarctica excluded (%)\n", table.round(1))

# ---------------------------------------------------------------- focus country's area ratio
k = ((104 - 1) % 217) + 1
focus = countries.iloc[k - 1]
has_unit = (m[KEY] == focus["iso3"]).any()
use = focus["iso3"] if has_unit else "PAK"              # Pakistan if there is no map unit
print("\nFocus country:", k, focus["country"], "| map unit:", bool(has_unit), "| ratio computed for:", use)


def ratio(iso):
    one = m[m[KEY] == iso]
    return one.to_crs(ROBINSON).area.iloc[0] / one.to_crs(EQUAL_EARTH).area.iloc[0]


print("Robinson area / Equal Earth area:", round(ratio(use), 2))
for iso in ["COD", "NOR"]:                              # near the equator, near the pole
    print("  for comparison", iso, round(ratio(iso), 2))

# ---------------------------------------------------------------- the two maps
fig, axs = plt.subplots(1, 2, figsize=(14, 5))
norm = BoundaryNorm(BREAKS, len(ORANGES))
for ax, crs, name in [(axs[0], ROBINSON, "Robinson (ESRI:54030)"),
                      (axs[1], EQUAL_EARTH, "Equal Earth (EPSG:8857)")]:
    g = m.to_crs(crs)
    g.plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.3)
    g[g["solar_share_elec"].notna()].plot(ax=ax, column="solar_share_elec", cmap=ListedColormap(ORANGES),
                                          norm=norm, edgecolor="#8a8a8a", linewidth=0.25)
    ax.set_title("Projection: " + name, fontsize=11)
    ax.set_xlim(-17.6e6, 17.6e6)                        # same scale in both panels
    ax.set_ylim(-7.0e6, 8.8e6)
    ax.set_axis_off()
fig.suptitle("Solar share of electricity generation, 2023, in two projections",
             fontsize=14, fontweight="bold", x=0.02, ha="left")
fig.text(0.02, 0.89, "Source: Our World in Data energy dataset. Antarctica left out.", fontsize=9.5, color="#444444")
h = [Patch(facecolor=c, edgecolor="#8a8a8a", linewidth=0.5, label=l) for c, l in zip(ORANGES, LABELS)]
h.append(Patch(facecolor=GRAY, label="No data"))
fig.legend(handles=h, title="% of electricity", loc="lower center", ncol=6, frameon=False, fontsize=9, title_fontsize=9)
fig.subplots_adjust(left=0.02, right=0.98, top=0.82, bottom=0.12, wspace=0.03)
fig.savefig("figures/q13_robinson_vs_equal_earth.svg", bbox_inches="tight")
