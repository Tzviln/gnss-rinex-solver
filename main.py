from src.rinex_parser import (
    parse_rinex_obs
)

from src.rinex_nav_parser import (
    parse_rinex_nav
)

from src.pipeline import (
    solve_all_epochs
)

from src.export import (
    export_csv,
    export_kml
)
from src.earth_rotation import (
    apply_earth_rotation
)


print("Loading OBS...")

epochs = parse_rinex_obs(
    "data/gnss_log_2026_03_21_17_14_34.26o"
)

print(
    "Epochs:",
    len(epochs)
)

print("Loading NAV...")

nav = parse_rinex_nav(
    "data/BRDC00IGS_R_20260790000_01D_MN.rnx"
)

print("Solving trajectory...")

results = solve_all_epochs(
    epochs,
    nav
)

print(
    "Solutions:",
    len(results)
)

print("Exporting CSV...")

export_csv(
    results,
    "results/output.csv"
)

print("Exporting KML...")

export_kml(
    results,
    "results/output.kml"
)

print("Done.")
for prn in ["G02", "G08", "G10"]:

    eph = nav[prn]

    print(prn)
    print("toe:", eph["toe"])
for prn in ["G02", "G08", "G10"]:

    eph = nav[prn]

    print("\n", prn)
    print(eph)