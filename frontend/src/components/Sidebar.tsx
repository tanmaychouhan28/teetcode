import React from 'react';
import {
  LayoutDashboard,
  Flame,
  User as UserIcon,
  FileText,
  Settings,
  LogOut,
  LogIn,
  X
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { TeetCodeLogo } from './TeetCodeLogo';

export type PageId =
  | 'dashboard'
  | 'problems'
  | 'workspace'
  | 'progress'
  | 'notes'
  | 'settings';

interface SidebarProps {
  currentPage: PageId;
  onNavigate: (page: PageId) => void;
  onOpenAuthModal: () => void;
  isOpenMobile: boolean;
  onCloseMobile: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  currentPage,
  onNavigate,
  onOpenAuthModal,
  isOpenMobile,
  onCloseMobile
}) => {
  const { user, isAuthenticated, logout } = useAuth();

  const navItems: { id: PageId; label: string; icon: React.ReactNode }[] = [
    { id: 'dashboard', label: 'Companies', icon: <LayoutDashboard size={17} /> },
    { id: 'notes', label: 'Notes', icon: <FileText size={17} /> },
    { id: 'progress', label: 'Profile', icon: <UserIcon size={17} /> },
    { id: 'settings', label: 'Settings', icon: <Settings size={17} /> },
  ];

  const handleItemClick = (id: PageId) => {
    onNavigate(id);
    onCloseMobile();
  };

  return (
    <>
      {isOpenMobile && (
        <div
          className="fixed inset-0 bg-black/80 backdrop-blur-xs z-50 lg:hidden"
          onClick={onCloseMobile}
        />
      )}

      <aside className={`
        fixed top-0 left-0 bottom-0 z-50 lg:hidden
        w-72 bg-[#1F1F1F] border-r border-[#333333]
        flex flex-col justify-between shadow-2xl
        transition-transform duration-200 ease-in-out select-none
        ${isOpenMobile ? 'translate-x-0' : '-translate-x-full pointer-events-none'}
      `}>
        <div>
          <div className="h-14 px-4 flex items-center justify-between border-b border-[#333333] bg-[#1A1A1A]">
            <button
              onClick={() => handleItemClick('dashboard')}
              className="flex items-center gap-2.5 text-left group cursor-pointer"
            >
              <TeetCodeLogo size="sm" />
            </button>
            <button
              onClick={onCloseMobile}
              className="p-1.5 text-[#858585] hover:text-white rounded-md hover:bg-[#282828] transition-colors"
              title="Close Navigation"
            >
              <X size={18} />
            </button>
          </div>

          <nav className="p-2 space-y-0.5 mt-2">
            {navItems.map((item) => {
              const isActive = currentPage === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => handleItemClick(item.id)}
                  className={`
                    w-full flex items-center gap-3 px-3 py-2.5 text-xs font-medium rounded-md
                    transition-all text-left
                    ${isActive
                      ? 'bg-[#2A2A2A] text-white font-semibold border-l-2 border-[#FFA116] shadow-sm'
                      : 'text-[#A1A1AA] hover:text-white hover:bg-[#252525]'
                    }
                  `}
                >
                  <span className={isActive ? 'text-[#FFA116]' : 'text-[#858585]'}>
                    {item.icon}
                  </span>
                  <span>{item.label}</span>
                </button>
              );
            })}
          </nav>
        </div>

        <div className="p-3 border-t border-[#333333] bg-[#1A1A1A]">
          {isAuthenticated && user ? (
            <div className="space-y-2.5">
              <div
                onClick={() => handleItemClick('progress')}
                className="p-2.5 bg-[#262626] border border-[#333333] rounded-md flex items-center justify-between cursor-pointer hover:border-[#FFA116]/50 transition-colors"
              >
                <div className="flex items-center gap-2">
                  <div className="w-6 h-6 rounded bg-[#FFA116]/10 border border-[#FFA116]/30 text-[#FFA116] flex items-center justify-center">
                    <Flame size={14} className="text-[#FFA116]" />
                  </div>
                  <div>
                    <div className="text-[11px] font-mono text-white font-bold leading-none">
                      {user.streak ?? 0} DAYS
                    </div>
                    <div className="text-[10px] text-[#858585] font-mono">Current Streak</div>
                  </div>
                </div>
              </div>

              <div className="flex items-center justify-between pt-1">
                <div className="flex items-center gap-2.5 min-w-0">
                  <div className="w-7 h-7 rounded-full bg-[#2CBB5D] text-black flex items-center justify-center font-bold text-xs">
                    {user.full_name.charAt(0).toUpperCase()}
                  </div>
                  <div className="truncate">
                    <div className="text-xs font-semibold text-white truncate">{user.full_name}</div>
                    <div className="text-[10px] font-mono text-[#858585] truncate">@{user.username}</div>
                  </div>
                </div>
                <button
                  onClick={logout}
                  title="Sign Out"
                  className="p-1.5 text-[#858585] hover:text-[#FF375F] rounded hover:bg-[#262626] transition-colors"
                >
                  <LogOut size={14} />
                </button>
              </div>
            </div>
          ) : (
            <button
              onClick={() => { onOpenAuthModal(); onCloseMobile(); }}
              className="w-full py-2 rounded-md bg-[#FFA116] text-black font-bold text-xs hover:bg-[#FFB03A] transition-colors flex items-center justify-center gap-1.5"
            >
              <LogIn size={13} />
              <span>Sign In</span>
            </button>
          )}
        </div>
      </aside>
    </>
  );
};
