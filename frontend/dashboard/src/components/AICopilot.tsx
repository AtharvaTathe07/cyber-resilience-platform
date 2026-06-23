"use client";

import { useState } from "react";

export default function AICopilot() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  function askAI() {
    const q = question.toLowerCase();

    if (q.includes("kharadi")) {
      setAnswer(
        "Kharadi branch risk score is 91 due to increased phishing and credential theft activity."
      );
    } else if (q.includes("ransomware")) {
      setAnswer(
        "Current ransomware exposure is HIGH. Recovery confidence remains at 96%."
      );
    } else if (q.includes("phishing")) {
      setAnswer(
        "Phishing remains the largest threat vector. MITRE T1566 activity detected."
      );
    } else {
      setAnswer(
        "AI Copilot is analyzing cyber resilience, threats, recovery posture and account risks."
      );
    }
  }

  return (
    <div className="bg-slate-900 border border-cyan-500/20 rounded-xl p-6 mt-8">
      <h2 className="text-2xl font-bold text-cyan-400 mb-4">
        AI Cyber Copilot
      </h2>

      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask about threats, ransomware, phishing, branches..."
        className="w-full p-3 rounded bg-slate-800 border border-slate-700"
      />

      <button
        onClick={askAI}
        className="mt-4 bg-cyan-600 px-5 py-2 rounded"
      >
        Ask AI
      </button>

      {answer && (
        <div className="mt-4 p-4 rounded bg-slate-800">
          {answer}
        </div>
      )}
    </div>
  );
}
