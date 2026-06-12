import { Sparkles } from 'lucide-react';

function Recommendations({ recommendations }) {
  return (
    <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
      <div className="mb-6 flex items-center justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">Recommendations</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">Actionable next steps</h2>
        </div>
        <Sparkles className="h-8 w-8 text-cyan-300" />
      </div>
      <div className="space-y-4">
        {recommendations.map((item, index) => (
          <div key={index} className="rounded-3xl border border-slate-800 bg-slate-950/90 p-4 text-slate-300">
            <p>{item}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Recommendations;
