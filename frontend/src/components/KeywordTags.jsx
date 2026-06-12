import { Tag } from 'lucide-react';

function KeywordTags({ title, tags, positive = false }) {
  return (
    <div className="rounded-3xl border border-slate-800 bg-slate-950/80 p-5">
      <div className="mb-4 flex items-center gap-2 text-slate-300">
        <Tag className="h-4 w-4 text-cyan-300" />
        <p className="font-semibold text-white">{title}</p>
      </div>
      <div className="flex flex-wrap gap-3">
        {tags.length ? (
          tags.map((tag, index) => (
            <span
              key={index}
              className={`rounded-full border px-3 py-2 text-sm ${positive ? 'border-emerald-500/40 bg-emerald-500/10 text-emerald-200' : 'border-slate-700 bg-slate-900/90 text-slate-300'}`}
            >
              {tag}
            </span>
          ))
        ) : (
          <p className="text-sm text-slate-500">No keywords detected.</p>
        )}
      </div>
    </div>
  );
}

export default KeywordTags;
