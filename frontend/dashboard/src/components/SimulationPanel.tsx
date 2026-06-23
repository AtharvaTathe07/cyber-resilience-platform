"use client";

import { useState } from "react";

export default function SimulationPanel() {
  const [attackType, setAttackType] = useState("DDoS");
  const [result, setResult] = useState<any>(null);

  async function runSimulation() {
    const response = await fetch("/api/simulate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        attack_type: attackType,
      }),
    });

    const data = await response.json();
    setResult(data);
  }

  return (
    <div className="bg-slate-900 border border-cyan-500/20 rounded-xl p-6 mt-8 text-white">
      <h2 className="text-2xl font-bold text-cyan-400 mb-4">
        Cyber Attack Simulator
      </h2>

      <select
        value={attackType}
        onChange={(e) => setAttackType(e.target.value)}
        className="w-full bg-slate-800 text-white border border-slate-700 p-3 rounded mb-4"
      >
        <option>DDoS</option>
        <option>Ransomware</option>
        <option>Phishing</option>
      </select>

      <button
        onClick={runSimulation}
        className="bg-cyan-600 px-6 py-3 rounded"
      >
        Run Simulation
      </button>

      {result && (
        <div className="mt-4">
          <p>
            <strong>Scenario:</strong> {result.scenario}
          </p>

          <p>
            <strong>Simulated Score:</strong>{" "}
            {result.simulated_score}
          </p>
        </div>
      )}
    </div>
  );
}
