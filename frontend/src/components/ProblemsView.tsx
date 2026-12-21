import React, { useState, useEffect, useMemo } from 'react';
import {
  Search,
  Shuffle,
  ChevronRight,
  ChevronDown,
  Check,
  Layers
} from 'lucide-react';
import { ProblemListItem, Difficulty } from '../types';
import { api } from '../services/api';
import { CompanyLogo } from './CompanyLogo';
import {
  COMPANIES,
  COMPANY_FILTERS,
  CompanyFilter,
  CompanyName,
  getCompanyTheme,
} from '../utils/companyTheme';

interface ProblemsViewProps {
  initialProblems?: ProblemListItem[];
  onProblemsLoaded?: (list: ProblemListItem[]) => void;
  onSelectProblem: (slug: string, company?: CompanyName) => void;
  initialCompany?: CompanyFilter;
  onCompanyChange?: (company: CompanyFilter) => void;
}

const DIFFICULTIES_ORDER: Difficulty[] = ['Easy', 'Medium', 'Hard'];

export const ProblemsView: React.FC<ProblemsViewProps> = ({
  initialProblems = [],
  onProblemsLoaded,
  onSelectProblem,
  initialCompany = 'All',
  onCompanyChange
}) => {
  const [allProblems, setAllProblems] = useState<ProblemListItem[]>(initialProblems);
  const [loading, setLoading] = useState<boolean>(initialProblems.length === 0);

  const [search, setSearch] = useState<string>('');
  const [selectedCompany, setSelectedCompany] = useState<CompanyFilter>(initialCompany);
  const [selectedStatus, setSelectedStatus] = useState<string>('All');
  const [expandedSections, setExpandedSections] = useState<Record<string, boolean>>({});

  useEffect(() => {
    setSelectedCompany(initialCompany);
  }, [initialCompany]);

  useEffect(() => {
    const fetchProblems = async () => {
      if (initialProblems.length === 0) setLoading(true);
      const data = await api.getProblems({ sort: 'section' });
      setAllProblems(data);
      if (onProblemsLoaded) onProblemsLoaded(data);
      setLoading(false);
    };
    fetchProblems();
  }, [initialProblems.length, onProblemsLoaded]);

  const handleSelectCompany = (comp: CompanyFilter) => {
    setSelectedCompany(comp);
    if (onCompanyChange) {
      onCompanyChange(comp);
    }
  };

  // Deduplicate shared LeetCode problems across companies when browsing 'All'
  const dedupedAllProblems = useMemo(() => {
    const seen = new Set<number>();
    const list: ProblemListItem[] = [];
    for (const p of allProblems) {
      if (!seen.has(p.leetcode_id)) {
        seen.add(p.leetcode_id);
        list.push(p);
      }
    }
    return list;
  }, [allProblems]);

  const seqNumberMap = useMemo(() => {
    const map: Record<string, number> = {};
    if (selectedCompany === 'All') {
      let n = 1;
      for (const diff of DIFFICULTIES_ORDER) {
        for (const p of dedupedAllProblems) {
          if (p.difficulty === diff) {
            map[p.slug] = n++;
          }
        }
      }
    } else {
      let n = 1;
      for (const p of allProblems) {
        if (p.company === selectedCompany) {
          map[p.slug] = n++;
        }
      }
    }
    return map;
  }, [allProblems, dedupedAllProblems, selectedCompany]);

  const filteredProblems = useMemo(() => {
    const q = search.trim().toLowerCase();
    const sourcePool =
      selectedCompany === 'All'
        ? dedupedAllProblems
        : allProblems.filter((p) => p.company === selectedCompany);

    return sourcePool.filter((p) => {
      if (selectedStatus === 'Solved' && !p.is_solved) return false;
      if (selectedStatus === 'Unsolved' && p.is_solved) return false;
      if (selectedStatus === 'Attempted' && !p.is_attempted) return false;
      if (q) {
        const seqMatch = String(seqNumberMap[p.slug] || '').includes(q);
        const lcMatch = String(p.leetcode_id).includes(q);
        const titleMatch = p.title.toLowerCase().includes(q);
        const topicMatch = p.topics.some((t) => t.toLowerCase().includes(q));
        const companyMatch = p.company.toLowerCase().includes(q);
        if (!seqMatch && !lcMatch && !titleMatch && !topicMatch && !companyMatch) return false;
      }
      return true;
    });
  }, [allProblems, dedupedAllProblems, selectedCompany, selectedStatus, search, seqNumberMap]);

  const handlePickRandom = () => {
    const pool = filteredProblems.length > 0 ? filteredProblems : dedupedAllProblems;
    if (pool.length > 0) {
      const randomIndex = Math.floor(Math.random() * pool.length);
      const chosen = pool[randomIndex];
      onSelectProblem(chosen.slug, chosen.company as CompanyName);
    }
  };

  const toggleSection = (key: string) => {
    setExpandedSections((prev) => ({ ...prev, [key]: !prev[key] }));
  };

  const diffColors: Record<Difficulty, string> = {
    Easy: 'text-[#00B8A3] bg-[#00B8A3]/10 border-[#00B8A3]/30',
    Medium: 'text-[#FFA116] bg-[#FFA116]/10 border-[#FFA116]/30',
    Hard: 'text-[#FF375F] bg-[#FF375F]/10 border-[#FF375F]/30',
  };

  const diffTextColors: Record<Difficulty, string> = {
    Easy: 'text-[#00B8A3]',
    Medium: 'text-[#FFA116]',
    Hard: 'text-[#FF375F]',
  };

  const isAllActive = selectedCompany === 'All';
  const activeTheme = getCompanyTheme(selectedCompany);

  const renderProblemRow = (prob: ProblemListItem, showCompanyBadge: boolean) => {
    const seqNum = seqNumberMap[prob.slug] ?? 1;
    const badgeTheme = getCompanyTheme(prob.company);
    return (
      <div
        key={prob.id}
        onClick={() => onSelectProblem(prob.slug, prob.company as CompanyName)}
        style={{ '--row-accent': activeTheme.accentHex } as React.CSSProperties}
        className={`premium-row grid grid-cols-12 px-4 py-2.5 items-center cursor-pointer group ${activeTheme.rowHoverClass}`}
      >
        <div className="col-span-1 flex justify-center">
          {prob.is_solved ? (
            <div className="w-4 h-4 rounded-[3px] bg-[#00B8A3]/20 text-[#00B8A3] border border-[#00B8A3]/40 flex items-center justify-center">
              <Check size={11} strokeWidth={3} />
            </div>
          ) : prob.is_attempted ? (
            <span className="w-3.5 h-3.5 rounded-[3px] border border-[#FFA116] flex items-center justify-center text-[9px] font-bold text-[#FFA116]">
              •
            </span>
          ) : (
            <span className="w-3.5 h-3.5 rounded-[3px] border border-[#3E3E44] group-hover:border-[#71717A]" />
          )}
        </div>

        <div className="col-span-7 sm:col-span-6 flex items-center gap-2 pr-2 min-w-0">
          <span className="text-[11px] font-mono text-[#71717A] group-hover:text-[#A1A1AA] w-7 shrink-0 tabular-nums">
            {String(seqNum).padStart(2, '0')}
          </span>
          <span
            className={`text-[13px] font-semibold text-[#F4F4F5] transition-colors truncate ${activeTheme.rowTitleHoverClass}`}
          >
            {prob.title}
          </span>
          {showCompanyBadge && (
            <span
              className={`hidden md:inline-block text-[10px] font-mono px-1.5 py-0.5 rounded-[3px] border shrink-0 leading-none ${badgeTheme.pillClass}`}
            >
              {prob.company}
            </span>
          )}
        </div>

        <div className="col-span-3 hidden sm:flex items-center gap-1.5 truncate">
          {prob.topics.slice(0, 2).map((t) => (
            <span
              key={t}
              className={`text-[10.5px] font-mono px-1.5 py-0.5 rounded-[3px] bg-[#17171A] border text-[#A1A1AA] truncate transition-colors leading-none ${activeTheme.topicHoverBorderClass}`}
            >
              {t}
            </span>
          ))}
        </div>

        <div className="col-span-2 sm:col-span-1 flex justify-center">
          <span className={`text-[10px] font-mono font-semibold px-2 py-0.5 rounded-[3px] border leading-none ${diffColors[prob.difficulty]}`}>
            {prob.difficulty}
          </span>
        </div>

        <div className="col-span-2 sm:col-span-1 flex items-center justify-end gap-2">
          <span
            className={`text-[10px] font-mono px-1.5 py-0.5 rounded-[3px] bg-[#161618] border whitespace-nowrap transition-colors tabular-nums leading-none ${activeTheme.lcHoverClass}`}
            title={`LeetCode #${prob.leetcode_id}`}
          >
            LC {prob.leetcode_id}
          </span>
          <button
            onClick={(e) => { e.stopPropagation(); onSelectProblem(prob.slug, prob.company as CompanyName); }}
            className={`p-1 rounded-[3px] bg-[#2D2D32] text-[#EFF1F6] transition-colors shrink-0 ${activeTheme.arrowHoverClass}`}
            title="Solve in IDE"
          >
            <ChevronRight size={13} />
          </button>
        </div>
      </div>
    );
  };

  const renderDifficultyGroup = (
    groupKey: string,
    diff: Difficulty,
    diffProblems: ProblemListItem[],
    showCompanyBadge: boolean
  ) => {
    if (diffProblems.length === 0) return null;
    const isExpanded = search.trim().length > 0 || !!expandedSections[groupKey];
    const isCollapsed = !isExpanded;
    const solvedInGroup = diffProblems.filter((p) => p.is_solved).length;

    return (
      <div
        key={groupKey}
        className={`border transition-colors bg-[#1E1E22] rounded-[4px] overflow-hidden ${activeTheme.groupBorderClass}`}
      >
        <button
          onClick={() => toggleSection(groupKey)}
          className={`w-full px-4 py-2.5 flex items-center justify-between transition-all cursor-pointer ${
            isCollapsed ? 'border-b-0' : 'border-b'
          } ${activeTheme.groupHeaderClass}`}
        >
          <div className="flex items-center gap-2.5">
            {isCollapsed ? (
              <ChevronRight size={14} className="text-[#858585]" />
            ) : (
              <ChevronDown size={14} className="text-[#858585]" />
            )}
            <span className={`text-xs font-mono font-bold uppercase tracking-widest ${diffTextColors[diff]}`}>
              {diff}
            </span>
            <span className="text-[11px] font-mono text-[#71717A] tabular-nums">
              [{diffProblems.length}]
            </span>
          </div>
          <span className="text-[11px] font-mono text-[#A1A1AA] tabular-nums">
            {solvedInGroup}/{diffProblems.length} Solved
          </span>
        </button>

        {!isCollapsed && (
          <div>
            <div className="grid grid-cols-12 px-4 py-1.5 bg-[#17171A] border-b border-[#27272C] text-[10px] font-mono uppercase tracking-wider text-[#6B7280] select-none">
              <div className="col-span-1 text-center">Done</div>
              <div className="col-span-7 sm:col-span-6 pl-9">Title</div>
              <div className="col-span-3 hidden sm:block">Topics</div>
              <div className="col-span-2 sm:col-span-1 text-center">Level</div>
              <div className="col-span-2 sm:col-span-1 text-right pr-7">ID</div>
            </div>
            <div className="divide-y divide-[#27272C]">
              {diffProblems.map((prob) => renderProblemRow(prob, showCompanyBadge))}
            </div>
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="min-h-full w-full bg-[#161618] text-[#EFF1F6] animate-fade-up">
      <div className="w-full px-3 sm:px-5 lg:px-6 py-4 space-y-3.5">
        {/* Company Section Tabs */}
        <div
          className={`flex flex-col lg:flex-row lg:items-center justify-between gap-3 border-b pb-3 transition-colors duration-300 ${activeTheme.sectionBorderClass}`}
        >
          <div>
            <h1 className="text-lg sm:text-xl font-bold text-white tracking-tight">
              {isAllActive ? 'All Questions' : `${selectedCompany} Questions`}
            </h1>
            <p className="text-[11px] font-mono text-[#8E8E98] mt-0.5 tabular-nums">
              {filteredProblems.length} {filteredProblems.length === 1 ? 'question' : 'questions'} • sequential order
            </p>
          </div>

          <div className="flex items-center gap-1 flex-wrap bg-[#1E1E22] p-1 rounded-[4px] border border-[#2D2D34] self-start lg:self-auto">
            {COMPANY_FILTERS.map((comp) => {
              const count = comp === 'All'
                ? dedupedAllProblems.length
                : allProblems.filter((p) => p.company === comp).length;
              const active = selectedCompany === comp;
              const tabTheme = getCompanyTheme(comp);
              return (
                <button
                  key={comp}
                  onClick={() => handleSelectCompany(comp)}
                  className={`px-2.5 py-1 rounded-[3px] text-xs font-medium transition-all cursor-pointer flex items-center gap-1.5 whitespace-nowrap ${
                    active ? tabTheme.tabActiveClass : 'text-[#A1A1AA] hover:text-white hover:bg-[#26262B]'
                  }`}
                >
                  <span>{comp}</span>
                  <span className={`text-[10px] font-mono tabular-nums ${active ? tabTheme.tabBadgeTextClass : 'text-[#71717A]'}`}>
                    {count}
                  </span>
                </button>
              );
            })}
          </div>
        </div>

        {/* Search & Filter Toolbar */}
        <div
          className={`p-2.5 bg-[#1E1E22] border rounded-[4px] flex flex-wrap items-center justify-between gap-2 transition-colors duration-300 ${activeTheme.toolbarBorderClass}`}
        >
          <div className="relative flex-1 min-w-[220px]">
            <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-[#858585]" />
            <input
              type="text"
              placeholder="Search by title, topic, company, or number..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className={`w-full h-8 pl-9 pr-3 bg-[#151518] border border-[#32323A] hover:border-[#464652] rounded-[3px] text-xs text-white placeholder:text-[#71717A] focus:outline-none transition-colors ${activeTheme.inputFocusBorderClass}`}
            />
          </div>

          <div className="flex items-center gap-2 flex-wrap text-xs">
            <div className="h-8 hidden sm:inline-flex items-center rounded-[3px] bg-[#151518] p-0.5 border border-[#32323A]">
              {['All', 'Solved', 'Unsolved', 'Attempted'].map((st) => (
                <button
                  key={st}
                  onClick={() => setSelectedStatus(st)}
                  className={`h-7 px-2.5 rounded-[2px] text-xs font-medium transition-all cursor-pointer ${
                    selectedStatus === st
                      ? activeTheme.diffActiveClass
                      : 'text-[#A1A1AA] hover:text-white'
                  }`}
                >
                  {st}
                </button>
              ))}
            </div>

            <button
              onClick={handlePickRandom}
              className="h-8 px-3 rounded-[3px] bg-[#25252A] border border-[#36363F] hover:bg-[#2F2F36] hover:border-[#52525B] text-white text-xs font-medium inline-flex items-center gap-1.5 transition-colors cursor-pointer"
              title="Pick a random problem"
            >
              <Shuffle size={13} style={{ color: activeTheme.accentHex }} />
              <span>Pick One</span>
            </button>
          </div>
        </div>

        {/* Questions List */}
        {loading ? (
          <div className="p-10 text-center text-xs font-mono text-[#A1A1AA] bg-[#1E1E22] border border-[#2D2D34] rounded-[4px]">
            Loading problem sections...
          </div>
        ) : filteredProblems.length === 0 ? (
          <div className="p-10 text-center text-xs font-mono text-[#A1A1AA] bg-[#1E1E22] border border-[#2D2D34] rounded-[4px]">
            No problems match your current filters.
          </div>
        ) : isAllActive ? (
          /* ALL QUESTIONS: Mixed together across companies, grouped by Easy / Medium / Hard */
          <section className="space-y-3">
            <div className={`premium-section-card p-3.5 border rounded-[4px] flex flex-col sm:flex-row sm:items-center justify-between gap-3 group ${activeTheme.sectionBannerClass}`}>
              <div className={`pointer-events-none absolute top-0 left-0 right-0 h-[2px] bg-gradient-to-r from-transparent ${activeTheme.sectionBannerTopLineClass} to-transparent`} />
              <div className="flex items-center gap-3 relative z-10">
                <div className={`w-9 h-9 rounded-[4px] flex items-center justify-center border transition-transform duration-300 group-hover:scale-105 ${activeTheme.iconBoxClass}`}>
                  <Layers size={18} />
                </div>
                <div>
                  <h2 className="text-base font-bold text-white">All Combined Questions</h2>
                  <div className="flex items-center gap-3 text-[11px] font-mono text-[#A1A1AA]">
                    {DIFFICULTIES_ORDER.map((d) => {
                      const totalD = dedupedAllProblems.filter((p) => p.difficulty === d).length;
                      const solvedD = dedupedAllProblems.filter((p) => p.difficulty === d && p.is_solved).length;
                      return (
                        <span key={d}>
                          <span className={diffTextColors[d]}>{d}:</span> {solvedD}/{totalD}
                        </span>
                      );
                    })}
                  </div>
                </div>
              </div>

              <span className={`text-xs font-mono px-2.5 py-1 rounded-[3px] border relative z-10 tabular-nums ${activeTheme.pillClass}`}>
                {dedupedAllProblems.filter((p) => p.is_solved).length} / {dedupedAllProblems.length} Solved
              </span>
            </div>

            <div className="space-y-3">
              {DIFFICULTIES_ORDER.map((diff) =>
                renderDifficultyGroup(
                  `All-${diff}`,
                  diff,
                  filteredProblems.filter((p) => p.difficulty === diff),
                  true
                )
              )}
            </div>
          </section>
        ) : (
          /* SINGLE COMPANY SECTION */
          <div className="space-y-4">
            {COMPANIES.filter((c) => c === selectedCompany).map((company) => {
              const companyAll = allProblems.filter((p) => p.company === company);
              const companyFiltered = filteredProblems.filter((p) => p.company === company);
              if (companyFiltered.length === 0) return null;

              const companySolved = companyAll.filter((p) => p.is_solved).length;

              return (
                <section key={company} className="space-y-3">
                  <div
                    className={`premium-section-card p-3.5 border rounded-[4px] flex flex-col sm:flex-row sm:items-center justify-between gap-3 group ${activeTheme.sectionBannerClass}`}
                  >
                    <div
                      className={`pointer-events-none absolute top-0 left-0 right-0 h-[2px] bg-gradient-to-r from-transparent ${activeTheme.sectionBannerTopLineClass} to-transparent`}
                    />
                    <div className="flex items-center gap-3 relative z-10">
                      <div
                        className={`w-9 h-9 rounded-[4px] flex items-center justify-center border font-bold text-sm transition-transform duration-300 group-hover:scale-105 ${activeTheme.iconBoxClass}`}
                      >
                        <CompanyLogo company={company} size={20} />
                      </div>
                      <div>
                        <h2 className="text-base font-bold text-white">{company}</h2>
                        <div className="flex items-center gap-3 text-[11px] font-mono text-[#A1A1AA]">
                          {DIFFICULTIES_ORDER.map((d) => {
                            const totalD = companyAll.filter((p) => p.difficulty === d).length;
                            const solvedD = companyAll.filter((p) => p.difficulty === d && p.is_solved).length;
                            return (
                              <span key={d}>
                                <span className={diffTextColors[d]}>{d}:</span> {solvedD}/{totalD}
                              </span>
                            );
                          })}
                        </div>
                      </div>
                    </div>

                    <span
                      className={`text-xs font-mono px-2.5 py-1 rounded-[3px] border relative z-10 tabular-nums ${activeTheme.pillClass}`}
                    >
                      {companySolved} / {companyAll.length} Solved
                    </span>
                  </div>

                  <div className="space-y-3">
                    {DIFFICULTIES_ORDER.map((diff) =>
                      renderDifficultyGroup(
                        `${company}-${diff}`,
                        diff,
                        companyFiltered.filter((p) => p.difficulty === diff),
                        false
                      )
                    )}
                  </div>
                </section>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};
