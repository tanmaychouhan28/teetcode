import React, { useState, useEffect } from 'react';
import { CodeEditor } from './CodeEditor';
import {
  Play,
  Send,
  RotateCcw,
  CheckCircle2,
  AlertTriangle,
  Clock,
  ChevronLeft,
  ChevronRight,
  Terminal,
  FileCode,
  Layers,
  HelpCircle,
  Check,
  Code2,
  Copy,
  Tag
} from 'lucide-react';
import { ProblemDetail, ProblemListItem, CodeRunResponse } from '../types';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { COMPANIES, CompanyFilter, CompanyName, getCompanyTheme } from '../utils/companyTheme';

interface ProblemWorkspaceProps {
  slug: string;
  onSelectProblem?: (slug: string, company?: CompanyName) => void;
  onCompanyChange?: (company: CompanyFilter) => void;
}

export const ProblemWorkspace: React.FC<ProblemWorkspaceProps> = ({
  slug,
  onSelectProblem,
  onCompanyChange
}) => {
  const { refreshUser } = useAuth();
  const [currentSlug, setCurrentSlug] = useState<string>(slug || 'remove-duplicates-from-sorted-array');
  const [problem, setProblem] = useState<ProblemDetail | null>(null);
  const [problemCatalog, setProblemCatalog] = useState<ProblemListItem[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [loadError, setLoadError] = useState<boolean>(false);

  // Editor State
  const [language, setLanguage] = useState<string>('python');
  const [code, setCode] = useState<string>('');
  const [leftTab, setLeftTab] = useState<'description' | 'editorial' | 'submissions'>('description');
  const [rightBottomTab, setRightBottomTab] = useState<'testcase' | 'result'>('testcase');
  const [fontSize, setFontSize] = useState<number>(() => Number(localStorage.getItem('teetcode_font_size')) || 13);
  const [tabSize] = useState<number>(() => Number(localStorage.getItem('teetcode_tab_size')) || 4);
  const [isCopied, setIsCopied] = useState<boolean>(false);

  // Practice Timer
  const [timerSeconds, setTimerSeconds] = useState<number>(0);
  const [isTimerRunning, setIsTimerRunning] = useState<boolean>(false);

  // Execution & Submissions
  const [isRunning, setIsRunning] = useState<boolean>(false);
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false);
  const [runResult, setRunResult] = useState<CodeRunResponse | null>(null);
  const [activeTestCaseIndex, setActiveTestCaseIndex] = useState<number>(0);
  const [customTestCase, setCustomTestCase] = useState<string>('');
  const [isCustomMode, setIsCustomMode] = useState<boolean>(false);
  const [submissionsList, setSubmissionsList] = useState<any[]>([]);
  const [selectedSub, setSelectedSub] = useState<any | null>(null);
  const [unlockedHintLevel, setUnlockedHintLevel] = useState<number>(0);

  useEffect(() => {
    if (slug) {
      setCurrentSlug(slug);
    }
  }, [slug]);

  useEffect(() => {
    api.getProblems({ sort: 'section' }).then((list) => {
      if (list && list.length > 0) {
        setProblemCatalog(list);
      }
    });
  }, []);

  useEffect(() => {
    let interval: ReturnType<typeof setInterval> | null = null;
    if (isTimerRunning) {
      interval = setInterval(() => {
        setTimerSeconds((prev) => prev + 1);
      }, 1000);
    }
    return () => {
      if (interval) clearInterval(interval);
    };
  }, [isTimerRunning]);

  useEffect(() => {
    const fetchDetail = async () => {
      setLoading(true);
      setLoadError(false);
      const data = await api.getProblem(currentSlug);
      if (!data) {
        setProblem(null);
        setLoadError(true);
        setLoading(false);
        return;
      }
      setProblem(data);
      if (onCompanyChange && COMPANIES.includes(data.company as CompanyName)) {
        onCompanyChange(data.company as CompanyName);
      }
      const defaultCode = data.starter_code[language] || data.starter_code['python'] || '';
      setCode(defaultCode);
      setRunResult(null);
      setUnlockedHintLevel(0);
      setActiveTestCaseIndex(0);
      setIsCustomMode(false);
      setRightBottomTab('testcase');
      setSelectedSub(null);
      setLoading(false);
    };
    fetchDetail();
  }, [currentSlug]);

  useEffect(() => {
    if (leftTab === 'submissions' && problem) {
      api.getSubmissions(problem.id).then(setSubmissionsList);
    }
  }, [leftTab, problem]);

  const handleProblemChange = (newSlug: string) => {
    setCurrentSlug(newSlug);
    if (onSelectProblem) {
      const target = problemCatalog.find((p) => p.slug === newSlug);
      onSelectProblem(newSlug, target?.company as CompanyName | undefined);
    }
  };

  const currentIndex = problemCatalog.findIndex((p) => p.slug === currentSlug);
  const prevProblem = currentIndex > 0 ? problemCatalog[currentIndex - 1] : null;
  const nextProblem = currentIndex >= 0 && currentIndex < problemCatalog.length - 1 ? problemCatalog[currentIndex + 1] : null;

  const handleLanguageChange = (newLang: string) => {
    setLanguage(newLang);
    if (problem && problem.starter_code[newLang]) {
      setCode(problem.starter_code[newLang]);
    }
  };

  const handleResetCode = () => {
    if (problem && problem.starter_code[language]) {
      setCode(problem.starter_code[language]);
    }
  };

  const handleCopyCode = () => {
    navigator.clipboard.writeText(code);
    setIsCopied(true);
    setTimeout(() => setIsCopied(false), 2000);
  };

  const handleRunCode = async () => {
    if (!problem) return;
    setIsRunning(true);
    setRightBottomTab('result');
    const res = await api.runCode(problem.id, language, code, isCustomMode ? customTestCase : undefined);
    setRunResult(res);
    setIsRunning(false);
  };

  const handleSubmitCode = async () => {
    if (!problem) return;
    setIsSubmitting(true);
    setRightBottomTab('result');
    const res = await api.submitCode(problem.id, language, code);
    setRunResult(res.execution);
    setIsSubmitting(false);
    setLeftTab('submissions');
    const updatedSubs = await api.getSubmissions(problem.id);
    setSubmissionsList(updatedSubs);
    if (updatedSubs.length > 0) {
      const matched = res.submission_id
        ? updatedSubs.find((s) => s.id === res.submission_id) || updatedSubs[0]
        : updatedSubs[0];
      setSelectedSub(matched);
    }
    refreshUser();
  };

  const formatTimer = (secs: number) => {
    const mins = Math.floor(secs / 60);
    const remaining = secs % 60;
    return `${mins.toString().padStart(2, '0')}:${remaining.toString().padStart(2, '0')}`;
  };

  if (loading) {
    return (
      <div className="h-[calc(100vh-50px)] flex items-center justify-center bg-[#1A1A1A] font-mono text-xs text-[#A1A1AA]">
        <div className="flex items-center gap-3">
          <div className="w-5 h-5 border-2 border-[#FFA116] border-t-transparent rounded-full animate-spin" />
          <span>Loading Workspace...</span>
        </div>
      </div>
    );
  }

  if (loadError || !problem) {
    return (
      <div className="h-[calc(100vh-50px)] flex flex-col items-center justify-center bg-[#1A1A1A] font-mono text-xs text-[#A1A1AA] gap-3">
        <p>Could not load problem "{currentSlug}". Ensure backend is running.</p>
        {problemCatalog[0] && (
          <button
            onClick={() => handleProblemChange(problemCatalog[0].slug)}
            className="px-4 py-2 rounded bg-[#FFA116] text-black font-bold"
          >
            Open 1. {problemCatalog[0].title}
          </button>
        )}
      </div>
    );
  }

  const diffBadgeColor =
    problem.difficulty === 'Easy' ? 'text-[#00B8A3] bg-[#00B8A3]/10 border-[#00B8A3]/30' :
    problem.difficulty === 'Medium' ? 'text-[#FFA116] bg-[#FFA116]/10 border-[#FFA116]/30' :
    'text-[#FF375F] bg-[#FF375F]/10 border-[#FF375F]/30';

  const visibleTestCases = problem.test_cases.filter((tc) => !tc.is_hidden);
  const displayedTestCases = visibleTestCases.length > 0 ? visibleTestCases : problem.test_cases;
  const activeTestCase = displayedTestCases[activeTestCaseIndex] || displayedTestCases[0];

  const seqNumberMap: Record<string, number> = {};
  COMPANIES.forEach((comp) => {
    problemCatalog
      .filter((p) => p.company === comp)
      .forEach((p, idx) => {
        seqNumberMap[p.slug] = idx + 1;
      });
  });
  const currentSeqNum = seqNumberMap[problem.slug] || problem.id;
  const companyTheme = getCompanyTheme(problem.company);

  return (
    <div className="min-h-[calc(100vh-48px)] lg:h-[calc(100vh-48px)] flex flex-col bg-[#1A1A1A] text-[#EFF1F6] lg:overflow-hidden select-none">
      {/* TOP TOOLBAR */}
      <div className="h-10 bg-[#262626] border-b border-[#333333] px-4 flex items-center justify-between shrink-0 gap-2">
        <div className="flex items-center gap-1.5 sm:gap-2 min-w-0">
          <button
            onClick={() => prevProblem && handleProblemChange(prevProblem.slug)}
            disabled={!prevProblem}
            className="w-7 h-7 inline-flex items-center justify-center rounded-md text-[#A1A1AA] hover:text-white hover:bg-[#333333] disabled:opacity-30 disabled:hover:bg-transparent transition-colors shrink-0"
            title={prevProblem ? `Previous: ${seqNumberMap[prevProblem.slug]}. ${prevProblem.title}` : 'First problem'}
          >
            <ChevronLeft size={16} />
          </button>

          <select
            value={currentSlug}
            onChange={(e) => handleProblemChange(e.target.value)}
            className={`h-7 py-0 px-2.5 max-w-[220px] sm:max-w-xs bg-[#2A2A2A] border border-[#3C3C3C] hover:border-[#4A4A4A] rounded-md text-xs font-semibold text-white focus:outline-none cursor-pointer truncate ${companyTheme.inputFocusBorderClass}`}
          >
            {COMPANIES.map((comp) => {
              const opts = problemCatalog.filter((p) => p.company === comp);
              if (opts.length === 0) return null;
              return (
                <optgroup key={comp} label={comp}>
                  {opts.map((p, idx) => (
                    <option key={p.slug} value={p.slug}>
                      {idx + 1}. {p.title} ({p.difficulty})
                    </option>
                  ))}
                </optgroup>
              );
            })}
          </select>

          <button
            onClick={() => nextProblem && handleProblemChange(nextProblem.slug)}
            disabled={!nextProblem}
            className="w-7 h-7 inline-flex items-center justify-center rounded-md text-[#A1A1AA] hover:text-white hover:bg-[#333333] disabled:opacity-30 disabled:hover:bg-transparent transition-colors shrink-0"
            title={nextProblem ? `Next: ${seqNumberMap[nextProblem.slug]}. ${nextProblem.title}` : 'Last problem'}
          >
            <ChevronRight size={16} />
          </button>

          <div className="hidden md:inline-flex h-7 items-center gap-1.5 ml-2 px-2.5 rounded-md bg-[#1E1E1E] border border-[#3C3C3C] text-xs font-mono text-[#A1A1AA] leading-none">
            <Clock size={12} className="text-[#FFA116]" />
            <span>{formatTimer(timerSeconds)}</span>
            <button
              onClick={() => setIsTimerRunning(!isTimerRunning)}
              className="text-[10px] text-[#00B8A3] hover:underline ml-1 font-bold cursor-pointer"
            >
              {isTimerRunning ? 'Pause' : 'Start'}
            </button>
            {timerSeconds > 0 && (
              <button
                onClick={() => { setTimerSeconds(0); setIsTimerRunning(false); }}
                className="text-[10px] text-[#858585] hover:text-white cursor-pointer"
              >
                Reset
              </button>
            )}
          </div>
        </div>

        <div className="flex items-center gap-2 shrink-0">
          <button
            onClick={handleRunCode}
            disabled={isRunning || isSubmitting}
            className="h-7 inline-flex items-center gap-1.5 px-3.5 rounded-md bg-[#2C2C2C] hover:bg-[#383838] border border-[#3E3E3E] text-xs font-semibold text-white transition-colors disabled:opacity-50 cursor-pointer leading-none"
          >
            <Play size={13} className="text-[#00B8A3] fill-[#00B8A3]" />
            <span>{isRunning ? 'Running...' : 'Run'}</span>
          </button>

          <button
            onClick={handleSubmitCode}
            disabled={isRunning || isSubmitting}
            className="h-7 inline-flex items-center gap-1.5 px-4 rounded-md bg-[#2CBB5D] hover:bg-[#26A653] active:bg-[#1E8A42] text-xs font-bold text-white transition-colors disabled:opacity-50 shadow-sm cursor-pointer leading-none"
          >
            <Send size={13} />
            <span>{isSubmitting ? 'Evaluating...' : 'Submit'}</span>
          </button>
        </div>
      </div>

      {/* SPLIT WORKSPACE */}
      <div className="flex-1 grid grid-cols-1 lg:grid-cols-12 lg:overflow-hidden">
        {/* LEFT PANE */}
        <div className="lg:col-span-5 bg-[#1F1F1F] border-b lg:border-b-0 lg:border-r border-[#333333] flex flex-col lg:overflow-hidden">
          <div className="h-9 bg-[#262626] border-b border-[#333333] px-2 flex items-center gap-1 overflow-x-auto shrink-0 scrollbar-none">
            <button
              onClick={() => setLeftTab('description')}
              className={`h-9 px-3 text-xs font-medium transition-colors inline-flex items-center gap-1.5 border-b-2 cursor-pointer shrink-0 ${
                leftTab === 'description'
                  ? `bg-[#1F1F1F] text-white font-semibold ${companyTheme.workspaceTabBorderClass}`
                  : 'border-transparent text-[#A1A1AA] hover:text-white hover:bg-[#2A2A2A]'
              }`}
            >
              <FileCode size={13} className={companyTheme.workspaceTabTextClass} />
              <span>Description</span>
            </button>

            <button
              onClick={() => setLeftTab('editorial')}
              className={`h-9 px-3 text-xs font-medium transition-colors inline-flex items-center gap-1.5 border-b-2 cursor-pointer shrink-0 ${
                leftTab === 'editorial'
                  ? `bg-[#1F1F1F] text-white font-semibold ${companyTheme.workspaceTabBorderClass}`
                  : 'border-transparent text-[#A1A1AA] hover:text-white hover:bg-[#2A2A2A]'
              }`}
            >
              <HelpCircle size={13} className="text-[#00B8A3]" />
              <span>Hints</span>
              {problem.hints.length > 0 && (
                <span className="text-[10px] px-1 py-0.2 rounded bg-[#333333] text-[#A1A1AA] font-mono leading-none">
                  {problem.hints.length}
                </span>
              )}
            </button>

            <button
              onClick={() => setLeftTab('submissions')}
              className={`h-9 px-3 text-xs font-medium transition-colors inline-flex items-center gap-1.5 border-b-2 cursor-pointer shrink-0 ${
                leftTab === 'submissions'
                  ? `bg-[#1F1F1F] text-white font-semibold ${companyTheme.workspaceTabBorderClass}`
                  : 'border-transparent text-[#A1A1AA] hover:text-white hover:bg-[#2A2A2A]'
              }`}
            >
              <Layers size={13} />
              <span>Submissions</span>
            </button>
          </div>

          <div className="flex-1 overflow-y-auto p-4 sm:p-5 text-[#EFF1F6] select-text">
            {leftTab === 'description' && (
              <div className="space-y-5">
                <div>
                  <div className="flex items-start justify-between gap-3">
                    <h1 className="text-xl font-bold text-white tracking-tight">
                      <span>{currentSeqNum}. {problem.title}</span>
                    </h1>
                    <span
                      className="text-[10px] font-mono text-[#71717A] px-1.5 py-0.5 rounded bg-[#262626] border border-[#333333] shrink-0 mt-1"
                      title={`LeetCode #${problem.leetcode_id}`}
                    >
                      LC {problem.leetcode_id}
                    </span>
                  </div>

                  <div className="flex flex-wrap items-center gap-2 mt-3">
                    <span className={`text-xs font-medium px-2.5 py-0.5 rounded-full border ${diffBadgeColor}`}>
                      {problem.difficulty}
                    </span>
                    <span className={`text-xs font-mono px-2.5 py-0.5 rounded-full border ${companyTheme.badgeClass}`}>
                      {problem.company}
                    </span>
                    {problem.topics.map((t) => (
                      <span key={t} className="text-[11px] px-2 py-0.5 rounded-full bg-[#2A2A2A] border border-[#3C3C3C] text-[#A1A1AA]">
                        {t}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="text-xs leading-relaxed text-[#D1D5DB] space-y-3 font-sans whitespace-pre-line">
                  {problem.description}
                </div>

                <div className="space-y-4 pt-2">
                  <h3 className="text-xs font-bold text-white uppercase tracking-wider font-mono">
                    Examples
                  </h3>
                  {problem.examples.map((ex, idx) => (
                    <div key={idx} className="p-3.5 bg-[#262626] border border-[#3C3C3C] rounded-lg space-y-2 text-xs font-mono">
                      <div className="font-bold text-white">Example {idx + 1}:</div>
                      <div className="space-y-1">
                        <div>
                          <strong className="text-[#A1A1AA]">Input: </strong>
                          <span className="text-[#EFF1F6] break-all">{ex.input}</span>
                        </div>
                        <div>
                          <strong className="text-[#A1A1AA]">Output: </strong>
                          <span className="text-[#00B8A3] font-bold break-all">{ex.output}</span>
                        </div>
                        {ex.explanation && (
                          <div>
                            <strong className="text-[#A1A1AA]">Explanation: </strong>
                            <span className="text-[#D1D5DB]">{ex.explanation}</span>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                </div>

                <div className="space-y-2 pt-2">
                  <h3 className="text-xs font-bold text-white uppercase tracking-wider font-mono">
                    Constraints
                  </h3>
                  <ul className="list-disc list-inside space-y-1 text-xs font-mono text-[#D1D5DB]">
                    {problem.constraints.map((c, idx) => (
                      <li key={idx} className="pl-1">
                        <code>{c}</code>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="pt-4 border-t border-[#333333] flex items-center gap-2 text-xs text-[#858585]">
                  <Tag size={12} style={{ color: companyTheme.accentHex }} />
                  <span>Section:</span>
                  <span className="text-[#EFF1F6] font-semibold">{problem.company}</span>
                </div>
              </div>
            )}

            {leftTab === 'editorial' && (
              <div className="space-y-4">
                <div className="border-b border-[#333333] pb-3">
                  <h2 className="text-sm font-bold text-white font-mono uppercase tracking-wider flex items-center gap-2">
                    <HelpCircle size={15} className="text-[#00B8A3]" />
                    <span>Progressive Hints</span>
                  </h2>
                  <p className="text-xs text-[#A1A1AA] mt-1">
                    Unlock hints step by step when you need a nudge.
                  </p>
                </div>

                <div className="space-y-3">
                  {problem.hints.map((h) => {
                    const isUnlocked = unlockedHintLevel >= h.level;
                    return (
                      <div
                        key={h.level}
                        className={`p-3.5 border rounded-lg transition-all ${
                          isUnlocked
                            ? 'bg-[#262626] border-[#00B8A3]/40 shadow-sm'
                            : 'bg-[#202020] border-[#333333] opacity-85'
                        }`}
                      >
                        <div className="flex items-center justify-between gap-2">
                          <div className="flex items-center gap-2">
                            <span className={`text-[10px] font-mono px-2 py-0.5 rounded font-bold ${
                              isUnlocked ? 'bg-[#00B8A3]/20 text-[#00B8A3]' : 'bg-[#333333] text-[#858585]'
                            }`}>
                              Level {h.level}
                            </span>
                            <span className="text-xs font-semibold text-white">
                              {h.title}
                            </span>
                          </div>

                          {!isUnlocked && (
                            <button
                              onClick={() => setUnlockedHintLevel(Math.max(unlockedHintLevel, h.level))}
                              className="px-2.5 py-1 rounded bg-[#FFA116] text-black text-[11px] font-bold hover:bg-[#FFB03A] transition-colors cursor-pointer"
                            >
                              Unlock
                            </button>
                          )}
                        </div>

                        {isUnlocked ? (
                          <div className="mt-3 pt-2 border-t border-[#333333] text-xs text-[#EFF1F6] leading-relaxed font-sans">
                            {h.level === 5 ? (
                              <pre className="p-3 bg-[#1A1A1A] border border-[#3C3C3C] rounded overflow-x-auto font-mono text-[11px] text-[#A5D6FF]">
                                {h.content}
                              </pre>
                            ) : (
                              <p>{h.content}</p>
                            )}
                          </div>
                        ) : (
                          <p className="mt-2 text-[11px] text-[#858585] italic">
                            Hint locked. Click &quot;Unlock&quot; to reveal.
                          </p>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>
            )}

            {leftTab === 'submissions' && (
              <div className="space-y-4">
                <div className="border-b border-[#333333] pb-3 flex items-center justify-between">
                  <div>
                    <h2 className="text-sm font-bold text-white font-mono uppercase tracking-wider">
                      Recent Submissions
                    </h2>
                    <p className="text-xs text-[#A1A1AA] mt-1">
                      Execution history for {currentSeqNum}. {problem.title}
                    </p>
                  </div>
                  <button
                    onClick={() => api.getSubmissions(problem.id).then(setSubmissionsList)}
                    className="p-1.5 text-xs text-[#A1A1AA] hover:text-white rounded bg-[#2A2A2A] border border-[#3C3C3C] cursor-pointer"
                    title="Refresh submissions"
                  >
                    <RotateCcw size={12} />
                  </button>
                </div>

                {submissionsList.length === 0 ? (
                  <div className="p-6 bg-[#262626] border border-[#333333] rounded-xl text-center space-y-2">
                    <p className="text-xs text-[#A1A1AA]">No submissions yet for this problem.</p>
                    <p className="text-[11px] text-[#666666]">Write your solution and click Submit.</p>
                  </div>
                ) : (
                  <div className="space-y-2.5">
                    {submissionsList.map((sub, i) => {
                      const isAcc = sub.status === 'Accepted';
                      const review = sub.ai_review;
                      const bestTime = review?.best_time_complexity || problem.optimal_time_complexity;
                      const bestSpace = review?.best_space_complexity || problem.optimal_space_complexity;
                      const isSelected = selectedSub?.id === sub.id;
                      return (
                        <div
                          key={sub.id || i}
                          onClick={() => setSelectedSub(isSelected ? null : sub)}
                          className={`p-3 bg-[#262626] hover:bg-[#2A2A2A] border rounded-lg cursor-pointer transition-colors text-xs font-mono ${
                            isSelected ? 'border-[#FFA116]/60' : 'border-[#3C3C3C]'
                          }`}
                        >
                          <div className="flex items-center justify-between">
                            <div className="space-y-1">
                              <div className="flex items-center gap-2 flex-wrap">
                                <span className={`font-bold flex items-center gap-1 ${isAcc ? 'text-[#00B8A3]' : 'text-[#FF375F]'}`}>
                                  {isAcc ? <CheckCircle2 size={13} /> : <AlertTriangle size={13} />}
                                  <span>{sub.status}</span>
                                </span>
                                <span className="text-[10px] px-1.5 py-0.5 rounded bg-[#333333] text-[#A1A1AA] uppercase">
                                  {sub.language}
                                </span>
                                {review?.time_complexity && (
                                  <span
                                    className={`text-[10px] px-1.5 py-0.5 rounded border ${
                                      review.is_optimal
                                        ? 'bg-[#00B8A3]/10 text-[#00B8A3] border-[#00B8A3]/30'
                                        : 'bg-[#FFA116]/10 text-[#FFA116] border-[#FFA116]/30'
                                    }`}
                                  >
                                    {review.time_complexity}
                                  </span>
                                )}
                              </div>
                              <div className="text-[11px] text-[#858585]">
                                Runtime: {sub.execution_time_ms} ms • Passed {sub.passed_tests}/{sub.total_tests}
                              </div>
                            </div>
                            <span className="text-[#858585] text-[10px]">
                              {sub.created_at ? new Date(sub.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : ''}
                            </span>
                          </div>

                          {isSelected && (
                            <div className="mt-3 pt-3 border-t border-[#3A3A3A] space-y-3">
                              {/* Time & Space Complexity Comparison */}
                              <div className="p-3 rounded-lg bg-[#1A1A1A] border border-[#333333] space-y-2.5">
                                <div className="flex items-center justify-between">
                                  <span className="text-[11px] font-bold text-[#EFF1F6] uppercase tracking-wider">
                                    Complexity Analysis
                                  </span>
                                  {review && (
                                    <span
                                      className={`text-[10px] px-2 py-0.5 rounded font-semibold ${
                                        review.is_optimal
                                          ? 'bg-[#00B8A3]/15 text-[#00B8A3] border border-[#00B8A3]/30'
                                          : 'bg-[#FFA116]/15 text-[#FFA116] border border-[#FFA116]/30'
                                      }`}
                                    >
                                      {review.is_optimal ? 'Optimal Complexity' : 'Can Be Optimized'}
                                    </span>
                                  )}
                                </div>

                                <div className="grid grid-cols-2 gap-2">
                                  <div className="p-2 rounded bg-[#242424] border border-[#323232]">
                                    <div className="text-[10px] text-[#858585]">Your Time Complexity</div>
                                    <div className="text-sm font-bold text-white mt-0.5">
                                      {review?.time_complexity || '—'}
                                    </div>
                                  </div>
                                  <div className="p-2 rounded bg-[#242424] border border-[#00B8A3]/30">
                                    <div className="text-[10px] text-[#00B8A3]">Best Possible Time</div>
                                    <div className="text-sm font-bold text-[#00B8A3] mt-0.5">
                                      {bestTime}
                                    </div>
                                  </div>
                                  <div className="p-2 rounded bg-[#242424] border border-[#323232]">
                                    <div className="text-[10px] text-[#858585]">Your Space Complexity</div>
                                    <div className="text-xs font-semibold text-[#EFF1F6] mt-0.5">
                                      {review?.space_complexity || '—'}
                                    </div>
                                  </div>
                                  <div className="p-2 rounded bg-[#242424] border border-[#323232]">
                                    <div className="text-[10px] text-[#858585]">Best Possible Space</div>
                                    <div className="text-xs font-semibold text-[#A1A1AA] mt-0.5">
                                      {bestSpace}
                                    </div>
                                  </div>
                                </div>

                                {review?.reason && (
                                  <p className="text-[11px] font-sans text-[#A1A1AA] leading-relaxed">
                                    {review.reason}
                                  </p>
                                )}
                              </div>

                              {sub.code && (
                                <div className="space-y-2">
                                  <div className="flex items-center justify-between text-[11px] text-[#A1A1AA]">
                                    <span>Submitted Code</span>
                                    <button
                                      onClick={(e) => {
                                        e.stopPropagation();
                                        setLanguage(sub.language);
                                        setCode(sub.code);
                                      }}
                                      className="px-2 py-0.5 rounded bg-[#FFA116] text-black font-sans font-bold text-[10px] hover:bg-[#FFB03A] cursor-pointer"
                                    >
                                      Load into Editor
                                    </button>
                                  </div>
                                  <pre className="p-2.5 bg-[#1A1A1A] rounded text-[11px] text-[#EFF1F6] overflow-x-auto max-h-48 border border-[#333333]">
                                    {sub.code}
                                  </pre>
                                </div>
                              )}
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* RIGHT PANE */}
        <div className="lg:col-span-7 bg-[#1A1A1A] flex flex-col lg:overflow-hidden min-h-[540px]">
          <div className="h-10 bg-[#262626] border-b border-[#333333] px-3 flex items-center justify-between shrink-0">
            <div className="flex items-center gap-2">
              <Code2 size={14} className="text-[#FFA116]" />
              <select
                value={language}
                onChange={(e) => handleLanguageChange(e.target.value)}
                className="h-7 py-0 px-2.5 bg-[#2A2A2A] border border-[#3C3C3C] hover:border-[#4A4A4A] rounded-md text-xs font-semibold text-white focus:outline-none focus:border-[#FFA116] cursor-pointer"
              >
                <option value="python">Python 3</option>
                <option value="cpp">C++ (GCC)</option>
                <option value="java">Java 17</option>
              </select>
            </div>

            <div className="flex items-center gap-1.5 text-[#A1A1AA]">
              <button
                onClick={handleCopyCode}
                className="w-7 h-7 inline-flex items-center justify-center rounded-md hover:bg-[#333333] hover:text-white transition-colors cursor-pointer"
                title="Copy code"
              >
                {isCopied ? <Check size={14} className="text-[#00B8A3]" /> : <Copy size={14} />}
              </button>
              <button
                onClick={handleResetCode}
                className="w-7 h-7 inline-flex items-center justify-center rounded-md hover:bg-[#333333] hover:text-white transition-colors cursor-pointer"
                title="Reset to starter code"
              >
                <RotateCcw size={14} />
              </button>
              <select
                value={fontSize}
                onChange={(e) => setFontSize(Number(e.target.value))}
                className="h-7 py-0 px-2 bg-[#2A2A2A] border border-[#3C3C3C] rounded-md text-[11px] text-white focus:outline-none cursor-pointer"
                title="Font size"
              >
                <option value={12}>12px</option>
                <option value={13}>13px</option>
                <option value={14}>14px</option>
                <option value={16}>16px</option>
              </select>
            </div>
          </div>

          <div className="flex-1 bg-[#1E1E1E] min-h-[300px] overflow-hidden">
            <CodeEditor
              value={code}
              language={language}
              onChange={(val) => setCode(val)}
              fontSize={fontSize}
              tabSize={tabSize}
            />
          </div>

          {/* BOTTOM CONSOLE */}
          <div className="h-56 bg-[#202020] border-t border-[#333333] flex flex-col shrink-0">
            <div className="h-9 bg-[#262626] border-b border-[#333333] px-3 flex items-center justify-between shrink-0">
              <div className="flex items-center gap-1">
                <button
                  onClick={() => setRightBottomTab('testcase')}
                  className={`h-9 px-3 text-xs font-semibold transition-colors inline-flex items-center gap-1.5 border-b-2 leading-none cursor-pointer ${
                    rightBottomTab === 'testcase'
                      ? 'text-white border-[#FFA116] bg-[#202020]'
                      : 'border-transparent text-[#858585] hover:text-[#A1A1AA] hover:bg-[#252525]'
                  }`}
                >
                  <Terminal size={12} />
                  <span>Testcase</span>
                </button>

                <button
                  onClick={() => setRightBottomTab('result')}
                  className={`h-9 px-3 text-xs font-semibold transition-colors inline-flex items-center gap-1.5 border-b-2 leading-none cursor-pointer ${
                    rightBottomTab === 'result'
                      ? 'text-white border-[#FFA116] bg-[#202020]'
                      : 'border-transparent text-[#858585] hover:text-[#A1A1AA] hover:bg-[#252525]'
                  }`}
                >
                  <Play size={12} className="text-[#00B8A3]" />
                  <span>Test Result</span>
                  {runResult && (
                    <span className={`w-2 h-2 rounded-full ${runResult.status === 'Accepted' ? 'bg-[#00B8A3]' : 'bg-[#FF375F]'}`} />
                  )}
                </button>
              </div>
            </div>

            <div className="flex-1 overflow-y-auto p-3 text-xs font-mono select-text">
              {rightBottomTab === 'testcase' && (
                <div className="space-y-3">
                  <div className="flex items-center gap-1.5 flex-wrap">
                    {displayedTestCases.map((_tc, idx) => (
                      <button
                        key={idx}
                        onClick={() => { setIsCustomMode(false); setActiveTestCaseIndex(idx); }}
                        className={`px-2.5 py-1 rounded text-xs font-medium transition-colors cursor-pointer ${
                          !isCustomMode && activeTestCaseIndex === idx
                            ? 'bg-[#333333] text-white font-bold border border-[#444444]'
                            : 'bg-[#1A1A1A] text-[#858585] hover:text-white border border-[#2C2C2C]'
                        }`}
                      >
                        Case {idx + 1}
                      </button>
                    ))}
                    <button
                      onClick={() => setIsCustomMode(true)}
                      className={`px-2.5 py-1 rounded text-xs font-medium transition-colors cursor-pointer ${
                        isCustomMode
                          ? 'bg-[#333333] text-white font-bold border border-[#444444]'
                          : 'bg-[#1A1A1A] text-[#858585] hover:text-white border border-[#2C2C2C]'
                      }`}
                    >
                      + Custom Input
                    </button>
                  </div>

                  {!isCustomMode && activeTestCase ? (
                    <div className="space-y-2">
                      <div className="p-2.5 bg-[#1A1A1A] border border-[#2C2C2C] rounded space-y-1">
                        <div className="text-[10px] text-[#858585] uppercase">Input:</div>
                        <div className="text-[#EFF1F6] overflow-x-auto break-all">
                          {activeTestCase.input}
                        </div>
                      </div>
                      <div className="p-2.5 bg-[#1A1A1A] border border-[#2C2C2C] rounded space-y-1">
                        <div className="text-[10px] text-[#858585] uppercase">Expected Output:</div>
                        <div className="text-[#00B8A3] font-bold break-all">
                          {activeTestCase.expected_output}
                        </div>
                      </div>
                    </div>
                  ) : (
                    <div className="space-y-2">
                      <div className="text-[10px] text-[#858585] uppercase">Custom Input (JSON args array):</div>
                      <textarea
                        value={customTestCase}
                        onChange={(e) => setCustomTestCase(e.target.value)}
                        placeholder="e.g. [[1, 1, 2]]"
                        className="w-full h-16 p-2 bg-[#1A1A1A] border border-[#3C3C3C] rounded text-white font-mono text-xs focus:outline-none focus:border-[#FFA116]"
                      />
                    </div>
                  )}
                </div>
              )}

              {rightBottomTab === 'result' && (
                <div className="space-y-3">
                  {!runResult ? (
                    <div className="h-full flex items-center justify-center text-[#858585] py-8">
                      Click &quot;Run&quot; or &quot;Submit&quot; to execute your solution.
                    </div>
                  ) : (
                    <div className="space-y-3">
                      <div className="flex items-center justify-between flex-wrap gap-2">
                        <div className="flex items-center gap-2">
                          <span className={`text-base font-bold ${
                            runResult.status === 'Accepted' ? 'text-[#00B8A3]' : 'text-[#FF375F]'
                          }`}>
                            {runResult.status}
                          </span>
                          <span className="text-[#858585] text-xs">
                            ({runResult.passed_count}/{runResult.total_count} passed)
                          </span>
                        </div>

                        <div className="flex items-center gap-4 text-xs text-[#A1A1AA]">
                          <span>Runtime: <strong className="text-white">{runResult.execution_time_ms} ms</strong></span>
                        </div>
                      </div>

                      {runResult.stderr && (
                        <pre className="p-2.5 bg-[#FF375F]/10 border border-[#FF375F]/30 rounded text-[11px] text-[#FF8A9E] overflow-x-auto whitespace-pre-wrap">
                          {runResult.stderr}
                        </pre>
                      )}

                      {runResult.results && runResult.results.length > 0 && (
                        <div className="space-y-2">
                          {runResult.results.map((tr, idx) => (
                            <div
                              key={idx}
                              className={`p-2.5 rounded border ${
                                tr.passed
                                  ? 'bg-[#1A1A1A] border-[#2C2C2C]'
                                  : 'bg-[#FF375F]/10 border-[#FF375F]/30'
                              }`}
                            >
                              <div className="flex items-center justify-between text-[11px] mb-1">
                                <span className="font-bold text-white">Case {idx + 1}</span>
                                <span className={tr.passed ? 'text-[#00B8A3]' : 'text-[#FF375F]'}>
                                  {tr.passed ? '✓ Passed' : '✗ Failed'}
                                </span>
                              </div>
                              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
                                <div className="break-all">
                                  <span className="text-[#858585]">Your Output: </span>
                                  <span className={tr.passed ? 'text-[#EFF1F6]' : 'text-[#FF375F] font-bold'}>
                                    {tr.actual_output || tr.error || 'None'}
                                  </span>
                                </div>
                                <div className="break-all">
                                  <span className="text-[#858585]">Expected: </span>
                                  <span className="text-[#00B8A3]">{tr.expected_output}</span>
                                </div>
                              </div>
                            </div>
                          ))}
                        </div>
                      )}

                      {runResult.stdout && (
                        <div className="p-2 bg-[#1A1A1A] border border-[#2C2C2C] rounded">
                          <div className="text-[10px] text-[#858585] uppercase">Stdout:</div>
                          <pre className="text-[#D1D5DB] text-xs">{runResult.stdout}</pre>
                        </div>
                      )}
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
