export default function HeroBanner() {
  return (
    <div className="mb-8 rounded-3xl border border-cyan-500/30 bg-gradient-to-r from-slate-950 via-slate-900 to-black p-8 shadow-2xl">
      <div className="flex flex-col gap-4">
        <div className="text-cyan-400 font-semibold tracking-widest uppercase">
          Cyber Digital Twin + AI Attack & Recovery Simulator
        </div>

        <h1 className="text-5xl font-bold text-white">
          Cyber Resilience Command Center
        </h1>

        <p className="text-slate-300 text-lg max-w-4xl">
          Before an attack happens, know exactly what will break,
          how much it will cost, and how to recover.
        </p>

        <div className="flex flex-wrap gap-3 mt-4">
          <div className="rounded-lg bg-cyan-500/20 px-4 py-2 text-cyan-300">
            AI Powered
          </div>

          <div className="rounded-lg bg-red-500/20 px-4 py-2 text-red-300">
            MITRE ATT&CK
          </div>

          <div className="rounded-lg bg-green-500/20 px-4 py-2 text-green-300">
            Recovery Simulation
          </div>

          <div className="rounded-lg bg-yellow-500/20 px-4 py-2 text-yellow-300">
            Banking Digital Twin
          </div>
        </div>
      </div>
    </div>
  );
}
