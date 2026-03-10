import pandas as pd
import numpy as np
import requests

BASE_URL = "https://api.openf1.org/v1"


valid_sessions = [
    "Practice 1",
    "Practice 2",
    "Practice 3",
    "Qualifying",
    "Sprint",
    "Race"
]

def get_sessions():
    sessions_url = f"{BASE_URL}/sessions?year=2026"
    sessions = requests.get(sessions_url).json()
    sessions_df = pd.DataFrame(sessions)
    
    sessions_df = sessions_df[sessions_df["session_name"].isin(valid_sessions)]
    
    all_results = []
    for _, session in sessions_df.iterrows():
        session_key = session["session_key"]
        race = session["country_name"]
        session_type = session["session_name"]

        result_url = f"{BASE_URL}/session_result?session_key={session_key}"

        results = requests.get(result_url).json()

        if not isinstance(results, list) or len(results) == 0:
            continue

        df = pd.DataFrame(results)

        df["race"] = race
        df["session_type"] = session_type
        df["session_key"] = session_key

        all_results.append(df)
    if all_results:
        results_df = pd.concat(all_results, ignore_index=True)

        print(results_df.head())
        results_df.to_csv("f1_2026_sessions.csv", index=False)
    return sessions_df, results_df


if __name__ == "__main__":
    sessions_df, results_df = get_sessions()
    sessions_df.to_csv("f1_2026_sessions.csv", index=False)
    results_df.to_csv("f1_2026_results.csv", index=False)


