export default function AttackMonitoringCenter() {
  const attacks = [
    {
      customer: "Amit Kulkarni",
      bank: "Kotak Bank",
      branch: "Baner",
      attack: "Credential Theft",
      mitre: "T1110",
      source: "Moscow",
      risk: 91,
      status: "ACTIVE",
    },
    {
      customer: "Priya Patil",
      bank: "SBI",
      branch: "Hinjewadi",
      attack: "Phishing",
      mitre: "T1566",
      source: "Singapore",
      risk: 67,
      status: "MONITORING",
    },
    {
      customer: "Rohit Jadhav",
      bank: "Bank of Maharashtra",
      branch: "Kothrud",
      attack: "Account Takeover",
      mitre: "T1078",
      source: "Unknown VPN",
      risk: 95,
      status: "CRITICAL",
    },
  ];

  return (
    <div className="bg-slate-900 border border-red-500/20 rounded-xl p-6 mt-8">
      <h2 className="text-2xl font-bold text-red-400 mb-4">
        SOC Live Attack Monitoring Center
      </h2>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="text-left border-b border-slate-700">
              <th className="p-3">Customer</th>
              <th className="p-3">Bank</th>
              <th className="p-3">Branch</th>
              <th className="p-3">Attack</th>
              <th className="p-3">MITRE</th>
              <th className="p-3">Source</th>
              <th className="p-3">Risk</th>
              <th className="p-3">Status</th>
            </tr>
          </thead>

          <tbody>
            {attacks.map((a) => (
              <tr
                key={a.customer}
                className="border-b border-slate-800"
              >
                <td className="p-3">{a.customer}</td>
                <td className="p-3">{a.bank}</td>
                <td className="p-3">{a.branch}</td>
                <td className="p-3 text-red-400">
                  {a.attack}
                </td>
                <td className="p-3">{a.mitre}</td>
                <td className="p-3">{a.source}</td>
                <td className="p-3 font-bold">
                  {a.risk}
                </td>
                <td className="p-3">
                  <span className="bg-red-500/20 text-red-300 px-3 py-1 rounded">
                    {a.status}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
