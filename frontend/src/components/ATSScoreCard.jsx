import { Activity, ShieldCheck, Sparkles } from 'lucide-react';
import { RadialBar, RadialBarChart, ResponsiveContainer } from 'recharts';

function ATSScoreCard({ report, loading }) {
  const data = [{ name: 'ATS', value: report.ats_score, fill: '#22d3ee' }];

  return (
    <div className="rounded-3xl border border-slate-800 bg-gradient-to-br from-slate-900 to-slate-950 p-6 shadow-soft">
      <div className="mb-6 flex items-center justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">ATS Score</p>
          <h2 className="mt-2 text-3xl font-semibold text-white">Resume performance</h2>
        </div>
        <Sparkles className="h-8 w-8 text-cyan-300" />
      </div>

      <div className="flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
        <div className="h-[260px] w-full max-w-[320px] rounded-[2rem] bg-slate-950/90 p-4">
          <ResponsiveContainer width="100%" height="100%">
            <RadialBarChart innerRadius="70%" outerRadius="100%" data={data} startAngle={180} endAngle={-180}>
              <RadialBar
                minAngle={15}
                background
                clockWise
                dataKey="value"
                cornerRadius={10}
              />
            </RadialBarChart>
          </ResponsiveContainer>
          <div className="mt-[-120px] text-center text-white">
            <p className="text-6xl font-semibold">{report.ats_score}</p>
            <p className="text-slate-400">out of 100</p>
          </div>
        </div>

        <div className="space-y-4 flex-1">
          <div className="rounded-3xl border border-slate-800 bg-slate-950/90 p-5">
            <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">Grade</p>
            <p className="mt-3 text-3xl font-semibold text-white">{report.grade}</p>
            <p className="mt-2 text-sm text-slate-400">A grade based on skill, keyword, experience, education, formatting and impact.</p>
          </div>
          <div className="rounded-3xl border border-slate-800 bg-slate-950/90 p-5">
            <div className="flex items-center gap-3 text-slate-300">
              <ShieldCheck className="h-5 w-5 text-cyan-300" />
              <p className="text-sm uppercase tracking-[0.3em]">AI summary</p>
            </div>
            <p className="mt-4 text-slate-300">{report.summary}</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ATSScoreCard;
