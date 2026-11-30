import os
import pandas as pd
import streamlit as st
import requests
import plotly.express as px
st.set_page_config(page_title='HarmoniseAI',layout='wide')
st.title('HarmoniseAI | Questionnaire matching')
st.caption('Independent research prototype • candidate matches require expert validation')
a=['I often feel sad','I sleep well','I do not feel anxious']
b=['I frequently feel unhappy','My sleep is good','I feel anxious','I enjoy exercise']
cols=st.columns(2)
def items(col,label,default):
    with col:
        f=st.file_uploader(label,type='csv',key=label)
        if f:
            df=pd.read_csv(f)
            field=st.selectbox('Question column',df.columns,key=label+'col')
            return df[field].dropna().astype(str).tolist()
        return [x.strip() for x in st.text_area(label+' (one per line)', '\n'.join(default)).splitlines() if x.strip()]
left=items(cols[0],'Dataset A',a); right=items(cols[1],'Dataset B',b)
t=st.slider('Similarity threshold',0.,1.,.65,.05)
if st.button('Compare questionnaires',type='primary'):
    try:
        r=requests.post(os.getenv('API_URL','http://localhost:8000')+'/match',json=dict(left=left,right=right,threshold=t),timeout=180); r.raise_for_status()
        st.session_state.results=pd.DataFrame(r.json())
    except Exception as e: st.error(str(e))
if 'results' in st.session_state:
    df=st.session_state.results
    st.dataframe(df.sort_values('score',ascending=False),use_container_width=True)
    st.plotly_chart(px.imshow(df.pivot_table(index='source',columns='target',values='score'),zmin=-1,zmax=1,color_continuous_scale='RdBu_r',aspect='auto'),use_container_width=True)
    st.download_button('Export results',df.to_csv(index=False),'matches.csv')
st.info('Review negation, antonyms, timeframes and response scales manually. The polarity flag is a simple heuristic, not a validated contradiction detector.')
