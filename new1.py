import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

# 403 බ්ලොක් එකෙන් බේරෙන්න
headers_param = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

url = "https://www.skysports.com/premier-league-table"
r = requests.get(url, headers=headers_param)
soup = BeautifulSoup(r.text, "lxml")
table = soup.find("table", class_="sdc-site-table")

# 1. Headers සකස් කිරීම
teams_headers = []
headers = table.find_all("th", class_="sdc-site-table__cell")
for i in headers:
    team = i.text.strip().split('\n')[0]
    teams_headers.append(team)

df = pd.DataFrame(columns=teams_headers)
team_links = {}  # කණ්ඩායම් වල ලින්ක් තබා ගැනීමට dictionary එකක්

# 2. ප්‍රධාන Table එක සහ කණ්ඩායම් වල Squad Links එකතු කිරීම
rows = table.find_all("tr", class_="sdc-site-table__row")
for i in rows[1:]:
    data = i.find_all("td", class_="sdc-site-table__cell")
    row_data = [tr.text.strip() for tr in data]

    # කණ්ඩායමේ නම පිරිසිදුව ගැනීම
    team_name = row_data[1]

    # [අලුත්] කණ්ඩායමේ Squad පිටුවට ඇති ලින්ක් එක සොයා ගැනීම
    team_cell = i.find("td", class_="sdc-site-table__cell--text")
    if team_cell and team_cell.find('a'):
        # Sky Sports ලින්ක් එක හැදෙන්නේ මෙහෙමයි: https://www.skysports.com/arsenal-squad
        base_link = team_cell.find('a')['href']
        squad_link = base_link.replace("-news", "-squad") if "-news" in base_link else base_link + "-squad"
        team_links[team_name] = squad_link

    l = len(df)
    df.loc[l] = row_data

# මූලික දත්ත වර්ග කිරීම් (Data Types)
df['Pl'] = df['Pl'].astype(int)
df['W'] = df['W'].astype(int)
df['L'] = df['L'].astype(int)
df['F'] = df['F'].astype(int)
df['A'] = df['A'].astype(int)
df['Position'] = df['Position'].astype(int)

# වැඩි දියුණු කළ දත්ත
df['Win Rate (%)'] = ((df['W'] / df['Pl']) * 100).round(1).astype(str) + '%'
df['Avg Goals Scored'] = (df['F'] / df['Pl']).round(0).astype(int)
df['Avg Goals Conceded'] = (df['A'] / df['Pl']).round(0).astype(int)


def get_status(pos):
    if pos <= 5:
        return 'Champions League'
    elif pos in [6, 7]:
        return 'Europa League'
    elif pos >= 18:
        return 'Relegated'
    else:
        return 'Safe'


df['Status'] = df['Position'].apply(get_status)

# ========================================================
# ⚽ [ක්‍රීඩකයන්ගේ දත්ත වෙනම සීරීම (Players Scraping)]
# ========================================================
print("\n🔄 දැන් හැම කණ්ඩායමකම ක්‍රීඩකයන්ගේ දත්ත එකතු කරමින් පවතී (මේ සඳහා විනාඩියක් පමණ ගත විය හැක)...")

player_records = []

# කණ්ඩායම් 20 පුරාම Loop එකක් යවමු (හැබැයි වේගය පාලනය කරමින්)
for team_name, squad_url in team_links.items():
    print(f"-> {team_name} හි ක්‍රීඩකයන් සොයමින්...")

    try:
        squad_r = requests.get(squad_url, headers=headers_param)
        squad_soup = BeautifulSoup(squad_r.text, "lxml")

        # Sky Sports සයිට් එකේ ක්‍රීඩකයන් ඉන්නේ සාමාන්‍ය 'span' හෝ 'a' ටැග් වල 'blockquote-squads__box' වගේ ක්ලාස් ඇතුලේ
        # උන්ගේ අලුත්ම Layout එකට අනුව ක්‍රීඩක කොටු සොයාගමු
        squad_boxes = squad_soup.find_all(class_="blockquote-squads__box")

        for box in squad_boxes:
            # ක්‍රීඩකයාගේ ස්ථානය (Position: Goalkeeper, Forward...)
            position_element = box.find_previous(class_="blockquote-squads__heading")
            player_pos = position_element.text.strip() if position_element else "Unknown"

            # ක්‍රීඩකයන්ගේ නම් ලැයිස්තුව
            names = box.find_all(class_="blockquote-squads__team-title")
            for name_tag in names:
                player_name = name_tag.text.strip()

                # Dictionary එකක් සාදා ප්‍රධාන ලැයිස්තුවට එකතු කිරීම
                player_records.append({
                    "Team": team_name,
                    "Player Name": player_name,
                    "Position": player_pos
                })

        # සයිට් එකට බරක් නොවන්න තත්පර බාගයක පොඩි break එකක් දෙමු
        time.sleep(0.5)

    except Exception as e:
        print(f"⚠️ {team_name} දත්ත ලබාගැනීමේදී ගැටලුවක් මතු විය.")
        continue

# ක්‍රීඩකයන් සඳහා වෙනම නව DataFrame එකක් සෑදීම
players_df = pd.DataFrame(player_records)
print(players_df)

# ========================================================
# 📊 Excel ගොනුවේ වෙනස් Sheets දෙකකට දත්ත සුරැකීම
# ========================================================
excel_file = "advanced_premier_league_with_players.xlsx"

with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='League Table', index=False)
    players_df.to_excel(writer, sheet_name='Players List', index=False)

print(f"\n🎉 සාර්ථකයි! Sheets දෙකක් සහිත පරිපූර්ණ '{excel_file}' ගොනුව සෑදිණි.")
print(f"එකතු කරගත් මුළු ක්‍රීඩකයන් ගණන: {len(players_df)}")