import React, { useId, useState } from 'react';
import {
  AlertCircle,
  ArrowRight,
  Building2,
  Code2,
  Eye,
  EyeOff,
  Lock,
  Mail,
  ShieldCheck,
  Sparkles,
  User as UserIcon,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { TeetCodeLogo } from './TeetCodeLogo';

export const LoginPage: React.FC = () => {
  const { login, register, setDemoUser } = useAuth();
  const formHeadingId = useId();
  const [isRegister, setIsRegister] = useState<boolean>(false);
  const [username, setUsername] = useState<string>('');
  const [password, setPassword] = useState<string>('');
  const [email, setEmail] = useState<string>('');
  const [fullName, setFullName] = useState<string>('');
  const [showPassword, setShowPassword] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);

  const switchMode = (registerMode: boolean) => {
    setIsRegister(registerMode);
    setErrorMsg('');
    setShowPassword(false);
    setUsername('');
    setPassword('');
    setEmail('');
    setFullName('');
  };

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
    } catch (err: any) {
      setErrorMsg(err.message || 'Authentication failed. Please check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  const handleQuickTanmay = async () => {
    setErrorMsg('');
    setLoading(true);
    try {
      await setDemoUser();
    } catch {
      setErrorMsg('Could not sign in as tanmay. Please ensure the backend server is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleCardMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    e.currentTarget.style.setProperty('--mx', `${e.clientX - rect.left}px`);
    e.currentTarget.style.setProperty('--my', `${e.clientY - rect.top}px`);
  };

  return (
    <div className="min-h-screen bg-[#121212] text-[#EFF1F6] relative overflow-hidden flex items-center justify-center p-4 sm:p-6">
      {/* Subtle Ambient Background */}
      <div
        aria-hidden="true"
        className="pointer-events-none fixed inset-0 bg-[radial-gradient(ellipse_at_top_left,rgba(255,161,22,0.08),transparent_48%),radial-gradient(ellipse_at_bottom_right,rgba(0,184,163,0.06),transparent_45%)]"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none fixed inset-0 opacity-[0.03]"
        style={{
          backgroundImage:
            'linear-gradient(to right, #ffffff 1px, transparent 1px), linear-gradient(to bottom, #ffffff 1px, transparent 1px)',
          backgroundSize: '36px 36px',
        }}
      />

      <div className="relative z-10 w-full max-w-5xl grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-10 items-center">
        {/* Left Column: Platform Showcase */}
        <div className="lg:col-span-6 space-y-6 text-center lg:text-left">
          <div className="inline-flex justify-center lg:justify-start">
            <TeetCodeLogo size="lg" />
          </div>

          <div className="space-y-3">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-[#1E1E1E] border border-[#2F2F2F] text-[11px] font-mono text-[#FFA116]">
              <Sparkles size={12} />
              <span>COMPANY-TARGETED DSA WORKSPACE</span>
            </div>
            <h1 className="text-2xl sm:text-3xl lg:text-[34px] font-bold tracking-tight text-white leading-tight">
              Master coding interviews with{' '}
              <span className="text-[#FFA116]">precision</span> &amp; private IDs.
            </h1>
            <p className="text-sm text-[#A1A1AA] max-w-md mx-auto lg:mx-0 leading-relaxed">
              Sign in with your private ID to keep your solved problems, submission history, streak, and notes isolated, or try the public demo ID.
            </p>
          </div>

          <div className="grid grid-cols-2 gap-3 max-w-md mx-auto lg:mx-0 text-left">
            <div className="p-3.5 rounded-xl bg-[#1A1A1A]/90 border border-[#2B2B2B] space-y-1">
              <div className="flex items-center gap-2 text-xs font-semibold text-white">
                <Building2 size={14} className="text-[#FFA116]" />
                <span>6 Top Companies</span>
              </div>
              <p className="text-[11px] text-[#858585] leading-snug">
                Amazon, Microsoft, Google, Atlassian, Goldman Sachs &amp; Adobe
              </p>
            </div>
            <div className="p-3.5 rounded-xl bg-[#1A1A1A]/90 border border-[#2B2B2B] space-y-1">
              <div className="flex items-center gap-2 text-xs font-semibold text-white">
                <Code2 size={14} className="text-[#00B8A3]" />
                <span>140+ Problems</span>
              </div>
              <p className="text-[11px] text-[#858585] leading-snug">
                Compiler support for Python 3, C++ &amp; Java
              </p>
            </div>
          </div>
        </div>

        {/* Right Column: Auth Card */}
        <div className="lg:col-span-6 w-full max-w-md mx-auto">
          <div
            onMouseMove={handleCardMouseMove}
            style={{ '--spotlight-color': 'rgba(255, 161, 22, 0.08)' } as React.CSSProperties}
            className="spotlight-card relative bg-[#1B1B1B]/95 backdrop-blur border border-[#303030] rounded-2xl p-6 space-y-5 shadow-2xl overflow-hidden"
          >
            <div className="pointer-events-none absolute top-0 left-8 right-8 h-[1.5px] bg-gradient-to-r from-transparent via-[#FFA116]/70 to-transparent" />

            {/* Segmented Mode Tabs */}
            <div className="grid grid-cols-2 p-1 rounded-xl bg-[#121212] border border-[#2A2A2A]">
              <button
                type="button"
                onClick={() => switchMode(false)}
                className={`py-2 rounded-lg text-xs font-semibold transition-all cursor-pointer ${
                  !isRegister
                    ? 'bg-[#262626] text-white shadow-sm border border-[#383838]'
                    : 'text-[#858585] hover:text-[#EFF1F6]'
                }`}
              >
                Sign In
              </button>
              <button
                type="button"
                onClick={() => switchMode(true)}
                className={`py-2 rounded-lg text-xs font-semibold transition-all cursor-pointer ${
                  isRegister
                    ? 'bg-[#262626] text-white shadow-sm border border-[#383838]'
                    : 'text-[#858585] hover:text-[#EFF1F6]'
                }`}
              >
                Create Account
              </button>
            </div>

            {/* Public Demo ID: tanmay only */}
            <div className="space-y-2">
              <button
                type="button"
                onClick={handleQuickTanmay}
                disabled={loading}
                className="group w-full p-3 rounded-xl bg-gradient-to-r from-[#FFA116] to-[#FFB340] hover:from-[#FFB03A] hover:to-[#FFC15E] text-black transition-all duration-300 shadow-[0_4px_20px_rgba(255,161,22,0.18)] hover:shadow-[0_6px_24px_rgba(255,161,22,0.32)] hover:-translate-y-0.5 flex items-center justify-between cursor-pointer disabled:opacity-50"
              >
                <div className="flex items-center gap-3 text-left">
                  <div className="w-8 h-8 rounded-lg bg-black/15 flex items-center justify-center font-bold text-sm">
                    T
                  </div>
                  <div>
                    <div className="text-xs font-bold leading-tight">
                      {loading ? 'Signing in...' : 'Continue as Tanmay'}
                    </div>
                    <div className="text-[10px] font-mono text-black/75">
                      Public Demo ID: tanmay
                    </div>
                  </div>
                </div>
                <ArrowRight size={16} className="group-hover:translate-x-1 transition-transform" />
              </button>
            </div>

            <div className="flex items-center gap-3 text-[11px] font-mono text-[#71717A]">
              <div className="flex-1 h-px bg-[#2C2C2C]" />
              <span id={formHeadingId}>
                {isRegister ? 'create a private ID' : 'or sign in with private ID'}
              </span>
              <div className="flex-1 h-px bg-[#2C2C2C]" />
            </div>

            {errorMsg && (
              <div
                role="alert"
                aria-live="polite"
                className="p-3 bg-red-950/40 border border-red-500/40 rounded-lg text-red-300 text-xs flex items-center gap-2"
              >
                <AlertCircle size={14} className="shrink-0 text-red-400" />
                <span>{errorMsg}</span>
              </div>
            )}

            <form onSubmit={handleSubmit} aria-labelledby={formHeadingId} className="space-y-3.5 text-xs">
              {isRegister && (
                <>
                  <div className="space-y-1">
                    <label htmlFor="login-fullname" className="text-[#A1A1AA] font-medium block">
                      Display Name
                    </label>
                    <input
                      id="login-fullname"
                      name="fullName"
                      type="text"
                      value={fullName}
                      onChange={(e) => setFullName(e.target.value)}
                      placeholder="Your name"
                      autoComplete="name"
                      enterKeyHint="next"
                      className="w-full p-2.5 bg-[#141414] border border-[#333333] rounded-lg text-white focus:outline-none focus:border-[#FFA116] transition-colors"
                    />
                  </div>
                  <div className="space-y-1">
                    <label htmlFor="login-email" className="text-[#A1A1AA] font-medium block">
                      Email <span className="text-[#FFA116]" aria-hidden="true">*</span>
                    </label>
                    <div className="relative">
                      <Mail size={13} className="absolute left-3 top-1/2 -translate-y-1/2 text-[#71717A]" />
                      <input
                        id="login-email"
                        name="email"
                        type="email"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        placeholder="you@example.com"
                        autoComplete="email"
                        spellCheck={false}
                        enterKeyHint="next"
                        required
                        className="w-full pl-9 pr-3 py-2.5 bg-[#141414] border border-[#333333] rounded-lg text-white focus:outline-none focus:border-[#FFA116] transition-colors"
                      />
                    </div>
                  </div>
                </>
              )}

              <div className="space-y-1">
                <label htmlFor="login-username" className="text-[#A1A1AA] font-medium block">
                  {isRegister ? 'Private Account ID (Username)' : 'Account ID or Email'}{' '}
                  <span className="text-[#FFA116]" aria-hidden="true">*</span>
                </label>
                <div className="relative">
                  <UserIcon size={13} className="absolute left-3 top-1/2 -translate-y-1/2 text-[#71717A]" />
                  <input
                    id="login-username"
                    name="username"
                    type="text"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder={isRegister ? 'choose-a-private-id' : 'Enter your ID or email'}
                    autoComplete="username"
                    autoCorrect="off"
                    autoCapitalize="none"
                    spellCheck={false}
                    enterKeyHint="next"
                    required
                    className="w-full pl-9 pr-3 py-2.5 bg-[#141414] border border-[#333333] rounded-lg text-white focus:outline-none focus:border-[#FFA116] transition-colors font-mono"
                  />
                </div>
              </div>

              <div className="space-y-1">
                <label htmlFor="login-password" className="text-[#A1A1AA] font-medium block">
                  Password <span className="text-[#FFA116]" aria-hidden="true">*</span>
                </label>
                <div className="relative">
                  <Lock size={13} className="absolute left-3 top-1/2 -translate-y-1/2 text-[#71717A]" />
                  <input
                    id="login-password"
                    name="password"
                    type={showPassword ? 'text' : 'password'}
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="••••••••"
                    autoComplete={isRegister ? 'new-password' : 'current-password'}
                    enterKeyHint="done"
                    minLength={4}
                    required
                    className="w-full pl-9 pr-10 py-2.5 bg-[#141414] border border-[#333333] rounded-lg text-white focus:outline-none focus:border-[#FFA116] transition-colors font-mono"
                  />
                  <button
                    type="button"
                    onClick={() => setShowPassword((prev) => !prev)}
                    aria-pressed={showPassword}
                    aria-label={showPassword ? 'Hide password' : 'Show password'}
                    className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 rounded text-[#71717A] hover:text-white transition-colors cursor-pointer"
                  >
                    {showPassword ? <EyeOff size={14} /> : <Eye size={14} />}
                  </button>
                </div>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full py-2.5 bg-[#2A2A2A] hover:bg-[#343434] border border-[#3C3C3C] hover:border-[#FFA116]/60 rounded-lg text-white font-semibold transition-all cursor-pointer disabled:opacity-50"
              >
                {loading ? 'Please wait...' : isRegister ? 'Create Private Account' : 'Sign In'}
              </button>

              <p className="text-[11px] text-[#71717A] flex items-center justify-center gap-1.5 pt-1">
                <ShieldCheck size={12} className="text-[#00B8A3] shrink-0" />
                <span>Personal IDs are private and never saved or shown publicly.</span>
              </p>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
};
