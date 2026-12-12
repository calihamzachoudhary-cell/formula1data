import requests
import time
import pandas as pd
BASE = "https://api.jolpi.ca/ergast/f1/2024/results.json?"


def get(offset: int):
    response = requests.get(f"{BASE}limit=100&offset={offset}")
    response.raise_for_status()
    time.sleep(3)
    data = response.json()
    races = data["MRData"]["RaceTable"]["Races"]
    count = 0
    # for race in races:
    #     count += len(race["Results"])
    # return count
    rows = []
    for race in races:
        rows.extend(race["Results"])
    df = pd.DataFrame(rows)
    return df


start = 0
stop = 480
step = 100
pages = []
for k in range(start, stop, step):
    pages.append(get(k))
all_result = pd.concat(pages, ignore_index=True)
assert len(all_result) == 479
print(all_result.isnull().sum())
print(all_result)
print(all_result.head(5))
