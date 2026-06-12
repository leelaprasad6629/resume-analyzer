import { useResume } from '../context/ResumeContext';
import ATSScoreCard from '../components/ATSScoreCard';
import SummaryCard from '../components/SummaryCard';
import SectionScores from '../components/SectionScores';
import RiskCard from '../components/RiskCard';
import KeywordTags from '../components/KeywordTags';
import Recommendations from '../components/Recommendations';

function Dashboard() {
  const { report, loading } = useResume();

  if (!report) {
    return (
      <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
        <div className="text-slate-300">Upload a resume and paste the job description to generate a modern ATS dashboard.</div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="grid gap-6 xl:grid-cols-[420px_1fr]">
        <ATSScoreCard report={report} loading={loading} />
        <SummaryCard summary={report.summary} />
      </div>

      <SectionScores scores={report.section_scores} />

      <div className="grid gap-6 xl:grid-cols-[1fr_375px]">
        <div className="space-y-6">
          <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
            <div className="mb-5 flex items-center justify-between">
              <div>
                <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">Keyword intelligence</p>
                <h2 className="mt-2 text-xl font-semibold text-white">Strong & missing keywords</h2>
              </div>
            </div>
            <div className="grid gap-6">
              <KeywordTags title="Strong Keywords" tags={report.strong_keywords} positive />
              <KeywordTags title="Missing Keywords" tags={report.missing_keywords} />
            </div>
          </div>

          <Recommendations recommendations={report.recommendations} />
        </div>

        <div className="space-y-6">
          <RiskCard risks={report.risks} />
          <div className="rounded-3xl border border-slate-800 bg-slate-900/80 p-6 shadow-soft">
            <p className="text-xs uppercase tracking-[0.3em] text-cyan-300/80">Resume extract</p>
            <div className="mt-5 space-y-3 text-sm text-slate-300">
              <div>
                <p className="font-semibold text-white">Skills</p>
                <p>{report.resume_extract.skills.join(', ') || 'No skills detected'}</p>
              </div>
              <div>
                <p className="font-semibold text-white">Education</p>
                <p>{report.resume_extract.education.join(', ') || 'No education detected'}</p>
              </div>
              <div>
                <p className="font-semibold text-white">Certifications</p>
                <p>{report.resume_extract.certifications.join(', ') || 'No certifications detected'}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
