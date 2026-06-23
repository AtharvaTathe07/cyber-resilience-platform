export default function RiskAnalyticsCharts() {
  const banks = [
    { name: "ICICI", risk: 91 },
    { name: "SBI", risk: 95 },
    { name: "KOTAK", risk: 84 },
    { name: "BOB", risk: 73 },
    { name: "BOM", risk: 68 },
  ];

  const recovery = [
    55, 60, 66, 71, 78, 82, 87, 92, 96,
  ];

  return (
    <div className="bg-slate-900 border border-cyan-500/20 rounded-xl p-6 mt-8">

      <h2 className="text-2xl font-bold text-cyan-400 mb-6">
        AI Risk Analytics
      </h2>

      <div className="grid md:grid-cols-2 gap-8">

        <div>
          <h3 className="text-white font-bold mb-4">
            Bank Risk Comparison
          </h3>

          <div className="space-y-4">
            {banks.map((bank) => (
              <div key={bank.name}>
                <div className="flex justify-between text-white mb-1">
                  <span>{bank.name}</span>
                  <span>{bank.risk}%</span>
                </div>

                <div className="bg-slate-800 h-4 rounded-full">
                  <div
                    className="bg-red-500 h-4 rounded-full transition-all duration-1000"
                    style={{
                      width: `${bank.risk}%`,
                    }}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div>
          <h3 className="text-white font-bold mb-4">
            Recovery Confidence Trend
          </h3>

          <div className="flex items-end gap-2 h-48">
            {recovery.map((value, i) => (
              <div
                key={i}
                className="bg-cyan-500 w-8 rounded-t transition-all duration-1000"
                style={{
                  height: `${value}%`,
                }}
              />
            ))}
          </div>

          <div className="text-slate-400 mt-3">
            AI predicts 96% recovery confidence
          </div>
        </div>

      </div>
    </div>
  );
}
