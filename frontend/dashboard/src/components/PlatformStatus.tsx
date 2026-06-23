export default function PlatformStatus() {
const services = [
{ name: "API Gateway", port: 8000 },
{ name: "Scoring Engine", port: 8001 },
{ name: "Attack Intelligence", port: 8002 },
{ name: "Human Risk Engine", port: 8003 },
{ name: "Simulation Engine", port: 8004 },
{ name: "Account Monitoring", port: 8005 },
];

return ( <div className="bg-slate-900 border border-cyan-500/20 rounded-xl p-6 mt-8"> <h2 className="text-2xl font-bold text-cyan-400 mb-4">
Platform Services </h2>

  <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
    {services.map((service) => (
      <div
        key={service.port}
        className="bg-slate-800 border border-cyan-500/20 rounded-lg p-4"
      >
        <div className="text-white font-semibold">
          {service.name}
        </div>

        <div className="text-green-400 font-bold mt-2">
          ONLINE
        </div>

        <div className="text-slate-400 text-sm">
          Port {service.port}
        </div>
      </div>
    ))}
  </div>
</div>

);
}
