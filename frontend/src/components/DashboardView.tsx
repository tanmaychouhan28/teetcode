import React, { useState, useEffect, useMemo, useRef, useCallback } from 'react';
import { ArrowRight } from 'lucide-react';
import { api } from '../services/api';
import { ProblemListItem } from '../types';
import { COMPANIES, CompanyFilter, getCompanyTheme } from '../utils/companyTheme';
import { CompanyLogo, CompanyLogoPaths } from './CompanyLogo';

interface DashboardViewProps {
  initialProblems?: ProblemListItem[];
  onProblemsLoaded?: (list: ProblemListItem[]) => void;
  onStartTransition?: (company: CompanyFilter) => void;
  onOpenCompanySection: (company: CompanyFilter) => void;
}

const CX = 320;
const CY = 260;
const OUTER_R = 242;
const CRUST_INNER_R = 225;
const HUB_R = 67;
const REST_GAP = 6;
const HOVER_PUSH = 18;

function polar(r: number, angleRad: number) {
  return {
    x: CX + r * Math.cos(angleRad),
    y: CY + r * Math.sin(angleRad),
  };
}

function trapezoidPath(rInner: number, rOuter: number, a0: number, a1: number): string {
  const p1 = polar(rInner, a0);
  const p2 = polar(rOuter, a0);
  const p3 = polar(rOuter, a1);
  const p4 = polar(rInner, a1);
  return `M ${p1.x.toFixed(2)} ${p1.y.toFixed(2)} L ${p2.x.toFixed(2)} ${p2.y.toFixed(2)} L ${p3.x.toFixed(2)} ${p3.y.toFixed(2)} L ${p4.x.toFixed(2)} ${p4.y.toFixed(2)} Z`;
}

function hexPath(r: number): string {
  const pts: string[] = [];
  for (let i = 0; i < 6; i++) {
    const angle = ((-120 + i * 60) * Math.PI) / 180;
    const p = polar(r, angle);
    pts.push(`${i === 0 ? 'M' : 'L'} ${p.x.toFixed(2)} ${p.y.toFixed(2)}`);
  }
  return pts.join(' ') + ' Z';
}

