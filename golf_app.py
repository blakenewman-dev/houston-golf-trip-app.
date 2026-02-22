import streamlit as st
import pandas as pd

st.title("🏌️ Houston Golf Trip Score Tracker – 3 Day Trip")

# ---- Courses and Hole Pars ----
courses = {
    "Jersey Meadow (Par 70)": [4,4,4,3,4,3,5,3,4,4,3,4,5,4,4,4,4,4],
    "Cypresswood Tradition (Par 72)": [4,4,3,4,5,4,5,3,4,4,3,5,4,3,4,4,4,5],
    "High Meadow Ranch (Par 72)": [4,5,4,5,3,4,4,4,3,5,3,4,5,4,4,3,4,4]
}

# ---- Fixed Players ----
players = ["Luke", "Sam", "Blake", "Mitch", "Russ", "Joe", "Gerald", "Conner"]

# ---- Initialize Session State ----
if "scores" not in st.session_state:
    st.session_state.scores = {"Day 1": {}, "Day 2": {}, "Day 3": {}}
if "birdie_juice" not in st.session_state:
    st.session_state.birdie_juice = {"Day 1": {}, "Day 2": {}, "Day 3": {}}

# ---- Day Selection ----
st.sidebar.header("Trip Day Selection")
day = st.sidebar.selectbox(
    "Select Day", 
    ["Day 1 – Jersey Meadow", "Day 2 – Cypresswood Traditions", "Day 3 – High Meadow Ranch"]
)

# ---- Load Course and Par ----
if day.startswith("Day 1"):
    selected_course = "Jersey Meadow (Par 70)"
elif day.startswith("Day 2"):
    selected_course = "Cypresswood Tradition (Par 72)"
else:
    selected_course = "High Meadow Ranch (Par 72)"

pars = courses[selected_course]
total_par = sum(pars)
st.write(f"### Course: {selected_course} — Total Par: {total_par}")
st.write(pd.DataFrame({"Hole": list(range(1,19)), "Par": pars}))

# ---- Day 1: 4 Teams Alternate Shot ----
if day.startswith("Day 1"):
    st.subheader("🏌️ Day 1 – 4 Teams Alternate Shot (2 players per team)")
    st.write("Teams are pre-assigned. Each team enters one score per hole (default = par).")

    teams = [
        ["Luke", "Sam"], ["Blake", "Mitch"], ["Russ", "Joe"], ["Gerald", "Conner"]
    ]
    team_names = [" & ".join(team) for team in teams]
    for tn, team in zip(team_names, teams):
        st.write(f"### {tn}: {', '.join(team)}")

    team_scores = {tn: [] for tn in team_names}
    birdie_juice = {tn: 0 for tn in team_names}

    for hole in range(18):
        cols = st.columns(4)
        for i, tn in enumerate(team_names):
            default_val = pars[hole]
            score = cols[i].number_input(
                f"{tn} Hole {hole+1}",
                min_value=1, max_value=15,
                value=st.session_state.scores["Day 1"].get(tn, [default_val]*18)[hole],
                key=f"d1_t{i}_{hole}"
            )
            team_scores[tn].append(score)
            if score < default_val:
                birdie_juice[tn] += 1
                cols[i].markdown(f"<span style='color:green'>Entered: {score} → Birdie Juice! 🥳</span>", unsafe_allow_html=True)
            elif score != default_val:
                cols[i].markdown(f"<span style='color:green'>Entered: {score}</span>", unsafe_allow_html=True)

    st.session_state.scores["Day 1"] = team_scores
    st.session_state.birdie_juice["Day 1"] = birdie_juice

    st.write("## Hole Winners")
    for hole in range(18):
        scores = {tn: team_scores[tn][hole] for tn in team_scores}
        min_score = min(scores.values())
        winners = [tn for tn, s in scores.items() if s == min_score]
        st.write(f"Hole {hole+1}: {', '.join(winners)} wins")

