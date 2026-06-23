async function getTopology() {
  const res = await fetch(
    "https://cyber-resilience-backend.onrender.com/api/topology",
    {
      cache: "no-store",
    }
  );

  return res.json();
}

export default async function DigitalTwinCenter() {

  const topology = await getTopology();

  const branches = topology.branches;

  const assets = branches.reduce(
    (acc:number,b:any)=>acc+b.assets,
    0
  );

  return (
    <div className="bg-slate-950 border border-cyan-500/20 rounded-xl p-6 mt-8">

      <h2 className="text-3xl font-bold text-cyan-400 mb-6">
        Digital Twin Command Center
      </h2>

      <div className="grid md:grid-cols-3 gap-4">

        <div className="bg-slate-900 p-4 rounded">
          <div className="text-slate-400">
            Branches
          </div>

          <div className="text-4xl font-bold">
            {branches.length}
          </div>
        </div>

        <div className="bg-slate-900 p-4 rounded">
          <div className="text-slate-400">
            Total Assets
          </div>

          <div className="text-4xl font-bold">
            {assets}
          </div>
        </div>

        <div className="bg-slate-900 p-4 rounded">
          <div className="text-slate-400">
            Critical Sites
          </div>

          <div className="text-4xl font-bold text-red-400">
            {
              branches.filter(
                (b:any)=>
                  b.criticality==="Critical"
              ).length
            }
          </div>
        </div>

      </div>

    </div>
  );
}