export const DashboardView: React.FC<DashboardViewProps> = ({
  initialProblems = [],
  onProblemsLoaded,
  onStartTransition,
  onOpenCompanySection
}) => {
  const [problems, setProblems] = useState<ProblemListItem[]>(initialProblems);
  const [loading, setLoading] = useState<boolean>(initialProblems.length === 0);
  const [hoveredCompany, setHoveredCompany] = useState<CompanyFilter | null>(null);
  const [expandingTarget, setExpandingTarget] = useState<CompanyFilter | null>(null);
  const transitionTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const displayProblems = problems.length > 0 ? problems : initialProblems;

  useEffect(() => {
    return () => {
      if (transitionTimerRef.current) clearTimeout(transitionTimerRef.current);
    };
  }, []);

  const triggerSelect = useCallback(
    (target: CompanyFilter) => {
      if (expandingTarget) return;
      setHoveredCompany(target);
      setExpandingTarget(target);
      if (onStartTransition) onStartTransition(target);
      transitionTimerRef.current = setTimeout(() => {
        onOpenCompanySection(target);
      }, 340);
    },
    [expandingTarget, onOpenCompanySection, onStartTransition]
  );

  useEffect(() => {
    const load = async () => {
      if (initialProblems.length === 0) setLoading(true);
      const list = await api.getProblems({ sort: 'section' });
      setProblems(list);
      if (onProblemsLoaded) onProblemsLoaded(list);
      setLoading(false);
    };
    load();
  }, [initialProblems.length, onProblemsLoaded]);

  // Keyboard quick-select: press 1..6 to open corresponding company section
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      const idx = Number(e.key) - 1;
      if (idx >= 0 && idx < COMPANIES.length) {
        triggerSelect(COMPANIES[idx]);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [triggerSelect]);

  const uniqueProblemCount = useMemo(() => {
    const ids = new Set(displayProblems.map((p) => p.leetcode_id));
    return ids.size;
  }, [displayProblems]);

  const slices = useMemo(() => {
    return COMPANIES.map((company, idx) => {
      const items = displayProblems.filter((p) => p.company === company);
      const easy = items.filter((p) => p.difficulty === 'Easy').length;
      const medium = items.filter((p) => p.difficulty === 'Medium').length;
      const hard = items.filter((p) => p.difficulty === 'Hard').length;
      const solved = items.filter((p) => p.is_solved).length;
      const a0 = ((-120 + idx * 60) * Math.PI) / 180;
      const a1 = ((-60 + idx * 60) * Math.PI) / 180;
      const aMid = (a0 + a1) / 2;
      const labelPos = polar(154, aMid);
      return {
        company,
        theme: getCompanyTheme(company),
        total: items.length,
        easy,
        medium,
        hard,
        solved,
        a0,
        a1,
        aMid,
        labelPos,
        slicePath: trapezoidPath(HUB_R + 6, OUTER_R, a0, a1),
        crustPath: trapezoidPath(CRUST_INNER_R, OUTER_R, a0, a1),
        outerEdgeStart: polar(OUTER_R, a0),
        outerEdgeEnd: polar(OUTER_R, a1),
      };
    });
  }, [displayProblems]);

  const activePreview = slices.find((s) => s.company === hoveredCompany) || null;
  const allTheme = getCompanyTheme('All');
  const ambientAccent = activePreview
    ? activePreview.theme.accentHex
    : hoveredCompany === 'All'
    ? allTheme.accentHex
    : '#FFA116';

  return (
    <div
      className="relative min-h-[calc(100vh-48px)] flex flex-col items-center justify-center py-3 px-4 text-[#EFF1F6] overflow-hidden"
      style={{
        background: `radial-gradient(ellipse 75% 65% at 50% 48%, #23262E 0%, #18191D 58%, #131316 100%)`,
      }}
    >
      {/* Subtle architectural ambient resonance matching active/hovered company */}
      <div
        className="pointer-events-none absolute inset-0 transition-opacity duration-500"
        style={{
          background: `radial-gradient(circle 460px at 50% 48%, ${ambientAccent}14 0%, transparent 72%)`,
          opacity: hoveredCompany ? 1 : 0.45,
        }}
      />

      {/* Subtle architectural concentric hairline hexagon backdrop */}
      <svg
        className="pointer-events-none absolute inset-0 w-full h-full opacity-[0.18]"
        viewBox="0 0 1200 720"
        preserveAspectRatio="xMidYMid slice"
        aria-hidden="true"
      >
        <g transform="translate(280, 100)">
          <path d={hexPath(295)} fill="none" stroke="#3F3F46" strokeWidth="1" />
          <path d={hexPath(360)} fill="none" stroke="#3F3F46" strokeWidth="0.75" strokeDasharray="6 8" />
          <path d={hexPath(430)} fill="none" stroke="#2E2E34" strokeWidth="0.75" />
        </g>
      </svg>

      <div className="relative z-10 w-full max-w-4xl flex flex-col items-center animate-fade-up">
        {/* Hexagonal 6-Section Wheel */}
        <div className="w-full max-w-[660px] flex flex-col items-center">
          <svg
            viewBox="0 0 640 520"
            className="w-full h-auto max-h-[calc(100vh-125px)] select-none overflow-visible drop-shadow-[0_24px_48px_rgba(0,0,0,0.65)]"
            role="img"
            aria-label="Hexagonal company selection wheel"
          >
            <defs>
              {slices.map(({ company }) => (
                <linearGradient
                  key={`grad-${company}`}
                  id={`slice-grad-${company.replace(/\s+/g, '-')}`}
                  x1="0%"
                  y1="0%"
                  x2="100%"
                  y2="100%"
                >
                  <stop offset="0%" stopColor="#262626" />
                  <stop offset="100%" stopColor="#1B1B1B" />
                </linearGradient>
              ))}
              {slices.map(({ company, theme }) => (
                <linearGradient
                  key={`hover-grad-${company}`}
                  id={`slice-hover-grad-${company.replace(/\s+/g, '-')}`}
                  x1="0%"
                  y1="0%"
                  x2="100%"
                  y2="100%"
                >
                  <stop offset="0%" stopColor={theme.accentHex} stopOpacity="0.22" />
                  <stop offset="100%" stopColor="#1F1F1F" stopOpacity="0.98" />
                </linearGradient>
              ))}
            </defs>

            {/* Subtle outer dashed guide hexagon */}
            <path
              d={hexPath(OUTER_R + 18)}
              fill="none"
              stroke="#2A2A2A"
              strokeWidth="1"
              strokeDasharray="4 6"
              style={{
                opacity: expandingTarget ? 0 : 1,
                transition: 'opacity 0.2s ease',
              }}
            />

            {/* 6 Company Slices */}
            {slices.map((s) => {
              const isExpandingThis = expandingTarget === s.company;
              const isOtherDismissed = expandingTarget !== null && !isExpandingThis;
              const isHovered = hoveredCompany === s.company || isExpandingThis;
              const pushDist = isHovered ? HOVER_PUSH : REST_GAP;
              const dx = pushDist * Math.cos(s.aMid);
              const dy = pushDist * Math.sin(s.aMid);
              const gradId = isHovered
                ? `slice-hover-grad-${s.company.replace(/\s+/g, '-')}`
                : `slice-grad-${s.company.replace(/\s+/g, '-')}`;

              const sliceTransform = isExpandingThis
                ? `translate(${(CX - s.labelPos.x).toFixed(2)}px, ${(CY - s.labelPos.y).toFixed(2)}px) scale(14)`
                : isOtherDismissed
                ? `translate(${dx.toFixed(2)}px, ${dy.toFixed(2)}px) scale(0.92)`
                : `translate(${dx.toFixed(2)}px, ${dy.toFixed(2)}px) scale(1)`;

              return (
                <g
                  key={s.company}
                  onClick={() => triggerSelect(s.company)}
                  onMouseEnter={() => { if (!expandingTarget) setHoveredCompany(s.company); }}
                  onMouseLeave={() => { if (!expandingTarget) setHoveredCompany(null); }}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter' || e.key === ' ') {
                      e.preventDefault();
                      triggerSelect(s.company);
                    }
                  }}
                  tabIndex={0}
                  role="button"
                  aria-label={`Open ${s.company} (${s.total} questions)`}
                  style={{
                    cursor: expandingTarget ? 'default' : 'pointer',
                    pointerEvents: isOtherDismissed ? 'none' : 'auto',
                    opacity: isOtherDismissed ? 0 : 1,
                    willChange: 'transform, opacity',
                    transform: sliceTransform,
                    transformOrigin: `${s.labelPos.x.toFixed(2)}px ${s.labelPos.y.toFixed(2)}px`,
                    transition: isExpandingThis
                      ? 'transform 0.52s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.2s ease'
                      : 'transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.18s ease',
                    filter: isExpandingThis
                      ? `drop-shadow(0 0 36px ${s.theme.accentHex}88)`
                      : isHovered
                      ? `drop-shadow(0 12px 26px ${s.theme.accentHex}44)`
                      : 'none',
                  }}
                  className="outline-none"
                >
                  {/* Main Slice Body */}
                  <path
                    d={s.slicePath}
                    fill={`url(#${gradId})`}
                    stroke={isHovered ? s.theme.accentHex : '#343434'}
                    strokeWidth={isHovered ? 2 : 1.25}
                    strokeLinejoin="round"
                  />

                  {/* Outer Hexagonal Crust Rim Band */}
                  <path
                    d={s.crustPath}
                    fill={s.theme.accentHex}
                    fillOpacity={isExpandingThis ? 0.45 : isHovered ? 0.32 : 0.13}
                    stroke="none"
                  />

                  {/* Glowing Top Crust Accent Line */}
                  <line
                    x1={s.outerEdgeStart.x}
                    y1={s.outerEdgeStart.y}
                    x2={s.outerEdgeEnd.x}
                    y2={s.outerEdgeEnd.y}
                    stroke={s.theme.accentHex}
                    strokeWidth={isHovered ? 4 : 2.5}
                    strokeLinecap="round"
                    strokeOpacity={isHovered ? 1 : 0.72}
                  />

                  {/* Slice Content (fades out immediately on click so only the glowing shape expands) */}
                  <g
                    transform={`translate(${s.labelPos.x.toFixed(2)}, ${s.labelPos.y.toFixed(2)})`}
                    style={{
                      opacity: expandingTarget ? 0 : 1,
                      transition: 'opacity 0.08s ease',
                    }}
                  >
                    {/* Company Logo */}
                    <svg x="-12" y="-44" width="24" height="24" viewBox="0 0 24 24">
                      <CompanyLogoPaths company={s.company} />
                    </svg>

                    {/* Company Name */}
                    <text
                      x="0"
                      y="-2"
                      textAnchor="middle"
                      fill={isHovered ? s.theme.accentHex : '#FFFFFF'}
                      fontSize={s.company === 'Goldman Sachs' ? '13.5' : '15.5'}
                      fontFamily="Inter, sans-serif"
                      fontWeight="800"
                      letterSpacing="-0.02em"
                    >
                      {s.company}
                    </text>

                    {/* Question Count */}
                    <text
                      x="0"
                      y="16"
                      textAnchor="middle"
                      fill="#A1A1AA"
                      fontSize="11"
                      fontFamily="JetBrains Mono, monospace"
                    >
                      {loading && displayProblems.length === 0 ? '...' : `${s.total} Questions`}
                    </text>

                    {/* Compact E / M / H dots row */}
                    <g transform="translate(0, 32)">
                      <circle cx="-32" cy="-3" r="3" fill="#00B8A3" />
                      <text x="-25" y="0.5" fill="#D4D4D8" fontSize="9.5" fontFamily="JetBrains Mono, monospace">
                        {s.easy}
                      </text>
                      <circle cx="-4" cy="-3" r="3" fill="#FFA116" />
                      <text x="3" y="0.5" fill="#D4D4D8" fontSize="9.5" fontFamily="JetBrains Mono, monospace">
                        {s.medium}
                      </text>
                      <circle cx="24" cy="-3" r="3" fill="#FF375F" />
                      <text x="31" y="0.5" fill="#D4D4D8" fontSize="9.5" fontFamily="JetBrains Mono, monospace">
                        {s.hard}
                      </text>
                    </g>
                  </g>
                </g>
              );
            })}

            {/* Center Hexagon Hub: View All Questions */}
            <g
              onClick={() => triggerSelect('All')}
              onMouseEnter={() => { if (!expandingTarget) setHoveredCompany('All'); }}
              onMouseLeave={() => { if (!expandingTarget) setHoveredCompany(null); }}
              onKeyDown={(e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                  e.preventDefault();
                  triggerSelect('All');
                }
              }}
              tabIndex={0}
              role="button"
              aria-label={`View all ${uniqueProblemCount || 137} unique questions`}
              style={{
                cursor: expandingTarget ? 'default' : 'pointer',
                pointerEvents: expandingTarget && expandingTarget !== 'All' ? 'none' : 'auto',
                opacity: expandingTarget && expandingTarget !== 'All' ? 0 : 1,
                transform:
                  expandingTarget === 'All'
                    ? 'scale(22)'
                    : hoveredCompany === 'All'
                    ? 'scale(1.06)'
                    : 'scale(1)',
                transformOrigin: `${CX}px ${CY}px`,
                transition:
                  expandingTarget === 'All'
                    ? 'transform 0.52s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.2s ease'
                    : 'transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.18s ease',
                filter:
                  hoveredCompany === 'All' || expandingTarget === 'All'
                    ? `drop-shadow(0 0 22px ${allTheme.accentHex}66)`
                    : 'none',
              }}
              className="outline-none"
            >
              <path
                d={hexPath(HUB_R - 2)}
                fill={hoveredCompany === 'All' || expandingTarget === 'All' ? '#162C31' : '#1E1E1E'}
                stroke={hoveredCompany === 'All' || expandingTarget === 'All' ? allTheme.accentHex : '#3A3A3A'}
                strokeWidth={hoveredCompany === 'All' || expandingTarget === 'All' ? 2.2 : 1.5}
                strokeLinejoin="round"
              />
              <g
                style={{
                  opacity: expandingTarget ? 0 : 1,
                  transition: 'opacity 0.08s ease',
                }}
              >
                <text
                  x={CX}
                  y={CY - 12}
                  textAnchor="middle"
                  fill={hoveredCompany === 'All' ? allTheme.accentHex : '#22D3EE'}
                  fontSize="10"
                  fontFamily="JetBrains Mono, monospace"
                  fontWeight="700"
                  letterSpacing="0.08em"
                >
                  ALL
                </text>
                <text
                  x={CX}
                  y={CY + 8}
                  textAnchor="middle"
                  fill="#FFFFFF"
                  fontSize="19"
                  fontFamily="JetBrains Mono, monospace"
                  fontWeight="800"
                >
                  {uniqueProblemCount || 137}
                </text>
                <text
                  x={CX}
                  y={CY + 24}
                  textAnchor="middle"
                  fill="#A1A1AA"
                  fontSize="9.5"
                  fontFamily="Inter, sans-serif"
                  fontWeight="500"
                >
                  Mixed Set
                </text>
              </g>
            </g>
          </svg>

          {/* Compact Live Inspector Bar (shown on hover, zero idle clutter text) */}
          <div
            className="mt-1 h-9 px-4 rounded-xl bg-[#202227]/90 border border-[#32353E] flex items-center justify-between gap-4 w-full max-w-md text-xs font-mono transition-all duration-200 backdrop-blur-sm"
            style={{ opacity: !expandingTarget && hoveredCompany ? 1 : 0 }}
          >
            {activePreview ? (
              <>
                <div className="flex items-center gap-2 min-w-0">
                  <CompanyLogo company={activePreview.company} size={16} className="shrink-0" />
                  <span className="font-bold text-white truncate">{activePreview.company}</span>
                  <span className="text-[#858585] hidden sm:inline">
                    ({activePreview.solved}/{activePreview.total} solved)
                  </span>
                </div>
                <div className="flex items-center gap-3 shrink-0 tabular-nums">
                  <span className="text-[#00B8A3]">E:{activePreview.easy}</span>
                  <span className="text-[#FFA116]">M:{activePreview.medium}</span>
                  <span className="text-[#FF375F]">H:{activePreview.hard}</span>
                  <ArrowRight size={13} style={{ color: activePreview.theme.accentHex }} />
                </div>
              </>
            ) : hoveredCompany === 'All' ? (
              <>
                <div className="flex items-center gap-2">
                  <span className="w-2.5 h-2.5 rounded-full bg-[#22D3EE]" />
                  <span className="font-bold text-white">All Combined Questions</span>
                </div>
                <div className="flex items-center gap-2 text-[#22D3EE]">
                  <span>{uniqueProblemCount || 137} unique problems</span>
                  <ArrowRight size={13} />
                </div>
              </>
            ) : (
              <div className="w-full text-center text-[#858585] text-[11px]">
                Select a company section to view curated interview questions
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
