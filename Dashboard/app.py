from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='PBS Utah | Major Donor Intelligence', layout='wide')
DATA = Path(__file__).resolve().parent / 'data' / 'prospects.csv'

@st.cache_data
def load_data(path, modified):
    df = pd.read_csv(path, dtype={'constituent_id': str})
    required = {'prospect_rank','constituent_id','feature_year','prediction_year','predicted_probability','recognized_amount','prior_recognized_amount','peak_annual_giving_to_date','active_giving_years','amount_to_threshold'}
    if missing := required - set(df.columns):
        raise ValueError(f'Missing columns: {", ".join(sorted(missing))}')
    if df.empty or df.constituent_id.isna().any() or df.constituent_id.duplicated().any():
        raise ValueError('Expected nonempty data with unique constituent IDs.')
    if not df.predicted_probability.between(0, 1).all():
        raise ValueError('Invalid predicted probabilities.')
    if any(df[c].nunique(dropna=False) != 1 for c in ['feature_year','prediction_year']):
        raise ValueError('Expected one prediction cycle per file.')
    df = df.sort_values('prospect_rank').reset_index(drop=True)
    if df.prospect_rank.tolist() != list(range(1, len(df)+1)) or not df.predicted_probability.is_monotonic_decreasing:
        raise ValueError('Invalid prospect ranking.')
    return df

if not DATA.is_file():
    st.error('Place prospects.csv in Dashboard/data/ before launching the app.')
    st.stop()
try:
    df = load_data(str(DATA), DATA.stat().st_mtime_ns)
except (ValueError, OSError) as exc:
    st.error(str(exc))
    st.stop()
fy = int(df.feature_year.iloc[0])
py = int(df.prediction_year.iloc[0])
st.title('PBS Utah | Major Donor Intelligence')
st.subheader(f'FY{py} Major Donor Prospects')
st.caption(f'Ranked using FY{fy} information. Model estimates are not guarantees or measures of outreach impact.')

st.sidebar.header('Prospect selection')
options = ['Top 100', 'Top 250', 'Top 500', 'Top 1,000', 'All prospects', 'Custom']
choice = st.sidebar.radio('List size', options, index=2)
if choice == 'Custom':
    n = st.sidebar.number_input('Number of prospects', 1, len(df), min(500,len(df)))
else:
    n = dict(zip(options[:-1], [100,250,500,1000,len(df)]))[choice]
selected = df.head(int(n)).copy()
st.sidebar.caption(f'{len(selected):,} of {len(df):,} eligible prospects')

overview, rankings = st.tabs(['Prospect Overview','Prospect Rankings'])
with overview:
    cols = st.columns(4)
    for col, (label,value) in zip(cols, [('Eligible prospects',f'{len(df):,}'),('Selected prospects',f'{len(selected):,}'),('Population selected',f'{len(selected)/len(df):.2%}'),('Mean model probability',f'{selected.predicted_probability.mean():.2%}')]):
        col.metric(label,value)
    cols = st.columns(4)
    for col, (label,value) in zip(cols, [('Total recognized giving',f'${selected.recognized_amount.sum():,.0f}'),('Average recognized giving',f'${selected.recognized_amount.mean():,.2f}'),('Average active giving years',f'{selected.active_giving_years.mean():.1f}'),('Average gap to threshold',f'${selected.amount_to_threshold.mean():,.2f}')]):
        col.metric(label,value)
    st.caption(f'Giving metrics describe FY{fy} or historical activity through FY{fy}. The gap is relative to feature-year giving, not an outstanding pledge.')
    a,b = st.columns(2)
    with a:
        fig = px.histogram(selected,x='predicted_probability',nbins=25,title='Predicted conversion probability',color_discrete_sequence=['#28649B'])
        fig.update_layout(xaxis_title='Model probability',yaxis_title='Prospects',xaxis_tickformat='.1%',bargap=.05)
        st.plotly_chart(fig,use_container_width=True)
    with b:
        fig = px.histogram(selected,x='recognized_amount',nbins=25,title=f'FY{fy} recognized giving',color_discrete_sequence=['#28649B'])
        fig.update_layout(xaxis_title='Recognized giving',yaxis_title='Prospects',xaxis_tickprefix='$',bargap=.05)
        st.plotly_chart(fig,use_container_width=True)
    st.caption('Recognized giving includes direct giving and soft credits; it is not necessarily cash received.')
with rankings:
    st.header(f'Top {len(selected):,} prospects')
    st.caption('Filters narrow the selected list without changing original model ranks or backfilling excluded prospects.')
    a,b = st.columns(2)
    search = a.text_input('Search constituent ID')
    minimum = b.number_input(f'Minimum FY{fy} recognized giving ($)',min_value=0.0,value=0.0,step=25.0)
    visible = selected.loc[selected.recognized_amount.ge(minimum)].copy()
    if search.strip():
        visible = visible.loc[visible.constituent_id.str.contains(search.strip(),regex=False,na=False)]
    st.write(f'{len(visible):,} matching prospects')
    fields = ['prospect_rank','constituent_id','predicted_probability','recognized_amount','prior_recognized_amount','peak_annual_giving_to_date','active_giving_years','amount_to_threshold']
    display = visible[fields].copy()
    display['predicted_probability'] *= 100
    money = lambda label: st.column_config.NumberColumn(label,format='$%.2f')
    st.dataframe(display,hide_index=True,use_container_width=True,column_config={
        'prospect_rank':'Rank','constituent_id':'Constituent ID',
        'predicted_probability':st.column_config.NumberColumn('Model probability',format='%.2f%%'),
        'recognized_amount':money(f'FY{fy} giving'),'prior_recognized_amount':money(f'FY{fy-1} giving'),
        'peak_annual_giving_to_date':money('Peak annual giving'),'active_giving_years':'Active giving years',
        'amount_to_threshold':money('Gap to threshold')})
    st.download_button(f'Download {len(visible):,} matching prospects',visible.to_csv(index=False),file_name=f'FY{py}_prospects_{len(visible)}.csv',mime='text/csv',disabled=visible.empty)
    st.caption('CSV probabilities are exported on the original 0–1 scale. Keep donor records within approved PBS systems.')
