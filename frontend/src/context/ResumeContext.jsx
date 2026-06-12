import { createContext, useContext, useState } from 'react';
import axios from 'axios';

const ResumeContext = createContext(null);

export function ResumeProvider({ children }) {
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const analyzeResume = async ({ resumeFile, jdText, jdFile }) => {
    setLoading(true);
    setError(null);
    const formData = new FormData();
    formData.append('resume_file', resumeFile);
    if (jdText) formData.append('jd_text', jdText);
    if (jdFile) formData.append('jd_file', jdFile);

    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';
      const { data } = await axios.post(`${apiUrl}/analyze`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      setReport(data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Failed to analyze resume');
      setReport(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <ResumeContext.Provider value={{ report, loading, error, analyzeResume }}>
      {children}
    </ResumeContext.Provider>
  );
}

export function useResume() {
  const context = useContext(ResumeContext);
  if (!context) {
    throw new Error('useResume must be used inside ResumeProvider');
  }
  return context;
}
