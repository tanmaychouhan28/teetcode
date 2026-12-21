import React, { useState, useEffect, useRef } from 'react';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Sidebar, PageId } from './components/Sidebar';
import { Navbar } from './components/Navbar';
import { DashboardView } from './components/DashboardView';
import { ProblemsView } from './components/ProblemsView';
import { ProblemWorkspace } from './components/ProblemWorkspace';
import { ProgressView } from './components/ProgressView';
import { NotesView } from './components/NotesView';
import { SettingsView } from './components/SettingsView';
import { AuthModal } from './components/AuthModal';
import { LoginPage } from './components/LoginPage';
import { CompanyFilter, CompanyName, getCompanyTheme } from './utils/companyTheme';
import { ProblemListItem } from './types';
import { api } from './services/api';

export const AppContent: React.FC = () => {
  const { isAuthenticated, isLoading } = useAuth();
  const [currentPage, setCurrentPage] = useState<PageId>('dashboard');
  const [activeProblemSlug, setActiveProblemSlug] = useState<string>('remove-duplicates-from-sorted-array');
  const [selectedCompanyFilter, setSelectedCompanyFilter] = useState<CompanyFilter>('All');
  const [cachedProblems, setCachedProblems] = useState<ProblemListItem[]>([]);
  const [shineCompany, setShineCompany] = useState<CompanyFilter | null>(null);
  const shineTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState<boolean>(false);
  const [isAuthModalOpen, setIsAuthModalOpen] = useState<boolean>(false);

  const syncFromHash = () => {
    const hash = window.location.hash.replace(/^#\/?/, '');
    if (!hash) return;
    const parts = hash.split('/');
    const page = parts[0];
    if (page === 'problem' || page === 'workspace') {
      setCurrentPage('workspace');
      if (parts[1]) setActiveProblemSlug(parts[1]);
    } else if (['dashboard', 'problems', 'progress', 'notes', 'settings'].includes(page)) {
      setCurrentPage(page as PageId);
    } else if (page === 'profile') {
      setCurrentPage('progress');
    } else {
      setCurrentPage('dashboard');
    }
  };

  useEffect(() => {
    syncFromHash();
    window.addEventListener('hashchange', syncFromHash);
    return () => {
      window.removeEventListener('hashchange', syncFromHash);
      if (shineTimerRef.current) clearTimeout(shineTimerRef.current);
    };
  }, []);

  useEffect(() => {
    if (isAuthenticated && cachedProblems.length === 0) {
      api.getProblems({ sort: 'section' }).then((list) => {
        if (list.length > 0) setCachedProblems(list);
      });
    }
  }, [isAuthenticated, cachedProblems.length]);

  if (isLoading) {
    return (
      <div className="min-h-screen bg-[#141414] flex items-center justify-center font-mono text-xs text-[#A1A1AA]">
        <div className="flex items-center gap-3">
          <div className="w-5 h-5 border-2 border-[#FFA116] border-t-transparent rounded-full animate-spin" />
          <span>Loading account...</span>
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <LoginPage />;
  }

  const navigateTo = (page: PageId) => {
    if (page === 'dashboard') {
      setSelectedCompanyFilter('All');
    }
    setCurrentPage(page);
    window.location.hash = page === 'progress' ? '#/profile' : `#/${page}`;
  };

  const handleSelectProblem = (slug: string, company?: CompanyName) => {
    setActiveProblemSlug(slug);
    if (company) {
      setSelectedCompanyFilter(company);
    }
    setCurrentPage('workspace');
    window.location.hash = `#/problem/${slug}`;
  };

  const handleStartCompanyTransition = (company: CompanyFilter) => {
    setShineCompany(company);
    if (shineTimerRef.current) clearTimeout(shineTimerRef.current);
    shineTimerRef.current = setTimeout(() => {
      setShineCompany(null);
    }, 640);
  };

  const handleOpenCompanySection = (company: CompanyFilter) => {
    setSelectedCompanyFilter(company);
    navigateTo('problems');
  };

  return (
    <div className="flex flex-col h-screen bg-bg-primary text-text-primary overflow-hidden font-sans antialiased">
      <Navbar
        currentPage={currentPage}
        onNavigate={navigateTo}
        onOpenMobileMenu={() => setIsMobileMenuOpen(true)}
        onOpenAuthModal={() => setIsAuthModalOpen(true)}
        activeCompany={selectedCompanyFilter}
      />

      <Sidebar
        currentPage={currentPage}
        onNavigate={navigateTo}
        onOpenAuthModal={() => setIsAuthModalOpen(true)}
        isOpenMobile={isMobileMenuOpen}
        onCloseMobile={() => setIsMobileMenuOpen(false)}
      />

      <main className="flex-1 overflow-y-auto bg-bg-primary min-w-0">
        {currentPage === 'dashboard' && (
          <DashboardView
            initialProblems={cachedProblems}
            onProblemsLoaded={setCachedProblems}
            onStartTransition={handleStartCompanyTransition}
            onOpenCompanySection={handleOpenCompanySection}
          />
        )}

        {currentPage === 'problems' && (
          <ProblemsView
            initialProblems={cachedProblems}
            onProblemsLoaded={setCachedProblems}
            onSelectProblem={handleSelectProblem}
            initialCompany={selectedCompanyFilter}
            onCompanyChange={setSelectedCompanyFilter}
          />
        )}

        {currentPage === 'workspace' && (
          <ProblemWorkspace
            slug={activeProblemSlug}
            onSelectProblem={handleSelectProblem}
            onCompanyChange={setSelectedCompanyFilter}
          />
        )}

        {currentPage === 'progress' && <ProgressView />}
        {currentPage === 'notes' && <NotesView />}
        {currentPage === 'settings' && <SettingsView />}
      </main>

      {shineCompany && (
        <div
          className="fixed inset-0 z-50 pointer-events-none flex items-center justify-center overflow-hidden"
          aria-hidden="true"
        >
          <div
            className="w-[120vmax] h-[120vmax] rounded-full animate-fullscreen-shine"
            style={{
              background: `radial-gradient(circle at center, ${getCompanyTheme(shineCompany).accentHex}66 0%, ${getCompanyTheme(shineCompany).accentHex}2A 42%, #1A1A1A 78%)`,
            }}
          />
        </div>
      )}

      <AuthModal
        isOpen={isAuthModalOpen}
        onClose={() => setIsAuthModalOpen(false)}
      />
    </div>
  );
};

export default function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}
