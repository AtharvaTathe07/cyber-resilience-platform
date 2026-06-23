from fastapi import FastAPI
from engines.graph_engine import AttackPropagationEngine
from engines.financial_engine import FinancialImpactEngine
from engines.recovery_engine import RecoveryPlanner
from engines.dna_engine import CyberDNAEngine

app = FastAPI(title="Cyber Resilience Upgrade Engine")

graph_engine = AttackPropagationEngine()
finance_engine = FinancialImpactEngine()
recovery_engine = RecoveryPlanner()
dna_engine = CyberDNAEngine()

# EXPECT REAL DATA SOURCE
TOPOLOGY_URL = "http://localhost:8000/api/topology"

@app.get("/run/full-analysis")
def full_analysis(start_node: str):
    graph_engine.load_live_topology(TOPOLOGY_URL)

    propagation = graph_engine.predict_propagation(start_node)

    finance = finance_engine.calculate(
        propagation,
        asset_values={}
    )

    recovery = recovery_engine.generate_plan(propagation)

    dna = dna_engine.compute_score(propagation, finance)

    return {
        "propagation": propagation,
        "financial_impact": finance,
        "recovery_plan": recovery,
        "cyber_dna": dna
    }
