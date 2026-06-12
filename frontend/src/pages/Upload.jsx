import { useState } from 'react';
import { CloudUpload, FileText, Database, Sparkles } from 'lucide-react';
import { useResume } from '../context/ResumeContext';

function Upload() {
  const [resumeFile, setResumeFile] = useState(null);
  const [jdText, setJdText] = useState('');
  const [jdFile, setJdFile] = useState(null);
  const { analyzeResume, loading, error } = useResume();

  const handleDrop = (event) => {
    event.preventDefault();
    const file = event.dataTransfer.files[0];
    setResumeFile(file);
  };

  const handleAnalyze = async () => {
    if (!resumeFile) return;
    await analyzeResume({ resumeFile, jdText, jdFile });
  };

  return (
    <div className="rounded-3xl border border-slate-800/80 bg-slate-900/80 p-6 shadow-soft">
      <div className="mb-6 flex items-center justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.32em] text-cyan-300/80">Resume Upload</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">Upload & analyze</h2>
        </div>
        <CloudUpload className="h-8 w-8 text-cyan-300" />
      </div>

      <div
        className="mb-6 rounded-3xl border border-slate-800 bg-slate-950/80 p-6 text-center transition hover:border-cyan-400/30"
        onDrop={handleDrop}
        onDragOver={(e) => e.preventDefault()}
      >
        <FileText className="mx-auto mb-3 h-10 w-10 text-cyan-300" />
        <p className="font-semibold text-white">Drag & drop resume file</p>
        <p className="text-sm text-slate-400">PDF or DOCX accepted</p>
        <p className="mt-3 text-sm text-slate-500">{resumeFile ? resumeFile.name : 'No file selected yet'}</p>
      </div>

      <div className="mb-6 grid gap-4">
        <label className="block rounded-3xl border border-slate-800 bg-slate-950/80 p-4">
          <span className="text-sm text-slate-400">Job description text</span>
          <textarea
            rows="8"
            value={jdText}
            onChange={(e) => setJdText(e.target.value)}
            className="mt-3 w-full resize-none rounded-2xl border border-slate-800 bg-slate-900 px-4 py-3 text-slate-100 outline-none transition focus:border-cyan-400"
            placeholder="Paste the job description here"
          />
        </label>

        <label className="block rounded-3xl border border-slate-800 bg-slate-950/80 p-4">
          <span className="text-sm text-slate-400">Upload JD file</span>
          <input
            type="file"
            accept=".pdf,.docx,.txt"
            onChange={(e) => setJdFile(e.target.files[0] || null)}
            className="mt-3 w-full text-slate-100"
          />
        </label>
      </div>

      {error ? <div className="mb-4 rounded-2xl bg-red-500/10 p-4 text-sm text-red-200">{error}</div> : null}

      <button
        type="button"
        disabled={!resumeFile || loading}
        onClick={handleAnalyze}
        className="inline-flex w-full items-center justify-center gap-2 rounded-3xl bg-cyan-400 px-5 py-3 text-base font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {loading ? 'Analyzing...' : 'Analyze Resume'}
      </button>

      <div className="mt-8 grid gap-4 rounded-3xl border border-slate-800 bg-slate-950/80 p-5">
        <div className="flex items-center gap-3 text-slate-300">
          <Database className="h-5 w-5 text-cyan-300" />
          <span>Resume parsing</span>
        </div>
        <p className="text-sm text-slate-400">Extracts keywords, skills, experience, education and ATS signals.</p>
      </div>

      <div className="mt-4 grid gap-4 rounded-3xl border border-slate-800 bg-slate-950/80 p-5">
        <div className="flex items-center gap-3 text-slate-300">
          <Sparkles className="h-5 w-5 text-cyan-300" />
          <span>Professional evaluation</span>
        </div>
        <p className="text-sm text-slate-400">Visual dashboard with risks, strengths, and improvement suggestions.</p>
      </div>
    </div>
  );
}

export default Upload;
