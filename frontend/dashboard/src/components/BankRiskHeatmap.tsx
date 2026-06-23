export default function BankRiskHeatmap() {
  const branches = [
    {
      bank: "ICICI Bank",
      branch: "Kharadi",
      risk: 91,
    },
    {
      bank: "SBI",
      branch: "Hinjewadi",
      risk: 95,
    },
    {
      bank: "Kotak Bank",
      branch: "Baner",
      risk: 84,
    },
    {
      bank: "Bank of Maharashtra",
      branch: "Kothrud",
      risk: 68,
    },
    {
      bank: "Bank of Baroda",
      branch: "Viman Nagar",
      risk: 73,
    },
  ];

  return (
    <div className="bg-slate-900 border border-cyan-500/20 rounded-xl p-6 mt-8">
      <h2 className="text-2xl font-bold text-cyan-400 mb-4">
        Pune Banking Risk Heatmap
      </h2>

      <div className="space-y-4">
        {branches.map((b) => (
          <div key={b.branch}>
            <div className="flex justify-between mb-1">
              <span>
                {b.bank} - {b.branch}
              </span>

              <span className="font-bold">
                {b.risk}
              </span>
            </div>

            <div className="w-full bg-slate-700 rounded-full h-4">
              <div
                className="bg-red-500 h-4 rounded-full"
                style={{
                  width: `${b.risk}%`,
                }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
