export default function WorldAttackMap() {
  const attacks = [
    {
      country: "Russia",
      target: "Pune Banking Grid",
      mitre: "T1110",
      severity: "Critical",
    },
    {
      country: "China",
      target: "API Gateway",
      mitre: "T1078",
      severity: "High",
    },
    {
      country: "North Korea",
      target: "SWIFT Network",
      mitre: "T1566",
      severity: "Critical",
    },
    {
      country: "Germany",
      target: "Customer Portal",
      mitre: "T1021",
      severity: "Medium",
    },
  ];

  return (
    <div className="bg-slate-900 border border-red-500/20 rounded-xl p-6 mt-8">
      <h2 className="text-2xl font-bold text-red-400 mb-4">
        Global Cyber Attack Map
      </h2>

      <div className="rounded-xl bg-black p-6 border border-slate-800">
        <div className="text-center text-cyan-400 text-lg mb-6">
          Pune Banking Digital Twin
        </div>

        <div className="space-y-3">
          {attacks.map((a) => (
            <div
              key={a.country}
              className="flex justify-between border-b border-slate-800 pb-2 text-white"
            >
              <span>
                🌍 {a.country}
              </span>

              <span>
                ➜ {a.target}
              </span>

              <span className="text-yellow-400">
                {a.mitre}
              </span>

              <span className="text-red-400">
                {a.severity}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
