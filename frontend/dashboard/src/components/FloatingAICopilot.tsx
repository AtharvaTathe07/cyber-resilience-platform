"use client";

import { useState } from "react";

export default function FloatingAICopilot() {
  const [open, setOpen] = useState(false);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  function askAI() {
    const q = question.toLowerCase();

    if (q.includes("phishing")) {
      setAnswer(
        "MITRE T1566 (Phishing) is currently one of the highest-risk attack vectors across Pune banking branches."
      );
    } else if (q.includes("ransomware")) {
      setAnswer(
        "Ransomware risk remains HIGH. Recovery confidence is currently 96% due to backup coverage and resilience controls."
      );
    } else if (q.includes("kharadi")) {
      setAnswer(
        "Kharadi branch shows elevated cyber risk because of increased credential theft activity."
      );
    } else if (q.includes("human")) {
      setAnswer(
        "Human Resilience Risk is elevated when critical recovery knowledge depends on a small number of employees."
      );
    } else if (q.includes("mitre")) {
      setAnswer(
        "Most observed techniques include T1566 (Phishing), T1110 (Credential Access), and T1078 (Valid Accounts)."
      );
    } else {
      setAnswer(
        "AI Copilot is monitoring cyber resilience, threats, recovery posture, MITRE ATT&CK activity, and banking risk exposure."
      );
    }
  }

  return (
    <>
      <button
        onClick={() => setOpen(!open)}
        className="fixed bottom-6 right-6 z-50 bg-cyan-600 hover:bg-cyan-500 text-white rounded-full w-16 h-16 shadow-2xl"
      >
        AI
      </button>

      {open && (
        <div className="fixed bottom-24 right-6 z-50 w-96 bg-slate-900 border border-cyan-500/30 rounded-2xl shadow-2xl p-4">

          <h2 className="text-cyan-400 text-xl font-bold mb-3">
            AI Cyber Copilot
          </h2>

          <input
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about MITRE, phishing, ransomware, branches..."
            className="w-full p-3 rounded bg-slate-800 text-white border border-slate-700"
          />

          <button
            onClick={askAI}
            className="mt-3 bg-cyan-600 px-4 py-2 rounded text-white"
          >
            Ask AI
          </button>

          {answer && (
            <div className="mt-4 bg-slate-800 p-3 rounded text-slate-200">
              {answer}
            </div>
          )}
        </div>
      )}
    </>
  );
}

