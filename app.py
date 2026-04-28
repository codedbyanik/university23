import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# ── PAGE CONFIG ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="UniRank · Smart University Finder",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Exo+2:wght@300;400;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main {
    background-color: #0b0f1a !important;
    color: #e2e8f0 !important;
    font-family: 'Exo 2', sans-serif !important;
}
[data-testid="stSidebar"] { display: none !important; }
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

.hero-banner {
    background: linear-gradient(135deg, rgba(0,212,255,0.12), rgba(124,58,237,0.12));
    border: 1px solid rgba(0,212,255,0.25);
    border-radius: 20px;
    padding: 32px 40px;
    margin-bottom: 28px;
    text-align: center;
}
.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 2rem;
    font-weight: 900;
    letter-spacing: 6px;
    background: linear-gradient(90deg, #00d4ff, #a78bfa, #00d4ff);
    background-size: 200%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 3s linear infinite;
}
@keyframes shimmer { 0%{background-position:0%} 100%{background-position:200%} }
.hero-sub { color:#94a3b8; font-size:0.82rem; letter-spacing:4px; text-transform:uppercase; margin-top:6px; }

.metric-row { display:flex; gap:14px; margin-bottom:28px; flex-wrap:wrap; }
.metric-card {
    flex:1; min-width:120px;
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.09);
    border-radius:14px; padding:18px 16px; text-align:center;
}
.metric-val { font-family:'Orbitron',sans-serif; font-size:1.5rem; font-weight:700; color:#00d4ff; }
.metric-lbl { font-size:0.7rem; letter-spacing:1.5px; text-transform:uppercase; color:#94a3b8; margin-top:4px; }

.section-title {
    font-family:'Orbitron',sans-serif; font-size:0.75rem; letter-spacing:4px;
    text-transform:uppercase; color:#94a3b8;
    border-bottom:1px solid rgba(255,255,255,0.08); padding-bottom:10px; margin-bottom:20px;
}
.dashboard-title {
    font-family:'Orbitron',sans-serif; font-size:1rem; letter-spacing:5px;
    text-transform:uppercase; color:#00d4ff; text-align:center;
    padding:28px 0 6px; text-shadow:0 0 20px rgba(0,212,255,0.4);
}
.dashboard-sub {
    text-align:center; color:#475569; font-size:0.75rem;
    letter-spacing:3px; text-transform:uppercase; margin-bottom:24px;
}

.result-card {
    background:rgba(0,212,255,0.06); border:1px solid rgba(0,212,255,0.25);
    border-left:4px solid #00d4ff; border-radius:16px; padding:22px 26px;
    animation:fadeUp 0.4s ease;
}
@keyframes fadeUp { from{opacity:0;transform:translateY(10px)} to{opacity:1;transform:translateY(0)} }
.result-uni { font-family:'Orbitron',sans-serif; font-size:0.95rem; color:#00d4ff; margin-bottom:14px; }
.result-row { display:flex; justify-content:space-between; padding:7px 0; border-bottom:1px solid rgba(255,255,255,0.06); font-size:0.88rem; }
.result-row:last-child { border-bottom:none; }
.result-key { color:#94a3b8; }
.result-val { color:#e2e8f0; font-weight:600; }
.badge { display:inline-block; padding:2px 12px; border-radius:20px; font-size:0.72rem; font-weight:700; letter-spacing:1px; }
.badge-pub { background:rgba(0,212,255,0.18); color:#00d4ff; }
.badge-pri { background:rgba(124,58,237,0.22); color:#a78bfa; }

.empty-state {
    height:180px; display:flex; align-items:center; justify-content:center;
    border:1px dashed rgba(255,255,255,0.1); border-radius:14px;
    color:#475569; font-size:0.82rem; letter-spacing:2px; text-transform:uppercase;
}
.no-result {
    background:rgba(244,63,94,0.08); border:1px solid rgba(244,63,94,0.3);
    border-radius:12px; padding:20px; text-align:center; color:#f87171;
}
.divider { border:none; border-top:1px solid rgba(255,255,255,0.07); margin:36px 0; }

[data-testid="stSelectbox"] > div > div,
[data-testid="stNumberInput"] input {
    background:rgba(255,255,255,0.06) !important;
    border:1px solid rgba(255,255,255,0.1) !important;
    border-radius:10px !important; color:#e2e8f0 !important;
    font-family:'Exo 2',sans-serif !important;
}
[data-testid="stButton"] > button {
    background:linear-gradient(135deg,#00d4ff,#0060cc) !important;
    color:white !important; border:none !important; border-radius:30px !important;
    font-family:'Exo 2',sans-serif !important; font-weight:700 !important;
    letter-spacing:2px !important; font-size:0.9rem !important;
    padding:12px 32px !important; box-shadow:0 4px 20px rgba(0,212,255,0.35) !important; width:100%;
}
[data-testid="stButton"] > button:hover {
    box-shadow:0 6px 30px rgba(0,212,255,0.6) !important; transform:translateY(-1px) !important;
}
[data-testid="stTabs"] [role="tab"] {
    font-family:'Exo 2',sans-serif !important; font-size:0.8rem !important;
    letter-spacing:1.5px !important; text-transform:uppercase !important; color:#94a3b8 !important;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    color:#00d4ff !important; border-bottom-color:#00d4ff !important;
}
[data-testid="stTabs"] [data-baseweb="tab-panel"] {
    background:rgba(255,255,255,0.02) !important;
    border:1px solid rgba(255,255,255,0.07) !important;
    border-radius:0 12px 12px 12px !important; padding:20px !important;
}
</style>
""", unsafe_allow_html=True)

# ── DATA ──────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    return pd.read_csv("data.csv")

df = load_data()

PLOT_BG  = "rgba(0,0,0,0)"
GRID_CLR = "rgba(255,255,255,0.06)"
TEXT_CLR = "#94a3b8"
PALETTE  = ["#00d4ff","#7c3aed","#10b981","#f59e0b","#f43f5e","#a78bfa","#34d399"]

def base_layout(height=460):
    return dict(
        plot_bgcolor=PLOT_BG, paper_bgcolor=PLOT_BG,
        font=dict(family="Exo 2", color=TEXT_CLR),
        height=height,
        margin=dict(l=40, r=20, t=40, b=60),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0")),
    )

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class='hero-banner'>
  <div class='hero-title'>🎓 SMART UNIVERSITY FINDER</div>
  <div class='hero-sub'>Filter · Rank · Discover Your Best Match</div>
</div>
""", unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────────────────────────
avg_emp = df["Employment_Rate"].mean()
avg_res = df["Research_Impact_Score"].mean()
pub_cnt = (df["Institution_Type"] == "Public").sum()
pri_cnt = (df["Institution_Type"] == "Private").sum()

st.markdown(f"""
<div class='metric-row'>
  <div class='metric-card'><div class='metric-val'>{len(df)}</div><div class='metric-lbl'>Universities</div></div>
  <div class='metric-card'><div class='metric-val'>{df['State'].nunique()}</div><div class='metric-lbl'>States</div></div>
  <div class='metric-card'><div class='metric-val'>{avg_emp:.1f}%</div><div class='metric-lbl'>Avg Employment</div></div>
  <div class='metric-card'><div class='metric-val'>{avg_res:.1f}</div><div class='metric-lbl'>Avg Research Score</div></div>
  <div class='metric-card'><div class='metric-val'>{pub_cnt}</div><div class='metric-lbl'>Public</div></div>
  <div class='metric-card'><div class='metric-val'>{pri_cnt}</div><div class='metric-lbl'>Private</div></div>
</div>
""", unsafe_allow_html=True)

# ── FILTER + RESULT ───────────────────────────────────────────────────────────
col_form, col_res = st.columns([1, 1.4], gap="large")

with col_form:
    st.markdown("<div class='section-title'>Filter Criteria</div>", unsafe_allow_html=True)
    state_opts = ["All States"] + sorted(df["State"].unique().tolist())
    sel_state  = st.selectbox("State", state_opts)
    sel_type   = st.selectbox("Institution Type", ["All Types", "Public", "Private"])
    c1, c2 = st.columns(2)
    with c1:
        min_emp = st.number_input("Min Employment %", 0.0, 100.0, 0.0, 1.0)
    with c2:
        max_emp = st.number_input("Max Employment %", 0.0, 100.0, 100.0, 1.0)
    min_res = st.slider("Min Research Score", 0.0, 100.0, 0.0, 1.0)
    find = st.button("✦  FIND BEST UNIVERSITY")

with col_res:
    st.markdown("<div class='section-title'>Best Match</div>", unsafe_allow_html=True)
    if find:
        filtered = df.copy()
        if sel_state != "All States":
            filtered = filtered[filtered["State"] == sel_state]
        if sel_type != "All Types":
            filtered = filtered[filtered["Institution_Type"] == sel_type]
        filtered = filtered[
            (filtered["Employment_Rate"] >= min_emp) &
            (filtered["Employment_Rate"] <= max_emp) &
            (filtered["Research_Impact_Score"] >= min_res)
        ]
        if filtered.empty:
            st.markdown("<div class='no-result'>❌ No university matched — try widening the filters.</div>", unsafe_allow_html=True)
        else:
            best = filtered.sort_values("National_Rank").iloc[0]
            bc = "badge-pub" if best["Institution_Type"] == "Public" else "badge-pri"
            st.markdown(f"""
            <div class='result-card'>
              <div class='result-uni'>🏆 {best['University_Name']}</div>
              <div class='result-row'><span class='result-key'>Type</span><span class='badge {bc}'>{best['Institution_Type']}</span></div>
              <div class='result-row'><span class='result-key'>State</span><span class='result-val'>{best['State']}</span></div>
              <div class='result-row'><span class='result-key'>National Rank</span><span class='result-val'>#{int(best['National_Rank'])}</span></div>
              <div class='result-row'><span class='result-key'>Founded</span><span class='result-val'>{int(best['Founded_Year'])}</span></div>
              <div class='result-row'><span class='result-key'>Employment Rate</span><span class='result-val' style='color:#00d4ff'>{best['Employment_Rate']}%</span></div>
              <div class='result-row'><span class='result-key'>Research Score</span><span class='result-val' style='color:#a78bfa'>{best['Research_Impact_Score']}</span></div>
              <div class='result-row'><span class='result-key'>Intl Student Ratio</span><span class='result-val'>{best['Intl_Student_Ratio']}%</span></div>
              <div style='margin-top:12px;color:#475569;font-size:0.7rem;letter-spacing:1px;'>
                {len(filtered)} universities matched · showing top rank
              </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("<div class='empty-state'>Set filters and click Find</div>", unsafe_allow_html=True)

# ── DIVIDER ───────────────────────────────────────────────────────────────────
st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
#  ANALYSIS DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("<div class='dashboard-title'>📊 ANALYSIS DASHBOARD</div>", unsafe_allow_html=True)
st.markdown("<div class='dashboard-sub'>7 Chart Types · Full Data Insights</div>", unsafe_allow_html=True)

tabs = st.tabs([
    "📈 Line",
    "📊 Bar",
    "🥧 Pie",
    "⚡ Scatter",
    "📉 Histogram",
    "↔ Horizontal Bar",
    "🗺 State Map",
])

sorted_df = df.sort_values("National_Rank")

# ── LINE ──────────────────────────────────────────────────────────────────────
with tabs[0]:
    st.markdown("<div class='section-title'>Research Score & Employment Rate — Trend by Rank</div>", unsafe_allow_html=True)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=sorted_df["National_Rank"], y=sorted_df["Research_Impact_Score"],
        mode="lines+markers", name="Research Score",
        line=dict(color="#00d4ff", width=2.5),
        marker=dict(size=6, color="#00d4ff", line=dict(width=1.5, color="#0b0f1a")),
        fill="tozeroy", fillcolor="rgba(0,212,255,0.07)",
        hovertemplate="<b>%{customdata}</b><br>Rank #%{x}<br>Score: %{y}<extra></extra>",
        customdata=sorted_df["University_Name"],
    ))
    fig.add_trace(go.Scatter(
        x=sorted_df["National_Rank"], y=sorted_df["Employment_Rate"],
        mode="lines+markers", name="Employment Rate",
        line=dict(color="#a78bfa", width=2.5, dash="dot"),
        marker=dict(size=5, color="#a78bfa"),
        hovertemplate="<b>%{customdata}</b><br>Rank #%{x}<br>Emp: %{y}%<extra></extra>",
        customdata=sorted_df["University_Name"],
    ))
    fig.update_layout(**base_layout(480))
    fig.update_xaxes(title="National Rank", showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    fig.update_yaxes(title="Score / Rate", showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    st.plotly_chart(fig, use_container_width=True)

# ── BAR ───────────────────────────────────────────────────────────────────────
with tabs[1]:
    st.markdown("<div class='section-title'>University Scores — Bar Chart</div>", unsafe_allow_html=True)
    sort_by = st.selectbox("Sort by", ["Research Score ↓","Employment Rate ↓","National Rank ↑"], key="bar_sort")
    col_map = {
        "Research Score ↓":  ("Research_Impact_Score", False),
        "Employment Rate ↓": ("Employment_Rate", False),
        "National Rank ↑":   ("National_Rank", True),
    }
    scol, sasc = col_map[sort_by]
    plot_df = df.sort_values(scol, ascending=sasc)
    fig = go.Figure(go.Bar(
        x=plot_df["University_Name"].str[:22],
        y=plot_df[scol],
        marker=dict(
            color=plot_df[scol],
            colorscale=[[0,"#7c3aed"],[0.5,"#00d4ff"],[1,"#10b981"]],
            showscale=True,
            colorbar=dict(thickness=10, tickfont=dict(color=TEXT_CLR)),
        ),
        hovertemplate="<b>%{x}</b><br>%{y}<extra></extra>",
    ))
    fig.update_layout(**base_layout(500))
    fig.update_xaxes(tickangle=-45, tickfont=dict(size=9), showgrid=False, color=TEXT_CLR)
    fig.update_yaxes(showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    st.plotly_chart(fig, use_container_width=True)

# ── PIE ───────────────────────────────────────────────────────────────────────
with tabs[2]:
    st.markdown("<div class='section-title'>Institutional Composition</div>", unsafe_allow_html=True)
    pc1, pc2 = st.columns(2)
    with pc1:
        st.markdown("<div style='font-size:0.72rem;letter-spacing:2px;color:#94a3b8;text-transform:uppercase;margin-bottom:8px;'>Public vs Private</div>", unsafe_allow_html=True)
        type_counts = df["Institution_Type"].value_counts()
        fig1 = go.Figure(go.Pie(
            labels=type_counts.index, values=type_counts.values,
            marker=dict(colors=["#00d4ff","#7c3aed"], line=dict(color="#0b0f1a", width=3)),
            hole=0.45,
            textfont=dict(family="Exo 2", size=13, color="white"),
            hovertemplate="<b>%{label}</b><br>%{value} universities (%{percent})<extra></extra>",
        ))
        fig1.update_layout(**base_layout(360))
        st.plotly_chart(fig1, use_container_width=True)
    with pc2:
        st.markdown("<div style='font-size:0.72rem;letter-spacing:2px;color:#94a3b8;text-transform:uppercase;margin-bottom:8px;'>Top 8 States</div>", unsafe_allow_html=True)
        state_top = df["State"].value_counts().head(8)
        fig2 = go.Figure(go.Pie(
            labels=state_top.index, values=state_top.values,
            marker=dict(colors=PALETTE, line=dict(color="#0b0f1a", width=2)),
            textfont=dict(family="Exo 2", size=12, color="white"),
            hovertemplate="<b>%{label}</b><br>%{value} universities<extra></extra>",
        ))
        fig2.update_layout(**base_layout(360))
        st.plotly_chart(fig2, use_container_width=True)

# ── SCATTER ───────────────────────────────────────────────────────────────────
with tabs[3]:
    st.markdown("<div class='section-title'>Research Score vs Employment Rate</div>", unsafe_allow_html=True)
    color_by = st.selectbox("Colour by", ["Institution_Type","State"], key="scatter_col")
    col_palette = {"Public":"#00d4ff","Private":"#a78bfa"}
    if color_by == "Institution_Type":
        fig = px.scatter(df, x="Research_Impact_Score", y="Employment_Rate",
                         color="Institution_Type", color_discrete_map=col_palette,
                         hover_name="University_Name",
                         hover_data={"National_Rank":True,"State":True},
                         size=[10]*len(df), size_max=14)
    else:
        fig = px.scatter(df, x="Research_Impact_Score", y="Employment_Rate",
                         color="State", hover_name="University_Name",
                         hover_data={"National_Rank":True},
                         size=[10]*len(df), size_max=14)
    z = np.polyfit(df["Research_Impact_Score"], df["Employment_Rate"], 1)
    p = np.poly1d(z)
    x_line = np.linspace(df["Research_Impact_Score"].min(), df["Research_Impact_Score"].max(), 100)
    fig.add_trace(go.Scatter(x=x_line, y=p(x_line), mode="lines", name="Trend",
                             line=dict(color="rgba(255,255,255,0.2)", width=1.5, dash="dot")))
    fig.update_layout(**base_layout(500))
    fig.update_xaxes(title="Research Impact Score", showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    fig.update_yaxes(title="Employment Rate (%)", showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    st.plotly_chart(fig, use_container_width=True)

# ── HISTOGRAM ─────────────────────────────────────────────────────────────────
with tabs[4]:
    st.markdown("<div class='section-title'>Distribution Analysis</div>", unsafe_allow_html=True)
    hc1, hc2, hc3 = st.columns([2,1,1])
    with hc1:
        metric = st.selectbox("Metric", ["Employment_Rate","Research_Impact_Score","Intl_Student_Ratio","Founded_Year"], key="hist_m")
    with hc2:
        bins = st.slider("Bins", 5, 30, 12)
    with hc3:
        split = st.checkbox("Split by Type", value=True)
    if split:
        fig = px.histogram(df, x=metric, color="Institution_Type", nbins=bins, barmode="overlay",
                           color_discrete_map={"Public":"#00d4ff","Private":"#7c3aed"}, opacity=0.78)
    else:
        fig = px.histogram(df, x=metric, nbins=bins, color_discrete_sequence=["#00d4ff"])
    fig.update_layout(**base_layout(440))
    fig.update_xaxes(title=metric.replace("_"," "), showgrid=False, color=TEXT_CLR)
    fig.update_yaxes(title="Count", showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    st.plotly_chart(fig, use_container_width=True)
    sc1, sc2, sc3, sc4 = st.columns(4)
    for col, lbl, val in [(sc1,"Mean",df[metric].mean()),(sc2,"Median",df[metric].median()),
                           (sc3,"Min",df[metric].min()),(sc4,"Max",df[metric].max())]:
        col.markdown(f"<div class='metric-card'><div class='metric-val'>{val:.1f}</div><div class='metric-lbl'>{lbl}</div></div>", unsafe_allow_html=True)

# ── HORIZONTAL BAR ────────────────────────────────────────────────────────────
with tabs[5]:
    st.markdown("<div class='section-title'>Top Universities — Horizontal Ranking</div>", unsafe_allow_html=True)
    hb1, hb2 = st.columns([2,1])
    with hb1:
        h_metric = st.selectbox("Rank by", ["Employment_Rate","Research_Impact_Score","Intl_Student_Ratio"], key="hbar_m")
    with hb2:
        top_n = st.slider("Top N", 5, 50, 20, key="hbar_n")
    top_df = df.nlargest(top_n, h_metric).sort_values(h_metric)
    colors = ["#00d4ff" if t == "Public" else "#a78bfa" for t in top_df["Institution_Type"]]
    fig = go.Figure(go.Bar(
        y=top_df["University_Name"].str[:32], x=top_df[h_metric],
        orientation="h", marker=dict(color=colors, opacity=0.9),
        text=top_df[h_metric].round(1), textposition="outside",
        textfont=dict(color="#e2e8f0", size=10),
        hovertemplate="<b>%{y}</b><br>%{x}<extra></extra>",
    ))
    for label, color in [("Public","#00d4ff"),("Private","#a78bfa")]:
        fig.add_trace(go.Bar(x=[None], y=[None], orientation="h",
                             marker_color=color, name=label, showlegend=True))
    fig.update_layout(**base_layout(max(400, top_n*22)))
    fig.update_xaxes(title=h_metric.replace("_"," "), showgrid=True, gridcolor=GRID_CLR, color=TEXT_CLR)
    fig.update_yaxes(showgrid=False, color=TEXT_CLR, tickfont=dict(size=10))
    st.plotly_chart(fig, use_container_width=True)

# ── STATE MAP ─────────────────────────────────────────────────────────────────
with tabs[6]:
    st.markdown("<div class='section-title'>Geographic Distribution — US States</div>", unsafe_allow_html=True)
    map_metric = st.selectbox("Colour by", ["Count of Universities","Avg Employment Rate","Avg Research Score"], key="map_m")
    state_grp = df.groupby("State").agg(
        Count=("University_Name","count"),
        Avg_Emp=("Employment_Rate","mean"),
        Avg_Res=("Research_Impact_Score","mean"),
    ).reset_index()
    metric_col = {"Count of Universities":"Count","Avg Employment Rate":"Avg_Emp","Avg Research Score":"Avg_Res"}[map_metric]
    fig = px.choropleth(state_grp, locations="State", locationmode="USA-states",
                        color=metric_col,
                        color_continuous_scale=[[0,"#1e1b4b"],[0.5,"#7c3aed"],[1,"#00d4ff"]],
                        scope="usa", hover_name="State",
                        hover_data={"Count":True,"Avg_Emp":":.1f","Avg_Res":":.1f"},
                        labels={metric_col: map_metric})
    fig.update_geos(bgcolor="rgba(0,0,0,0)", landcolor="#1e293b",
                    showlakes=False, showframe=False, coastlinecolor="rgba(255,255,255,0.1)")
    fig.update_layout(**base_layout(480))
    fig.update_layout(coloraxis_colorbar=dict(tickfont=dict(color=TEXT_CLR),
                                               title=dict(font=dict(color=TEXT_CLR))))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("<div class='section-title' style='margin-top:20px;'>State Summary Table</div>", unsafe_allow_html=True)
    st.dataframe(
        state_grp.rename(columns={"Count":"# Universities","Avg_Emp":"Avg Emp %","Avg_Res":"Avg Research"})
                 .sort_values("# Universities", ascending=False)
                 .style.format({"Avg Emp %":"{:.1f}","Avg Research":"{:.1f}"}),
        use_container_width=True, hide_index=True,
    )