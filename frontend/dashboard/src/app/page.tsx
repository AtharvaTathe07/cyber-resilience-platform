import CyberBackground from "@/components/CyberBackground";
import AnimatedSection from "@/components/AnimatedSection";
import AttackPropagationSimulator from "@/components/AttackPropagationSimulator";
import MitreKillChain from "@/components/MitreKillChain";
import DigitalTwinCenter from "@/components/DigitalTwinCenter";
import FloatingAICopilot from "@/components/FloatingAICopilot";
import RiskAnalyticsCharts from "@/components/RiskAnalyticsCharts";
import WorldAttackMap from "@/components/WorldAttackMap";
import ThreatIntelligencePanel from "@/components/ThreatIntelligencePanel";
import AICopilot from "@/components/AICopilot";
import BankRiskHeatmap from "@/components/BankRiskHeatmap";
import PlatformStatus from "@/components/PlatformStatus";
import AttackMonitoringCenter from "@/components/AttackMonitoringCenter";
import HeroBanner from "@/components/HeroBanner";
import AccountTable from "@/components/AccountTable";
import SimulationPanel from "@/components/SimulationPanel";

async function getScore() {
  try {
    const res = await fetch(
      "https://cyber-resilience-backend.onrender.com/api/resilience-score",
      {
        cache: "no-store",
      }
    );

    if (!res.ok) {
      throw new Error("API unavailable");
    }

    return await res.json();
  } catch {
    return {
      overall_score: 92,
      recovery_confidence: 96,
      compliance: 94,
      human_risk: 82,
      threat_exposure: 89,
      cost_optimization: 87,
    };
  }
}
export default async function Home() {
  const data = await getScore();

  return (
    <main className="min-h-screen bg-gradient-to-b from-black via-slate-950 to-black text-white p-10">
     <CyberBackground />
     <HeroBanner />
      <h1 className="text-4xl font-bold mb-8">
        Cyber Resilience Platform
      </h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-slate-900borderborder-cyan-500/20p-6rounded-xlshadow-[0_0_25px_rgba(0,255,255,0.12)]hover:shadow-[0_0_45px_rgba(0,255,255,0.35)]hover:-translate-y-1transition-allduration-500">
          <h2 className="text-lg font-semibold">
            Unified Score
          </h2>
          <p className="text-6xl font-bold text-blue-600 mt-4">
            {data.overall_score}
          </p>
        </div>

        <div className="bg-slate-900borderborder-cyan-500/20p-6rounded-xlshadow-[0_0_25px_rgba(0,255,255,0.12)]hover:shadow-[0_0_45px_rgba(0,255,255,0.35)]hover:-translate-y-1transition-allduration-500">
          <h2 className="text-lg font-semibold">
            Recovery Confidence
          </h2>
          <p className="text-5xl font-bold mt-4">
            {data.recovery_confidence}%
          </p>
        </div>

        <div className="bg-slate-900borderborder-cyan-500/20p-6rounded-xlshadow-[0_0_25px_rgba(0,255,255,0.12)]hover:shadow-[0_0_45px_rgba(0,255,255,0.35)]hover:-translate-y-1transition-allduration-500">
          <h2 className="text-lg font-semibold">
            Compliance
          </h2>
          <p className="text-5xl font-bold mt-4">
            {data.compliance}%
          </p>
        </div>

        <div className="bg-slate-900borderborder-cyan-500/20p-6rounded-xlshadow-[0_0_25px_rgba(0,255,255,0.12)]hover:shadow-[0_0_45px_rgba(0,255,255,0.35)]hover:-translate-y-1transition-allduration-500">
          <h2 className="text-lg font-semibold">
            Human Risk
          </h2>
          <p className="text-5xl font-bold mt-4">
            {data.human_risk}%
          </p>
        </div>

        <div className="bg-slate-900borderborder-cyan-500/20p-6rounded-xlshadow-[0_0_25px_rgba(0,255,255,0.12)]hover:shadow-[0_0_45px_rgba(0,255,255,0.35)]hover:-translate-y-1transition-allduration-500">
          <h2 className="text-lg font-semibold">
            Threat Exposure
          </h2>
          <p className="text-5xl font-bold mt-4">
            {data.threat_exposure}%
          </p>
        </div>

        <div className="bg-slate-900borderborder-cyan-500/20p-6rounded-xlshadow-[0_0_25px_rgba(0,255,255,0.12)]hover:shadow-[0_0_45px_rgba(0,255,255,0.35)]hover:-translate-y-1transition-allduration-500">
          <h2 className="text-lg font-semibold">
            Cost Optimization
          </h2>
          <p className="text-5xl font-bold mt-4">
            {data.cost_optimization}%
          </p>
        </div>
      </div>

      <SimulationPanel />
<ThreatIntelligencePanel />
<BankRiskHeatmap />
<AICopilot />
<AttackMonitoringCenter />
<AnimatedSection>
  <WorldAttackMap />
</AnimatedSection>
<AnimatedSection>
  <RiskAnalyticsCharts />
</AnimatedSection>
<AnimatedSection>
  <MitreKillChain />
</AnimatedSection>
<FloatingAICopilot />
<AnimatedSection>
  <DigitalTwinCenter />
</AnimatedSection>
<AnimatedSection>
  <AttackPropagationSimulator />
</AnimatedSection>
<PlatformStatus />
<AnimatedSection><AccountTable /></AnimatedSection>

    </main>
  );
}

