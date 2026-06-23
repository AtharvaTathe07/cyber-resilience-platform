async function getThreats() {
  const res = await fetch(
    "https://cyber-resilience-backend.onrender.com/api/threats",
    {
      cache: "no-store",
    }
  );

  return res.json();
}

export default async function ThreatIntelligencePanel() {
  const data = await getThreats();

  return (
    <div className="bg-slate-900 border border-red-500/20 rounded-xl p-6 mt-8">

      <h2 className="text-2xl font-bold text-red-400 mb-4">
        Live Threat Intelligence
      </h2>

      <div className="grid md:grid-cols-3 gap-4 mb-6">

        <div className="bg-slate-950 p-4 rounded">
          <div className="text-slate-400">
            CISA KEV Count
          </div>
          <div className="text-4xl font-bold text-red-400">
            {data.cisa_kev_count}
          </div>
        </div>

        <div className="bg-slate-950 p-4 rounded">
          <div className="text-slate-400">
            NVD CVEs
          </div>
          <div className="text-4xl font-bold text-cyan-400">
            {data.nvd_total_results}
          </div>
        </div>

        <div className="bg-slate-950 p-4 rounded">
          <div className="text-slate-400">
            MITRE ATT&CK
          </div>
          <div className="text-4xl font-bold text-yellow-400">
            {data.mitre_attack_mapping.length}
          </div>
        </div>

      </div>

      <div className="space-y-4">

        {data.latest_cisa_vulnerabilities.map((v:any) => (
          <div
            key={v.cveID}
            className="border border-red-500/20 rounded-lg p-4"
          >
            <div className="font-bold text-red-400">
              {v.cveID}
            </div>

            <div className="text-white">
              {v.vulnerabilityName}
            </div>

            <div className="text-slate-400">
              {v.vendorProject}
            </div>
          </div>
        ))}

      </div>

    </div>
  );
}
