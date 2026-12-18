from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title='NetGuard AI', page_icon='🛡️', layout='wide')
@st.cache_resource
def load_model():
    return joblib.load(BASE / 'voting_model.pkl')

model = load_model()
st.title('🛡️ NetGuard AI')
st.caption('Case Study 108 • Offline synthetic network classification • Hard voting')
st.info('Educational demonstration only. No live network monitoring or automatic blocking.')
with st.form('connection'):
    st.subheader('Connection details')
    a,b = st.columns(2)
    with a:
        duration = st.number_input('Duration (seconds)', min_value=0.0, value=60.0)
        sent = st.number_input('Bytes sent', min_value=0, value=3000)
        received = st.number_input('Bytes received', min_value=0, value=8000)
    with b:
        failed = st.number_input('Failed logins', min_value=0, value=0)
        connections = st.number_input('Connections per minute', min_value=0, value=12)
    submitted = st.form_submit_button('Analyze connection', type='primary')
if submitted:
    row = pd.DataFrame([[duration,sent,received,failed,connections]], columns=list(model.feature_names_in_))
    votes = [int(m.predict(row)[0]) for m in model.estimators_]
    final = int(model.predict(row)[0])
    st.subheader('Model votes and final decision')
    for col,name,vote in zip(st.columns(4), ['Logistic Regression','KNN','Decision Tree','Final ensemble'], votes+[final]):
        with col:
            st.caption(name)
            if vote: st.warning('Suspicious')
            else: st.success('Normal')
    st.write(f'{votes.count(final)} of 3 models agree with the final decision.')
    if len(set(votes)) > 1: st.info('Models disagree; majority voting determines the result.')
    if final: st.warning('Flag for human review; this is not proof of an intrusion.')
    else: st.caption('A normal prediction does not guarantee safety.')
st.divider()
st.subheader('Held-out test performance')
metrics = pd.read_csv(BASE / 'metrics.csv')
st.bar_chart(metrics.set_index('Model')['Accuracy'])
st.dataframe(metrics.style.format({c:'{:.1%}' for c in ['Accuracy','Precision','Recall','F1']}), hide_index=True)
with st.expander('Model disagreement examples (synthetic test set)'):
    st.caption('0 = Normal; 1 = Suspicious. First column is the original dataset row index.')
    st.dataframe(pd.read_csv(BASE / 'disagreements.csv', index_col=0).head(10))
st.caption('Synthetic data results do not establish real-world detection performance.')
