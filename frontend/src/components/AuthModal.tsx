import React, { useState } from 'react';
import { X, Sparkles, AlertCircle, Eye, EyeOff } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { TeetCodeLogo } from './TeetCodeLogo';

interface AuthModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const AuthModal: React.FC<AuthModalProps> = ({ isOpen, onClose }) => {
  const { login, register, setDemoUser } = useAuth();
  const [isRegister, setIsRegister] = useState<boolean>(false);
  const [username, setUsername] = useState<string>('');
  const [password, setPassword] = useState<string>('');
  const [email, setEmail] = useState<string>('');
  const [fullName, setFullName] = useState<string>('');
  const [showPassword, setShowPassword] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrorMsg('');
    setLoading(true);
    try {
      if (isRegister) {
        await register(username.trim(), email.trim(), password, fullName.trim() || username.trim());
      } else {
        await login(username.trim(), password);
      }
      onClose();
    } catch (err: any) {
      setErrorMsg(err.message || 'Authentication error. Please check your inputs.');
    } finally {
      setLoading(false);
    }
  };

  const handleQuickDemo = async () => {
    setErrorMsg('');
    setLoading(true);
    try {
      await setDemoUser();
      onClose();
    } catch {
      setErrorMsg('Could not initialize demo profile.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-xs">
      <div className="w-full max-w-md bg-[#222222] border border-[#333333] rounded-2xl p-6 space-y-5 shadow-2xl text-[#EFF1F6]">
        {/* Header */}
        <div className="flex items-center justify-between border-b border-[#333333] pb-3.5">
          <div className="flex items-center gap-2">
            <TeetCodeLogo size="sm" />
          </div>
          <button onClick={onClose} className="text-[#858585] hover:text-white rounded p-1 hover:bg-[#333333]">
            <X size={16} />
          </button>
        </div>

        {/* Quick Demo Access Button */}
        <div className="p-4 bg-gradient-to-br from-[#2A2A2A] to-[#202020] border border-[#3C3C3C] rounded-xl space-y-2.5">
          <div className="text-xs font-bold text-white flex items-center gap-1.5">
            <Sparkles size={13} className="text-[#FFA116]" />
            <span>Instant Demo Profile</span>
          </div>
          <p className="text-[11px] text-[#A1A1AA] leading-relaxed">
            Log in instantly with ID <code className="text-white">tanmay</code> to save your solved problems, submissions, and notes.
          </p>
          <button
            type="button"
            onClick={handleQuickDemo}
            disabled={loading}
            className="w-full py-2.5 rounded-lg bg-[#FFA116] text-black font-bold text-xs hover:bg-[#FFB03A] transition-colors shadow-sm disabled:opacity-50 cursor-pointer"
          >
            {loading ? 'Initializing...' : 'Continue as tanmay'}
          </button>
        </div>

        <div className="flex items-center gap-3 text-xs text-[#858585]">
          <div className="flex-1 h-px bg-[#333333]"></div>
          <span>or {isRegister ? 'create account' : 'sign in with credentials'}</span>
          <div className="flex-1 h-px bg-[#333333]"></div>
        </div>

        {errorMsg && (
          <div className="p-3 bg-red-950/40 border border-red-500/40 rounded-lg text-red-300 text-xs flex items-center gap-2">
            <AlertCircle size={14} className="shrink-0 text-red-400" />
            <span>{errorMsg}</span>
          </div>
        )}

        {/* Form */}
        <form onSubmit={handleSubmit} className="space-y-3.5 text-xs">
          {isRegister && (
            <>
              <div className="space-y-1">
                <label className="text-[#A1A1AA] font-medium block">Full Name:</label>
                <input
                  type="text"
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  className="w-full p-2.5 bg-[#1A1A1A] border border-[#3C3C3C] rounded-lg text-white focus:outline-none focus:border-[#FFA116]"
                />
              </div>
              <div className="space-y-1">
                <label className="text-[#A1A1AA] font-medium block">Email Address:</label>
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                  className="w-full p-2.5 bg-[#1A1A1A] border border-[#3C3C3C] rounded-lg text-white focus:outline-none focus:border-[#FFA116]"
                />
              </div>
            </>
          )}

          <div className="space-y-1">
            <label htmlFor="modal-username" className="text-[#A1A1AA] font-medium block">Username or Email:</label>
            <input
              id="modal-username"
              name="username"
              type="text"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              autoComplete="username"
              autoCorrect="off"
              autoCapitalize="none"
              spellCheck={false}
              required
              className="w-full p-2.5 bg-[#1A1A1A] border border-[#3C3C3C] rounded-lg text-white focus:outline-none focus:border-[#FFA116]"
            />
          </div>

          <div className="space-y-1">
            <label htmlFor="modal-password" className="text-[#A1A1AA] font-medium block">Password:</label>
            <div className="relative">
              <input
                id="modal-password"
                name="password"
                type={showPassword ? 'text' : 'password'}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                autoComplete={isRegister ? 'new-password' : 'current-password'}
                required
                className="w-full p-2.5 pr-9 bg-[#1A1A1A] border border-[#3C3C3C] rounded-lg text-white focus:outline-none focus:border-[#FFA116]"
              />
              <button
                type="button"
                onClick={() => setShowPassword((prev) => !prev)}
                aria-pressed={showPassword}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 text-[#858585] hover:text-white cursor-pointer"
              >
                {showPassword ? <EyeOff size={14} /> : <Eye size={14} />}
              </button>
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-2.5 bg-[#333333] border border-[#444444] rounded-lg text-white hover:bg-[#444444] hover:border-white font-bold transition-colors shadow-sm disabled:opacity-50"
          >
            {loading ? 'Authenticating...' : isRegister ? 'Create TeetCode Account' : 'Sign In'}
          </button>

          <div className="text-center pt-2">
            <button
              type="button"
              onClick={() => {
                setIsRegister(!isRegister);
                setErrorMsg('');
              }}
              className="text-[11px] text-[#A1A1AA] hover:text-[#FFA116] underline"
            >
              {isRegister ? 'Already have an account? Sign In' : "Don't have an account? Register on TeetCode"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
