import streamlit as st
import pandas as pd

st.set_page_config(page_title="Marketing Campaign Reporter", layout="wide")

st.title("Marketing Campaign Performance Reporter")
st.write("Welcome! Analyse your marketing campaign performance here.")

df = pd.read_csv("data/campaigns.csv")

st.subheader("Campaign Dataset")
st.dataframe(df)

st.write("Total Campaigns:", len(df))