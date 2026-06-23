async function getAccounts() {
  try {
    const res = await fetch(
      "https://cyber-resilience-backend.onrender.com/api/accounts",
      {
        cache: "no-store",
      }
    );

    if (!res.ok) {
      throw new Error("API unavailable");
    }

    return await res.json();
  } catch {
    return [
      {
        customer_name: "Rahul Sharma",
        bank: "ICICI Bank",
        branch: "Kharadi",
        status: "Normal",
        attack_type: "-",
        mitre_technique: "-",
        risk_score: 15,
      },
    ];
  }
}

export default async function AccountTable() {
  const accounts = await getAccounts();

  return (
    <div className="bg-slate-900 border border-cyan-500/20 p-6 rounded-xl shadow mt-8">
      <h2 className="text-2xl font-bold text-cyan-400 mb-4">
        Live Account Monitoring
      </h2>

      <table className="w-full text-white">
        <thead>
          <tr className="bg-slate-800">
            <th className="p-2">Customer</th>
            <th className="p-2">Bank</th>
            <th className="p-2">Branch</th>
            <th className="p-2">Status</th>
            <th className="p-2">Attack</th>
            <th className="p-2">MITRE</th>
            <th className="p-2">Risk</th>
          </tr>
        </thead>

        <tbody>
          {accounts.map((acc: any, idx: number) => (
            <tr key={idx} className="border-t border-slate-700">
              <td className="p-2">{acc.customer_name}</td>
              <td className="p-2">{acc.bank}</td>
              <td className="p-2">{acc.branch}</td>
              <td className="p-2">{acc.status}</td>
              <td className="p-2">{acc.attack_type}</td>
              <td className="p-2">{acc.mitre_technique}</td>
              <td className="p-2 font-bold text-red-400">
                {acc.risk_score}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
