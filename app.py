import streamlit as st
import pandas as pd
import tempfile
from pathlib import Path
from risk import run, load
from review import assess
st.set_page_config(page_title="Credit Risk Lab",layout="wide")
st.title("Credit Risk Lab")
st.caption("Educational prototype • Bankruptcy classification • Not regulatory PD")
tab1,tab2,tab3=st.tabs(["Dataset & benchmark","Independent review","Knowledge base"])
with tab1:
    uploaded=st.file_uploader("Upload licensed dataset archive",type=["zip"])
    if uploaded and st.button("Run benchmark"):
        try:
            with tempfile.TemporaryDirectory() as d:
                p=Path(d)/"dataset.zip"; p.write_bytes(uploaded.getvalue())
                df=load(p)
                st.session_state["audit"]={"rows":len(df),"predictors":len(df.columns)-1,"positive_rate":float(df["Bankrupt?"].mean())}
                st.session_state["benchmark"]=run(p)
        except Exception as e:
            st.error(str(e))
    if "benchmark" in st.session_state:
        st.json(st.session_state["audit"])
        result=st.session_state["benchmark"]
        table=pd.DataFrame({k:v["test"] for k,v in result["models"].items()}).T
        st.dataframe(table)
        st.bar_chart(table[["roc_auc","pr_auc","recall","precision"]])
        st.download_button("Download benchmark evidence",__import__("json").dumps(result,indent=2),"benchmark.json")
        st.warning("Exploratory results; temporal leakage and independent validation unresolved.")
with tab2:
    st.write("Illustrative independent review of manually supplied evidence; no credit approval.")
    entity=st.text_input("Case reference")
    score=st.number_input("Bankruptcy score",0.0,1.0,0.0)
    threshold=st.number_input("Illustrative alert threshold",0.0,1.0,0.5)
    confirmed=st.checkbox("I have verified source and model evidence")
    if st.button("Generate review"):
        st.json(assess(entity,score,threshold,confirmed))
with tab3:
    for name in ["LEARNING_MAP","GOVERNANCE","DATASET_AUDIT","RECOVERED_REQUIREMENTS"]:
        with st.expander(name):
            st.markdown((Path(__file__).parent/"docs"/(name+".md")).read_text())
