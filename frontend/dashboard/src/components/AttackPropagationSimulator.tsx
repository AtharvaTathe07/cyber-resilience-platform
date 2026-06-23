"use client";

import { useState } from "react";

export default function AttackPropagationSimulator() {
  const [branch, setBranch] = useState("Kharadi");
  const [attack, setAttack] = useState("Ransomware");
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  async function runSimulation() {
    setLoading(true);

    try {
      const impactRes = await fetch(
        "https://cyber-resilience-backend.onrender.com/api/financial-impact",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            attack_type: attack,
            downtime_hours: 12,
          }),
        }
      );

      const recoveryRes = await fetch(
        "https://cyber-resilience-backend.onrender.com/api/recovery-plan",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            attack_type: attack,
          }),
        }
      );

      const impact = await impactRes.json();
      const recovery = await recoveryRes.json();

      setResult({
        ...impact,
        ...recovery,
      });
    } catch (err) {
      console.error(err);
    }

    setLoading(false);
  }

  return (
    <div className="bg-slate-950 border border-red-500/20 rounded-xl p-6 mt-8">

      <h2 className="text-3xl font-bold text-red-400 mb-6">
        Cyber Attack Simulator
      </h2>

      <div className="grid md:grid-cols-2 gap-6">

        <div>
          <label className="block mb-2 text-cyan-400">
            Branch
          </label>

          <select
            value={branch}
            onChange={(e) => setBranch(e.target.value)}
            className="w-full bg-slate-900 p-3 rounded"
          >
            <option>Kharadi</option>
            <option>Baner</option>
            <option>Hinjewadi</option>
            <option>Kothrud</option>
            <option>Viman Nagar</option>
          </select>
        </div>

        <div>
          <label className="block mb-2 text-cyan-400">
            Attack Type
          </label>

          <select
            value={attack}
            onChange={(e) => setAttack(e.target.value)}
            className="w-full bg-slate-900 p-3 rounded"
          >
            <option>Ransomware</option>
            <option>Phishing</option>
            <option>DDoS</option>
            <option>Credential Theft</option>
          </select>
        </div>

      </div>

      <button
        onClick={runSimulation}
        className="mt-6 bg-red-600 hover:bg-red-700 px-6 py-3 rounded font-bold"
      >
        {loading ? "Running..." : "Run Simulation"}
      </button>

      {result && (
        <div className="grid md:grid-cols-3 gap-4 mt-8">

          <div className="bg-slate-900 p-4 rounded">
            <div className="text-slate-400">
              Financial Impact
            </div>
            <div className="text-3xl font-bold text-red-400">
              ₹{result.total_financial_impact?.toLocaleString()}
            </div>
          </div>

          <div className="bg-slate-900 p-4 rounded">
            <div className="text-slate-400">
              Downtime Cost
            </div>
            <div className="text-3xl font-bold text-yellow-400">
              ₹{result.downtime_cost?.toLocaleString()}
            </div>
          </div>

          <div className="bg-slate-900 p-4 rounded">
            <div className="text-slate-400">
              Recovery Confidence
            </div>
            <div className="text-3xl font-bold text-green-400">
              {result.recovery_confidence}%
            </div>
          </div>

        </div>
      )}
    </div>
  );
}
