export default function MitreKillChain() {
  const stages = [
    {
      name: "Initial Access",
      technique: "T1566",
      label: "Phishing",
      color: "bg-red-500",
    },
    {
      name: "Execution",
      technique: "T1059",
      label: "Command Execution",
      color: "bg-orange-500",
    },
    {
      name: "Persistence",
      technique: "T1547",
      label: "Registry Run Keys",
      color: "bg-yellow-500",
    },
    {
      name: "Privilege Escalation",
      technique: "T1068",
      label: "Exploitation",
      color: "bg-green-500",
    },
    {
      name: "Credential Access",
      technique: "T1110",
      label: "Credential Theft",
      color: "bg-cyan-500",
    },
    {
      name: "Lateral Movement",
      technique: "T1021",
      label: "Remote Services",
      color: "bg-blue-500",
    },
    {
      name: "Impact",
      technique: "T1486",
      label: "Ransomware",
      color: "bg-purple-500",
    },
  ];

  return (
    <div className="bg-slate-900 border border-red-500/20 rounded-xl p-6 mt-8">
      <h2 className="text-2xl font-bold text-red-400 mb-6">
        MITRE ATT&CK Kill Chain
      </h2>

      <div className="grid md:grid-cols-7 gap-3">
        {stages.map((stage) => (
          <div
            key={stage.name}
            className="bg-slate-800 rounded-lg p-4 text-center"
          >
            <div
              className={`w-4 h-4 rounded-full mx-auto mb-2 ${stage.color}`}
            />

            <div className="text-white font-bold text-sm">
              {stage.name}
            </div>

            <div className="text-cyan-400 text-xs mt-2">
              {stage.technique}
            </div>

            <div className="text-slate-300 text-xs mt-1">
              {stage.label}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

