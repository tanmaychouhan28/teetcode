import React, { useState, useEffect } from 'react';
import { AuthProvider } from './context/AuthContext';
import { Sidebar, PageId } from './components/Sidebar';
import { Navbar } from './components/Navbar';
import { LandingPage } from './components/LandingPage';
import { DashboardView } from './components/DashboardView';
import { ProblemsView } from './components/ProblemsView';
import { ProblemWorkspace } from './components/ProblemWorkspace';
import { RoadmapView } from './components/RoadmapView';
import { MockInterviewView } from './components/MockInterviewView';
import { ProgressView } from './components/ProgressView';
import { NotesView } from './components/NotesView';
import { SettingsView } from './components/SettingsView';
import { AuthModal } from './components/AuthModal';
import { PracticeSetModal } from './components/PracticeSetModal';

export const AppContent: React.FC = () => {
  const [currentPage, setCurrentPage] = useState<PageId>('dashboard');
  const [activeProblemSlug, setActiveProblemSlug] = useState<string>('number-of-islands');
  const [socraticMode, setSocraticMode] = useState<boolean>(true);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState<boolean>(false);
  const [isAuthModalOpen, setIsAuthModalOpen] = useState<boolean>(false);
  const [isPracticeModalOpen, setIsPracticeModalOpen] = useState<boolean>(false);

  // Sync routing from URL Hash
  const syncFromHash = () => {
    const hash = window.location.hash.replace(/^#\/?/, '');
    if (!hash) return;
    const parts = hash.split('/');
    const page = parts[0];
    if (page === 'problem' || page === 'workspace') {
      setCurrentPage('workspace');
      if (parts[1]) setActiveProblemSlug(parts[1]);
    } else if (['dashboard', 'problems', 'roadmap', 'mock-interview', 'progress', 'notes', 'settings', 'landing', 'ai-coach', 'practice'].includes(page)) {
      setCurrentPage(page as PageId);
      if (parts[1]) setActiveProblemSlug(parts[1]);
    }
  };

  useEffect(() => {
    syncFromHash();
    window.addEventListener('hashchange', syncFromHash);
    return () => window.removeEventListener('hashchange', syncFromHash);
  }, []);

  const navigateTo = (page: PageId) => {
    setCurrentPage(page);
    window.location.hash = `#/${page}`;
  };

  const handleSelectProblem = (slug: string) => {
    setActiveProblemSlug(slug);
    setCurrentPage('workspace');
    window.location.hash = `#/problem/${slug}`;
  };

  const handleToggleSocratic = () => {
    setSocraticMode((prev) => !prev);
  };

  // If user is on the standalone Landing Page
  if (currentPage === 'landing') {
    return (
      <LandingPage
        onNavigate={navigateTo}
        onSelectProblem={handleSelectProblem}
      />
    );
  }

  return (
    <div className="flex flex-col h-screen bg-bg-primary text-text-primary overflow-hidden font-sans antialiased">
      {/* Top Navbar: Unified Navigation */}
      <Navbar
        currentPage={currentPage}
        onNavigate={navigateTo}
        onOpenMobileMenu={() => setIsMobileMenuOpen(true)}
        onOpenPracticeModal={() => setIsPracticeModalOpen(true)}
        onOpenAuthModal={() => setIsAuthModalOpen(true)}
        socraticMode={socraticMode}
        onToggleSocratic={handleToggleSocratic}
      />

      {/* Mobile-Only Slide-out Drawer */}
      <Sidebar
        currentPage={currentPage}
        onNavigate={navigateTo}
        onOpenAuthModal={() => setIsAuthModalOpen(true)}
        isOpenMobile={isMobileMenuOpen}
        onCloseMobile={() => setIsMobileMenuOpen(false)}
      />

      {/* Main Content Pane (Full Screen Width) */}
      <main className="flex-1 overflow-y-auto bg-bg-primary min-w-0">
        {currentPage === 'dashboard' && (
          <DashboardView
            onNavigate={navigateTo}
            onSelectProblem={handleSelectProblem}
            onOpenPracticeModal={() => setIsPracticeModalOpen(true)}
          />
        )}

        {currentPage === 'problems' && (
          <ProblemsView
            onSelectProblem={handleSelectProblem}
            onOpenPracticeModal={() => setIsPracticeModalOpen(true)}
          />
        )}

        {(currentPage === 'workspace' || currentPage === 'ai-coach' || currentPage === 'practice') && (
          <ProblemWorkspace
            slug={activeProblemSlug}
            socraticMode={socraticMode}
            onNavigateToRoadmap={() => navigateTo('roadmap')}
            onSelectProblem={handleSelectProblem}
          />
        )}

        {currentPage === 'roadmap' && (
          <RoadmapView
            onSelectProblem={handleSelectProblem}
          />
        )}

        {currentPage === 'mock-interview' && (
          <MockInterviewView />
        )}

        {currentPage === 'progress' && (
          <ProgressView />
        )}

        {currentPage === 'notes' && (
          <NotesView />
        )}

        {currentPage === 'settings' && (
          <SettingsView
            socraticMode={socraticMode}
            onToggleSocratic={handleToggleSocratic}
          />
        )}
      </main>

      {/* Modals */}
      <AuthModal
        isOpen={isAuthModalOpen}
        onClose={() => setIsAuthModalOpen(false)}
      />

      <PracticeSetModal
        isOpen={isPracticeModalOpen}
        onClose={() => setIsPracticeModalOpen(false)}
        onSelectProblem={handleSelectProblem}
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
