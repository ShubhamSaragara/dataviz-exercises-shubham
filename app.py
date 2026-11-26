from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px

# ── Page configuration, title and data source ────────────────────────────
st.set_page_config(page_title="World Happiness Report", page_icon="🌐", layout='wide')
st.title("🌍 World Happiness Dashboard")
st.caption("Source: World Happiness Report 2023 | Kaggle")

# ── Data ingestion ───────────────────────────────────────────────────────
df = pd.read_csv(Path(__file__).parent / 'data' / 'world_happiness_2023.csv')
df.columns = ['Country','Region','Score','GDP','Social_Support',
              'Life_Expectancy','Freedom','Generosity','Corruption']

# ── Sidebar filters ──────────────────────────────────────────────────────
with st.sidebar:
    st.header("Filters")
    regions = ['All Regions'] + sorted(df['Region'].unique().tolist())
    selected_region = st.selectbox("Region", regions)
    top_n = st.slider("Show top N", 5, 25, 15)

filtered = df if selected_region == 'All Regions' else df[df['Region'] == selected_region]
top = filtered.nlargest(top_n, 'Score').sort_values('Score')

# ── KPI row ──────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Countries", len(filtered))
col2.metric("Avg Score", f"{filtered['Score'].mean():.2f}",
            f"{filtered['Score'].mean()-df['Score'].mean():+.2f} vs global")
col3.metric("Happiest", filtered.nlargest(1,'Score')['Country'].values[0])

st.divider()

# ── Chart 1: Top N bar chart ─────────────────────────────────────────────
fig = px.bar(top, x='Score', y='Country', orientation='h',
             labels={'Score': 'Happiness Score (0–10)', 'Country': ''},
             template='plotly_white',
             title=f'Happiest {top_n} Countries in 2023 - {selected_region}')
fig.update_layout(title_font=dict(family='Arial', size=13, color='slategrey'),
                  xaxis=dict(range=[0, 8.0]))
st.plotly_chart(fig, width='stretch')

st.divider()

# ── Chart 2: Diverging chart — regional gap vs global average ────────────
# Midpoint = global average score. Regions above it are blue, below it are red.
global_avg = df['Score'].mean()

gap = (df.groupby('Region')['Score'].mean()
         .sub(global_avg)
         .rename('Gap')
         .reset_index()
         .sort_values('Gap'))

fig2 = px.bar(gap, x='Gap', y='Region', orientation='h',
              color='Gap',
              color_continuous_scale='RdBu',      # diverging scale
              color_continuous_midpoint=0,         # centre the scale on the global average
              text=gap['Gap'].map('{:+.2f}'.format),
              labels={'Gap': 'Score vs global average', 'Region': ''},
              template='plotly_white',
              title='Regional Happiness Gap vs Global Average (2023)')

# Annotate the midpoint
fig2.add_vline(x=0, line_width=1.5, line_dash='dash', line_color='black',
               annotation_text=f"Global average = {global_avg:.2f}",
               annotation_position='top',
               annotation_font=dict(size=12, color='black'))

fig2.update_traces(textposition='outside', cliponaxis=False)
fig2.update_layout(title_font=dict(family='Arial', size=13, color='slategrey'),
                   coloraxis_colorbar=dict(title='Gap'),
                   margin=dict(t=80))

# Highlight the selected region by greying out the others' outlines
if selected_region != 'All Regions':
    fig2.update_traces(marker_line_width=[2.5 if r == selected_region else 0
                                          for r in gap['Region']],
                       marker_line_color='black')

st.plotly_chart(fig2, width='stretch')

st.divider()
st.caption("Built with Streamlit + Plotly")