# ---- Day 2: 4v4 Scramble ----
elif day.startswith("Day 2"):
    st.subheader("🏌️ Day 2 – 4v4 Scramble")
    st.write("Teams are pre-assigned. Enter one score per hole (default = par).")

    team1_players = players[:4]
    team2_players = players[4:]
    team_names = [", ".join(team1_players), ", ".join(team2_players)]
    st.write(f"### {team_names[0]}")
    st.write(f"### {team_names[1]}")

    team_scores = {team_names[0]: [], team_names[1]: []}
    birdie_juice = {team_names[0]: 0, team_names[1]: 0}

    for hole in range(18):
        col1, col2 = st.columns(2)
        score1 = col1.number_input(
            f"{team_names[0]} Hole {hole+1}", min_value=1, max_value=15,
            value=st.session_state.scores["Day 2"].get(team_names[0], [pars[hole]]*18)[hole],
            key=f"d2_t1_{hole}"
        )
        score2 = col2.number_input(
            f"{team_names[1]} Hole {hole+1}", min_value=1, max_value=15,
            value=st.session_state.scores["Day 2"].get(team_names[1], [pars[hole]]*18)[hole],
            key=f"d2_t2_{hole}"
        )
        team_scores[team_names[0]].append(score1)
        team_scores[team_names[1]].append(score2)
        for tn, score, col in zip(team_names, [score1, score2], [col1, col2]):
            if score < pars[hole]:
                birdie_juice[tn] += 1
                col.markdown(f"<span style='color:green'>Entered: {score} → Birdie Juice! 🥳</span>", unsafe_allow_html=True)
            elif score != pars[hole]:
                col.markdown(f"<span style='color:green'>Entered: {score}</span>", unsafe_allow_html=True)

    st.session_state.scores["Day 2"] = team_scores
    st.session_state.birdie_juice["Day 2"] = birdie_juice

    st.write("## Hole Winners")
    for hole in range(18):
        scores = {tn: team_scores[tn][hole] for tn in team_scores}
        min_score = min(scores.values())
        winners = [tn for tn, s in scores.items() if s == min_score]
        st.write(f"Hole {hole+1}: {', '.join(winners)} wins")

# ---- Day 3: Individual Stroke Play ----
else:
    st.subheader("🏌️ Day 3 – Individual Stroke Play")
    st.write("Each player enters their own score per hole (default = par).")

    team_scores = {}
    birdie_juice = {p:0 for p in players}

    for i, player in enumerate(players):
        st.write(f"### {player}")
        player_scores = []
        for hole in range(18):
            default_val = pars[hole]
            score = st.number_input(
                f"{player} Hole {hole+1}", min_value=1, max_value=15,
                value=st.session_state.scores["Day 3"].get(player, [default_val]*18)[hole],
                key=f"d3_p{i}_{hole}"
            )
            player_scores.append(score)
            if score < default_val:
                birdie_juice[player] += 1
                st.markdown(f"<span style='color:green'>Entered: {score} → Birdie Juice! 🥳</span>", unsafe_allow_html=True)
            elif score != default_val:
                st.markdown(f"<span style='color:green'>Entered: {score}</span>", unsafe_allow_html=True)
        team_scores[player] = player_scores

    st.session_state.scores["Day 3"] = team_scores
    st.session_state.birdie_juice["Day 3"] = birdie_juice

    st.write("## Hole Winners")
    for hole in range(18):
        scores = {p: team_scores[p][hole] for p in players}
        min_score = min(scores.values())
        winners = [p for p, s in scores.items() if s == min_score]
        st.write(f"Hole {hole+1}: {', '.join(winners)} wins")

# ---- Cumulative Overall Leaderboard ----
st.header("🏆 Overall Trip Leaderboard")

# Build cumulative data
cumulative = {}

for day_key in ["Day 1", "Day 2", "Day 3"]:
    for name, scores_list in st.session_state.scores.get(day_key, {}).items():
        if name not in cumulative:
            cumulative[name] = {"Total Score": 0, "Total Birdie Juice": 0}
        cumulative[name]["Total Score"] += sum(scores_list)
        cumulative[name]["Total Birdie Juice"] += st.session_state.birdie_juice.get(day_key, {}).get(name, 0)

# Convert to DataFrame
cum_df = pd.DataFrame([
    {"Player/Team": name, "Total Score": data["Total Score"], "Total Birdie Juice": data["Total Birdie Juice"]}
    for name, data in cumulative.items()
])

# Sort by Total Score (ascending) and Birdie Juice (descending)
cum_df = cum_df.sort_values(by=["Total Score", "Total Birdie Juice"], ascending=[True, False]).reset_index(drop=True)
st.dataframe(cum_df)