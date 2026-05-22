import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://www.skysports.com/premier-league-table"

# 403 Block නොවෙන්න Headers
headers_param = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

r = requests.get(url, headers=headers_param)
soup = BeautifulSoup(r.text, "lxml")
table = soup.find("table", class_="sdc-site-table")

# 1. Headers සකස් කිරීම
teams = []
headers = table.find_all("th", class_="sdc-site-table__cell")
for i in headers:
    team = i.text.strip().split('\n')[0]
    teams.append(team)

df = pd.DataFrame(columns=teams)

# 2. සයිට් එකෙන් මූලික දත්ත ටික කියවීම
rows = table.find_all("tr", class_="sdc-site-table__row")
for i in rows[1:]:
    data = i.find_all("td", class_="sdc-site-table__cell")
    row = [tr.text.strip() for tr in data]
    l = len(df)
    df.loc[l] = row

# ========================================================
# 🎯 [මෙතැන් සිට අලුත් දත්ත එකතු කිරීම සිදු වේ]
# ========================================================

# පයිතන් වලින් ගණනය කිරීම් කරන්න නම් මේ Columns ඉලක්කම් (Integers) බවට හරවන්න ඕනේ
df['Pl'] = df['Pl'].astype(int)
df['W'] = df['W'].astype(int)
df['L'] = df['L'].astype(int)
df['F'] = df['F'].astype(int)
df['A'] = df['A'].astype(int)
df['Position'] = df['Position'].astype(int)

# A. ජයග්‍රහණ ප්‍රතිශතය (Win Rate %)
df['Win Rate (%)'] = ((df['W'] / df['Pl']) * 100).round(1).astype(str) + '%'

# B. තරඟයකදී සාමාන්‍යයෙන් ලබාගන්නා සහ ලබාදෙන ගෝල (Avg Goals)
df['Avg Goals Scored'] = (df['F'] / df['Pl']).round(2)
df['Avg Goals Conceded'] = (df['A'] / df['Pl']).round(2)

# C. කණ්ඩායමේ වත්මන් තත්ත්වය (Status Automation)
def get_status(pos):
    if pos <= 4:
        return 'Champions League (Top 4)'
    elif pos == 5 or pos == 6:
        return 'Europa League'
    elif pos >= 18:
        return 'Relegated (පහළ ලීගයට වැටීම)'
    else:
        return 'Safe'

df['Status'] = df['Position'].apply(get_status)

# ========================================================
# 📊 අවසාන දත්ත ටික පෙන්වීම සහ Excel එකට දැමීම
# ========================================================

print("\n--- සියලුම අලුත් දත්ත සමඟ යාවත්කාලීන වූ Table එක ---")
print(df[['Position', 'Team', 'Pl', 'W', 'Win Rate (%)', 'Avg Goals Scored', 'Status']])

# දත්ත ටික ලස්සන පරිපූර්ණ Excel File එකකට සේව් කරමු
df.to_excel("advanced_premier_league_table.xlsx", index=False)
print("\n🎉 සාර්ථකයි! අලුත් දත්ත සහිත 'advanced_premier_league_table.xlsx' ගොනුව සෑදිණි.")