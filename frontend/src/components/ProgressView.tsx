import React, { useState, useEffect } from 'react';
import {
  PieChart,
  Target,
  TrendingUp,
  Flame
} from 'lucide-react';
import { AnalyticsData } from '../types';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { getCompanyTheme } from '../utils/companyTheme';
import { CompanyLogo } from './CompanyLogo';

export const ProgressView: React.FC = () => {
  const { user } = useAuth();
  const [analytics, setAnalytics] = useState<AnalyticsData | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    const fetchAnalytics = async () => {
      setLoading(true);
      const data = await api.getAnalytics();
      setAnalytics(data);
      setLoading(false);
    };
    fetchAnalytics();
  }, []);

  if (loading || !analytics) {
    return (
      <div className="p-12 text-center text-xs font-mono text-[#A1A1AA]">
        Loading profile...
      </div>
    );
  }

  const totalProblems =
    analytics.summary.total_problems ||
    (analytics.difficulty_distribution.easy.total +
      analytics.difficulty_distribution.medium.total +
      analytics.difficulty_distribution.hard.total);

  const solvedCount = analytics.summary.problems_solved;
  const solvedPct = totalProblems > 0
    ? Math.round((solvedCount / totalProblems) * 1000) / 10
    : 0;

  const maxWeeklySolved = Math.max(
    1,
    ...(analytics.velocity_history || []).map((w) => w.solved)
  );

  const easy = analytics.difficulty_distribution.easy;
  const medium = analytics.difficulty_distribution.medium;
  const hard = analytics.difficulty_distribution.hard;

  return (
    <div className="p-4 sm:p-6 max-w-7xl mx-auto space-y-6 bg-[#1A1A1A] text-[#EFF1F6] animate-fade-up">
      {/* Profile Header */}
      <div className="relative p-6 bg-gradient-to-r from-[#242424] via-[#212121] to-[#1D1D1D] border border-[#333333] rounded-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-4 overflow-hidden">
        <div className="pointer-events-none absolute top-0 left-8 right-8 h-[1.5px] bg-gradient-to-r from-transparent via-[#FFA116]/50 to-transparent" />
        <div className="flex items-center gap-4">
          <div className="w-14 h-14 rounded-full bg-[#2CBB5D] text-black font-bold text-xl flex items-center justify-center border border-[#3C3C3C] shrink-0">
            {(user?.full_name || 'T').charAt(0).toUpperCase()}
          </div>
          <div>
            <h1 className="text-xl sm:text-2xl font-bold tracking-tight text-white">
              {user?.full_name || 'Tanmay Chouhan'}
            </h1>
            <div className="text-xs font-mono text-[#858585] mt-0.5">
              @{user?.username || 'tanmay'} • {solvedCount}/{totalProblems} Solved ({solvedPct}%)
            </div>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <div className="px-3.5 py-2 rounded-xl bg-[#1A1A1A] border border-[#333333] flex items-center gap-2 text-xs font-mono">
            <Flame size={15} className="text-[#FFA116]" />
            <span className="font-bold text-[#FFA116]">{analytics.summary.current_streak}</span>
            <span className="text-[#858585]">Day Streak</span>
          </div>
        </div>
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="p-4 bg-[#222222] border border-[#333333] rounded-xl space-y-1">
          <div className="text-xs font-mono text-[#858585] uppercase">Problems Solved</div>
          <div className="text-2xl font-bold text-white font-mono">
            {solvedCount} <span className="text-xs text-[#858585] font-normal">/ {totalProblems}</span>
          </div>
          <div className="text-[11px] text-[#00B8A3] font-mono">{solvedPct}% completed</div>
        </div>

        <div className="p-4 bg-[#222222] border border-[#333333] rounded-xl space-y-1">
          <div className="text-xs font-mono text-[#858585] uppercase">Active Days (Month)</div>
          <div className="text-2xl font-bold text-[#FFA116] font-mono">
            {analytics.summary.active_days_this_month}
          </div>
          <div className="text-[11px] text-[#858585] font-mono">
            {analytics.summary.current_streak} day current streak
          </div>
        </div>

        <div className="p-4 bg-[#222222] border border-[#333333] rounded-xl space-y-1">
          <div className="text-xs font-mono text-[#858585] uppercase">Submission Accuracy</div>
          <div className="text-2xl font-bold text-white font-mono">
            {analytics.summary.accuracy}%
          </div>
          <div className="text-[11px] text-[#858585] font-mono">
            Across {analytics.summary.total_attempts} submissions
          </div>
        </div>

        <div className="p-4 bg-[#222222] border border-[#333333] rounded-xl space-y-1">
          <div className="text-xs font-mono text-[#858585] uppercase">Focus Topic</div>
          <div className="text-2xl font-bold text-[#FF375F] font-mono truncate">
            {analytics.summary.weakest_topic}
          </div>
          <div className="text-[11px] text-[#858585] font-mono">
            {analytics.summary.weakest_topic === 'N/A' ? 'Submit solutions to track' : 'Lowest submission accuracy'}
          </div>
        </div>
      </div>

      {/* Solved Progress Gauge + Weekly Activity Graph */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-5 bg-[#222222] border border-[#333333] rounded-2xl p-5 space-y-5">
          <h3 className="font-bold text-sm text-white flex items-center gap-2">
            <PieChart size={15} className="text-[#FFA116]" />
            <span>Difficulty Progress</span>
          </h3>

          <div className="flex items-center gap-6">
            <div
              className="relative w-24 h-24 rounded-full flex flex-col items-center justify-center shrink-0 border-4 border-[#333333]"
              style={{
                background: `conic-gradient(#00B8A3 ${solvedPct * 3.6}deg, #1A1A1A 0deg)`
              }}
            >
              <div className="w-[74px] h-[74px] rounded-full bg-[#1A1A1A] flex flex-col items-center justify-center">
                <span className="text-lg font-bold text-white font-mono">{solvedCount}</span>
                <span className="text-[10px] text-[#858585] uppercase">Solved</span>
              </div>
            </div>

            <div className="flex-1 space-y-2.5 text-xs">
              <div>
                <div className="flex justify-between text-[11px] mb-1">
                  <span className="text-[#00B8A3] font-medium">Easy</span>
                  <span className="font-mono text-white">{easy.solved} <span className="text-[#858585]">/ {easy.total}</span></span>
                </div>
                <div className="h-1.5 bg-[#1A1A1A] rounded-full overflow-hidden">
                  <div className="bg-[#00B8A3] h-full rounded-full" style={{ width: `${easy.percentage}%` }} />
                </div>
              </div>

              <div>
                <div className="flex justify-between text-[11px] mb-1">
                  <span className="text-[#FFA116] font-medium">Medium</span>
                  <span className="font-mono text-white">{medium.solved} <span className="text-[#858585]">/ {medium.total}</span></span>
                </div>
                <div className="h-1.5 bg-[#1A1A1A] rounded-full overflow-hidden">
                  <div className="bg-[#FFA116] h-full rounded-full" style={{ width: `${medium.percentage}%` }} />
                </div>
              </div>

              <div>
                <div className="flex justify-between text-[11px] mb-1">
                  <span className="text-[#FF375F] font-medium">Hard</span>
                  <span className="font-mono text-white">{hard.solved} <span className="text-[#858585]">/ {hard.total}</span></span>
                </div>
                <div className="h-1.5 bg-[#1A1A1A] rounded-full overflow-hidden">
                  <div className="bg-[#FF375F] h-full rounded-full" style={{ width: `${hard.percentage}%` }} />
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Weekly Activity Graph */}
        <div className="lg:col-span-7 bg-[#222222] border border-[#333333] rounded-2xl p-5 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-bold text-sm text-white flex items-center gap-2">
              <TrendingUp size={15} className="text-[#00B8A3]" />
              <span>Weekly Solved Velocity</span>
            </h3>
            <span className="text-[11px] font-mono text-[#858585]">Last 8 Weeks</span>
          </div>

          <div className="h-36 flex items-end gap-2 sm:gap-3 pt-4 border-b border-[#333333] pb-2">
            {(analytics.velocity_history || []).map((w) => {
              const barPct = Math.round((w.solved / maxWeeklySolved) * 100);
              return (
                <div key={w.week} className="flex-1 flex flex-col items-center gap-1.5 h-full justify-end">
                  <span className="text-[10px] font-mono text-[#A1A1AA]">{w.solved}</span>
                  <div className="w-full max-w-[36px] bg-[#1A1A1A] rounded-t-md h-24 flex items-end overflow-hidden border border-[#2C2C2C]">
                    <div
                      className="w-full bg-[#00B8A3] rounded-t-sm transition-all"
                      style={{ height: `${w.solved > 0 ? Math.max(10, barPct) : 0}%` }}
                      title={`${w.week}: ${w.solved} solved (${w.accuracy}% accuracy)`}
                    />
                  </div>
                </div>
              );
            })}
          </div>
          <div className="flex justify-between gap-2 text-[10px] font-mono text-[#858585]">
            {(analytics.velocity_history || []).map((w) => (
              <span key={w.week} className="flex-1 text-center truncate">{w.week}</span>
            ))}
          </div>
        </div>
      </div>

      {/* Company Progress Breakdown */}
      {analytics.company_breakdown && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {Object.entries(analytics.company_breakdown).map(([comp, stats]) => {
            const pct = stats.total ? Math.round((stats.solved / stats.total) * 100) : 0;
            const theme = getCompanyTheme(comp);
            return (
              <div key={comp} className="p-5 bg-[#222222] border border-[#333333] rounded-2xl space-y-3">
                <div className="flex items-center justify-between">
                  <h3 className="font-bold text-sm text-white flex items-center gap-2">
                    <CompanyLogo company={comp} size={17} />
                    <span>{comp} Progress</span>
                  </h3>
                  <span className="text-xs font-mono text-white font-bold">
                    {stats.solved} / {stats.total} Solved ({pct}%)
                  </span>
                </div>
                <div className="h-2 bg-[#1A1A1A] rounded-full overflow-hidden border border-[#2C2C2C]">
                  <div className={`h-full ${theme.progressBarClass} rounded-full transition-all`} style={{ width: `${pct}%` }} />
                </div>
                <div className="grid grid-cols-3 gap-2 text-xs font-mono text-center">
                  <div className="p-2.5 bg-[#1A1A1A] border border-[#2C2C2C] rounded-lg">
                    <div className="text-[#00B8A3] text-[10px]">Easy</div>
                    <div className="text-white font-bold mt-0.5">{stats.easy.solved}/{stats.easy.total}</div>
                  </div>
                  <div className="p-2.5 bg-[#1A1A1A] border border-[#2C2C2C] rounded-lg">
                    <div className="text-[#FFA116] text-[10px]">Medium</div>
                    <div className="text-white font-bold mt-0.5">{stats.medium.solved}/{stats.medium.total}</div>
                  </div>
                  <div className="p-2.5 bg-[#1A1A1A] border border-[#2C2C2C] rounded-lg">
                    <div className="text-[#FF375F] text-[10px]">Hard</div>
                    <div className="text-white font-bold mt-0.5">{stats.hard.solved}/{stats.hard.total}</div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Topic Mastery Graph */}
      <div className="bg-[#222222] border border-[#333333] rounded-2xl p-5 space-y-4">
        <h3 className="font-bold text-sm text-white flex items-center gap-2">
          <Target size={15} className="text-[#00B8A3]" />
          <span>Topic Mastery</span>
        </h3>

        {analytics.topic_breakdown.length === 0 ? (
          <div className="p-8 text-center text-xs font-mono text-[#858585] bg-[#1A1A1A] rounded-lg border border-[#2C2C2C]">
            No submissions recorded yet. Solve problems in the IDE to see per-topic accuracy.
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 font-mono text-xs">
            {analytics.topic_breakdown.map((item) => (
              <div key={item.topic} className="space-y-1">
                <div className="flex justify-between text-[11px]">
                  <span className="text-white font-medium">{item.topic}</span>
                  <span className="text-[#858585]">{item.solved}/{item.total} Accepted ({item.accuracy}%)</span>
                </div>
                <div className="h-2 bg-[#1A1A1A] rounded-full overflow-hidden border border-[#2C2C2C]">
                  <div
                    className={`h-full rounded-full ${
                      item.accuracy > 70 ? 'bg-[#00B8A3]' : item.accuracy > 40 ? 'bg-[#FFA116]' : 'bg-[#FF375F]'
                    }`}
                    style={{ width: `${item.accuracy}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
