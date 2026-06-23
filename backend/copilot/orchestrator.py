from engines.graph_engine import AttackPropagationEngine
from engines.financial_engine import FinancialImpactEngine
from engines.recovery_engine import RecoveryPlanner
from engines.dna_engine import CyberDNAEngine
import requests

class AICopilotOrchestrator:
    def __init__(self):
        self.graph = AttackPropagationEngine()
        self.finance = FinancialImpactEngine()
        self.recovery = RecoveryPlanner()
        self.dna = CyberDNAEngine()

    def load_topology(self, url):
        self.graph.load_live_topology(url)

    def analyze(self, question: str, start_node: str = None):

        # Step 1: Load real system state
        TOPOLOGY_URL = "http://localhost:8000/api/topology"
        self.load_topology(TOPOLOGY_URL)

        # Step 2: Decide target node (simple heuristic fallback)
        if not start_node:
            start_node = self._infer_node(question)

        # Step 3: Run ALL engines
        propagation = self.graph.predict_propagation(start_node)

        financial = self.finance.calculate(
            propagation,
            asset_values={}
        )

        recovery = self.recovery.generate_plan(propagation)

        dna = self.dna.compute_score(propagation, financial)

        # Step 4: Natural language response synthesis
        return self._format_response(
            question,
            start_node,
            propagation,
            financial,
            recovery,
            dna
        )

    def _infer_node(self, question: str):
        # deterministic keyword-based mapping (NO RANDOM)
        q = question.lower()

        if "account" in q:
            return "user_1"
        if "server" in q:
            return "server_1"
        if "database" in q:
            return "db_1"
        if "gateway" in q:
            return "api_gateway"

        return "user_1"

    def _format_response(self, question, start_node, propagation, financial, recovery, dna):

        highest_risk_node = max(propagation.items(), key=lambda x: x[1])[0] if propagation else "N/A"

        return {
            "question": question,
            "attack_origin": start_node,
            "highest_risk_node": highest_risk_node,
            "propagation_summary": propagation,
            "financial_impact": financial,
            "recovery_plan": recovery,
            "cyber_dna": dna,
            "insight": self._generate_insight(dna, financial, highest_risk_node)
        }

    def _generate_insight(self, dna, financial, node):
        score = dna.get("resilience_dna_score", 0)

        if score > 80:
            return f"System is highly resilient. Contained exposure around {node}."
        elif score > 60:
            return f"Moderate risk detected. Recommended isolation of {node}."
        else:
            return f"CRITICAL: System resilience low. Immediate containment required at {node}."
