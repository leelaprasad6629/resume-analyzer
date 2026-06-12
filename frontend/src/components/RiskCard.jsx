import { AlertTriangle, ShieldAlert } from 'lucide-react';

function RiskCard({ risks }) {
  return (
    <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
      <div className="mb-6 flex items-center justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">ATS risks</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">Opportunity alerts</h2>
        </div>
        <AlertTriangle className="h-8 w-8 text-cyan-300" />
      </div>
      <div className="space-y-4">
        {risks.map((risk, index) => (
          <div key={index} className="rounded-3xl border border-slate-800 bg-slate-950/80 p-5">
            <div className="flex items-center justify-between gap-3">
              <div>
                <p className="font-semibold text-white">{risk.title}</p>
                <p className="mt-1 text-sm text-slate-400">{risk.severity} severity</p>
              </div>
              <span className={`rounded-full px-3 py-1 text-xs font-semibold ${risk.severity === 'High' ? 'bg-red-500/15 text-red-300' : risk.severity === 'Medium' ? 'bg-amber-500/15 text-amber-300' : 'bg-emerald-500/15 text-emerald-300'}`}>
                {risk.severity}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default RiskCard;
