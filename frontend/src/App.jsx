import Upload from './pages/Upload';
import Dashboard from './pages/Dashboard';

function App() {
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 px-6 py-8">
      <div className="mx-auto max-w-[1440px]">
        <header className="mb-8 flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm uppercase tracking-[0.3em] text-cyan-300/80">AI Resume ATS Analyzer</p>
            <h1 className="mt-3 text-4xl font-semibold text-white">Enterprise-style resume scorecard</h1>
            <p className="mt-2 text-slate-300 max-w-2xl">
              Upload a resume, paste a job description, and get a polished ATS analysis dashboard with recommendations and scores.
            </p>
          </div>
        </header>

        <div className="grid gap-6 xl:grid-cols-[380px_1fr]">
          <Upload />
          <Dashboard />
        </div>
      </div>
    </div>
  );
}

export default App;
