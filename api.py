from fastapi import FastAPI
import pandas as pd
import networkx as nx

app = FastAPI(title="Phantom Intelligence Biomedical Demo")

df = pd.read_csv("output/chembl_demo_labeled.csv")
G = nx.read_graphml("output/chembl_demo_graph.graphml")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/candidates")
def candidates(limit: int = 10):
    x = df.sort_values("pchembl_value", ascending=False, na_position="last")
    return x[
        ["compound_id", "target_id", "target_name",
         "pchembl_value", "label", "confidence"]
    ].head(limit).fillna("").to_dict("records")

@app.get("/graph")
def graph():
    return {
        "nodes": G.number_of_nodes(),
        "edges": G.number_of_edges()
    }