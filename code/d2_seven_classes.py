# ECO346 Lab Exam, Q14 - district change D2: seven Fisher-Jenks classes beside five
# FA24-BED-104
# Needs: pip install geopandas pandas matplotlib mapclassify
# Run from the main folder of the repository:  python code/d2_seven_classes.py

import os
import pandas as pd
import geopandas as gpd
import mapclassify
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
os.makedirs("figures", exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["hatch.linewidth"] = 0.7

GRAY = "#c9c9c9"                                        # not surveyed
REDS = {5: ["#fee5d9", "#fcae91", "#fb6a4a", "#cb181d", "#67000d"],
        7: ["#fee5d9", "#fcbba1", "#fc9272", "#fb6a4a", "#ef3b2c", "#b5131b", "#67000d"]}
LAEA = "+proj=laea +lat_0=30 +lon_0=69.5 +datum=WGS84 +units=m"

# ---------------------------------------------------------------- weighted shares, as in Assignment 4
dist_map = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg")
hh = pd.read_csv(BASE + "pslm_hh_subset.csv", usecols=["dist_code", "hhweight", "fies_raw"])
codes = pd.read_csv(BASE + "geo/pslm2019_district_codes.csv")
focus = codes.iloc[((104 - 1) % 126)]                   # row 104, counting from 0

valid = hh[hh["fies_raw"].notna()].copy()
valid["w_insecure"] = (valid["fies_raw"] >= 4) * valid["hhweight"]
g = valid.groupby("dist_code")
res = pd.DataFrame({"share": 100 * g["w_insecure"].sum() / g["hhweight"].sum()})
res["n_hh"] = hh.groupby("dist_code").size()            # all households in the file
m = dist_map.merge(res, left_on="dist_code", right_index=True, how="left").to_crs(LAEA)
small = m["n_hh"] < 50
v = m["share"].dropna()

# ---------------------------------------------------------------- five and seven classes
fj = {n: mapclassify.FisherJenks(v, k=n) for n in (5, 7)}
for n, c in fj.items():
    m.loc[v.index, f"class_{n}"] = c.yb + 1
    print(n, "classes | top of each class:", c.bins.round(1), "| districts:", c.counts)
f = m[m["dist_code"] == focus["dist_code"]].iloc[0]
print("Lowest share:", round(v.min(), 1))
print("Focus district:", f["district"], "| share", round(f["share"], 2), "| households", int(f["n_hh"]),
      "| class of 5:", int(f["class_5"]), "| class of 7:", int(f["class_7"]))
print("Not surveyed:", list(m.loc[m["share"].isna(), "district"]))
print("Fewer than 50 households:", list(m.loc[small, "district"]))
print("Top classes of 7:\n", m[m["class_7"] >= 6].sort_values("share")[["district", "share", "n_hh", "class_5", "class_7"]].round(1).to_string(index=False))
print("Districts by class of 5 (rows) and of 7 (columns):\n", pd.crosstab(m["class_5"], m["class_7"]))

# ---------------------------------------------------------------- the two maps
fig, axs = plt.subplots(1, 2, figsize=(14, 7.8))
for ax, n in zip(axs, (5, 7)):
    m.plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.4)
    for c in range(1, n + 1):
        m[m[f"class_{n}"] == c].plot(ax=ax, color=REDS[n][c - 1], edgecolor="white", linewidth=0.4)
    m[small].plot(ax=ax, facecolor="none", edgecolor="black", hatch="////", linewidth=1.0)
    ax.set_title(f"Fisher-Jenks, {n} classes", fontsize=12)
    ax.set_axis_off()
    top = fj[n].bins
    low = [v.min()] + list(top[:-1])
    h = [Patch(facecolor=REDS[n][i], edgecolor="#8a8a8a", linewidth=0.5,
               label=f"{low[i]:.1f} to {top[i]:.1f}  ({fj[n].counts[i]} districts)") for i in range(n)]
    h += [Patch(facecolor=GRAY, label="Not surveyed"),
          Patch(facecolor="white", edgecolor="black", hatch="////", label="Fewer than 50 households")]
    ax.legend(handles=h, title="% of households", loc="upper left", frameon=False, fontsize=8.5, title_fontsize=9)
    pt = f.geometry.representative_point()
    ax.annotate(f"Harnai: class {int(f[f'class_{n}'])}", (pt.x, pt.y), xytext=(-150, 62), textcoords="offset points",
                fontsize=9, ha="center", arrowprops=dict(arrowstyle="-", color="black", linewidth=0.9))
fig.suptitle("Food-insecure households (4 or more of 8 FIES items), 2019-20: five classes or seven",
             fontsize=14, fontweight="bold", x=0.02, y=0.985, ha="left")
fig.text(0.02, 0.925, "Source: PSLM 2019-20, weighted.  Projection: Lambert azimuthal equal-area (centre 30N, 69.5E).",
         fontsize=9.5, color="#444444")
fig.subplots_adjust(left=0.02, right=0.98, top=0.87, bottom=0.02, wspace=0.03)
fig.savefig("figures/q14_five_vs_seven_classes.svg", bbox_inches="tight")
