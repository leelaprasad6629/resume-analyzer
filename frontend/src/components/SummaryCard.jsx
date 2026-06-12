import { BarChart3 } from 'lucide-react';

function SummaryCard({ summary }) {
  return (
    <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
      <div className="mb-6 flex items-center justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">AI summary</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">What the resume says</h2>
        </div>
        <BarChart3 className="h-8 w-8 text-cyan-300" />
      </div>
      <p className="text-slate-300 leading-7">{summary}</p>
    </div>
  );
}

export default SummaryCard;
