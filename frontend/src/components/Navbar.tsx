import React, { useEffect, useRef, useState } from 'react';
import {
  Menu,
  Flame,
  User as UserIcon,
  LogOut,
  LogIn,
  Settings,
  ChevronDown
} from 'lucide-react';
import { PageId } from './Sidebar';
import { TeetCodeLogo } from './TeetCodeLogo';
import { useAuth } from '../context/AuthContext';
import { CompanyFilter, getCompanyTheme } from '../utils/companyTheme';

interface NavbarProps {
  currentPage: PageId;
  onNavigate: (page: PageId) => void;
  onOpenMobileMenu: () => void;
  onOpenAuthModal: () => void;
  activeCompany?: CompanyFilter;
}

export const Navbar: React.FC<NavbarProps> = ({
  currentPage,
  onNavigate,
  onOpenMobileMenu,
  onOpenAuthModal,
  activeCompany = 'All'
}) => {
  const { user, isAuthenticated, logout } = useAuth();
  const [profileDropdownOpen, setProfileDropdownOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(e.target as Node)) {
        setProfileDropdownOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const topNavLinks: { id: PageId; label: string }[] = [
    { id: 'notes', label: 'Notes' },
  ];

  const isThemedPage =
    currentPage === 'problems' ||
    (currentPage === 'workspace' && activeCompany !== 'All');
  const activeTheme = isThemedPage
    ? getCompanyTheme(activeCompany)
    : getCompanyTheme('Amazon');

  const accentIndicator = activeTheme.accentBg;

  return (
    <header
      className={`h-12 w-full bg-[#181818]/95 backdrop-blur border-b flex items-center z-30 sticky top-0 text-[#EFF1F6] select-none shrink-0 transition-colors duration-300 ${
        isThemedPage ? activeTheme.navbarBorder : 'border-[#2D2D2D]'
      }`}
    >
      <div className="w-full max-w-5xl mx-auto px-4 sm:px-6 flex items-center justify-between">
        {/* Left: Mobile Menu + Brand Logo (Home) + Core Nav */}
        <div className="flex items-center gap-3 sm:gap-5">
        <button
          onClick={onOpenMobileMenu}
          className="w-7 h-7 inline-flex items-center justify-center text-[#A1A1AA] hover:text-white rounded-md hover:bg-[#262626] lg:hidden transition-colors"
          title="Menu"
        >
          <Menu size={16} />
        </button>

        <button
          onClick={() => onNavigate('dashboard')}
          className="flex items-center cursor-pointer rounded-md px-1 py-0.5 hover:opacity-90 transition-opacity"
          title="Companies Home"
        >
          <TeetCodeLogo size="sm" />
        </button>

        <span className="hidden lg:block h-4 w-px bg-[#2E2E2E]" />

        <nav className="hidden lg:flex items-center gap-1">
          {topNavLinks.map((item) => {
            const isActive = currentPage === item.id;
            return (
              <button
                key={item.id}
                onClick={() => onNavigate(item.id)}
                className={`h-7 px-3 rounded-md transition-all inline-flex items-center relative text-[13px] font-medium leading-none cursor-pointer ${
                  isActive
                    ? 'text-white font-semibold bg-[#252525]'
                    : 'text-[#9CA3AF] hover:text-white hover:bg-[#222222]'
                }`}
              >
                <span>{item.label}</span>
                {isActive && (
                  <span className={`absolute bottom-[-10px] left-2.5 right-2.5 h-[2px] rounded-full transition-colors duration-300 ${accentIndicator}`} />
                )}
              </button>
            );
          })}
        </nav>
      </div>

      {/* Right: Compact Utility Cluster */}
      <div className="flex items-center gap-2">
        <div
          onClick={() => onNavigate('progress')}
          className="cursor-pointer h-7 inline-flex items-center gap-1.5 px-2.5 rounded-md bg-[#222222] border border-[#303030] hover:border-[#FFA116]/50 text-xs font-mono transition-colors leading-none"
          title={`${user?.streak ?? 0} day streak — View Profile`}
        >
          <Flame size={13} className="text-[#FFA116] fill-[#FFA116]/20" />
          <span className="font-bold text-[#FFA116] tabular-nums">{user?.streak ?? 0}</span>
        </div>

        <div className="relative" ref={dropdownRef}>
          {isAuthenticated && user ? (
            <button
              onClick={() => setProfileDropdownOpen(!profileDropdownOpen)}
              className={`h-7 pl-1 pr-2 rounded-full bg-[#222222] border transition-all cursor-pointer inline-flex items-center gap-1.5 ${
                currentPage === 'progress' || profileDropdownOpen
                  ? 'border-[#FFA116]/60 bg-[#282828]'
                  : 'border-[#333333] hover:border-[#4A4A4A]'
              }`}
              title={`Account: ${user.username}`}
            >
              <span className="w-5 h-5 rounded-full bg-[#2CBB5D] text-black font-bold text-[11px] inline-flex items-center justify-center leading-none">
                {user.full_name.charAt(0).toUpperCase()}
              </span>
              <span className="hidden sm:inline text-xs font-medium text-[#E5E7EB] max-w-[90px] truncate">
                {user.username}
              </span>
              <ChevronDown size={12} className="text-[#858585]" />
            </button>
          ) : (
            <button
              onClick={onOpenAuthModal}
              className="h-7 inline-flex items-center gap-1.5 px-3 rounded-md bg-[#242424] hover:bg-[#2E2E2E] border border-[#333333] text-[#EFF1F6] text-xs font-semibold transition-colors leading-none cursor-pointer"
            >
              <LogIn size={13} className="text-[#FFA116]" />
              <span>Sign In</span>
            </button>
          )}

          {profileDropdownOpen && isAuthenticated && user && (
            <div className="absolute right-0 mt-2 w-48 bg-[#222222] border border-[#353535] rounded-xl shadow-2xl py-1.5 z-50 text-xs font-sans">
              <div className="px-3 py-2 border-b border-[#303030]">
                <div className="font-semibold text-white truncate">{user.full_name}</div>
                <div className="text-[11px] font-mono text-[#858585] truncate">@{user.username}</div>
              </div>
              <button
                onClick={() => { onNavigate('progress'); setProfileDropdownOpen(false); }}
                className="w-full text-left px-3 py-2 hover:bg-[#2C2C2C] text-[#EFF1F6] flex items-center gap-2 cursor-pointer"
              >
                <UserIcon size={13} className="text-[#00B8A3]" />
                <span>Profile & Graphs</span>
              </button>
              <button
                onClick={() => { onNavigate('settings'); setProfileDropdownOpen(false); }}
                className="w-full text-left px-3 py-2 hover:bg-[#2C2C2C] text-[#EFF1F6] flex items-center gap-2 cursor-pointer"
              >
                <Settings size={13} className="text-[#A1A1AA]" />
                <span>Editor Settings</span>
              </button>
              <div className="border-t border-[#303030] my-1"></div>
              <button
                onClick={() => { logout(); setProfileDropdownOpen(false); }}
                className="w-full text-left px-3 py-2 hover:bg-[#2C2C2C] text-[#FF375F] flex items-center gap-2 cursor-pointer"
              >
                <LogOut size={13} />
                <span>Sign Out</span>
              </button>
            </div>
          )}
        </div>
        </div>
      </div>
    </header>
  );
};
