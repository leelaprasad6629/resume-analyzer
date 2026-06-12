import { BarChart3 } from 'lucide-react';

const sections = [
  { key: 'formatting', label: 'Formatting' },
  { key: 'keywords', label: 'Keywords' },
  { key: 'skills', label: 'Skills' },
  { key: 'experience', label: 'Experience' },
  { key: 'education', label: 'Education' },
  { key: 'impact', label: 'Impact' },
];

function SectionScores({ scores }) {
  return (
    <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
      <div className="mb-6 flex items-center justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">Section Scores</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">ATS section breakdown</h2>
        </div>
        <BarChart3 className="h-8 w-8 text-cyan-300" />
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {sections.map((section) => (
          <div key={section.key} className="rounded-3xl border border-slate-800 bg-slate-950/80 p-5">
            <div className="flex items-center justify-between gap-3">
              <p className="text-sm text-slate-400">{section.label}</p>
              <p className="text-lg font-semibold text-white">{scores[section.key]}%</p>
            </div>
            <div className="mt-4 h-3 overflow-hidden rounded-full bg-slate-800">
              <div
                className="h-full rounded-full bg-gradient-to-r from-cyan-400 to-sky-500"
                style={{ width: `${scores[section.key]}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default SectionScores;
