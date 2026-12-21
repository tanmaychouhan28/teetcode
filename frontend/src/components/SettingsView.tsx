import React, { useState } from 'react';
import { Settings, Save, Check, Terminal } from 'lucide-react';

export const SettingsView: React.FC = () => {
  const [tabSize, setTabSize] = useState<number>(() => Number(localStorage.getItem('teetcode_tab_size')) || 4);
  const [fontSize, setFontSize] = useState<number>(() => Number(localStorage.getItem('teetcode_font_size')) || 13);
  const [saved, setSaved] = useState<boolean>(false);

  const handleSave = () => {
    localStorage.setItem('teetcode_tab_size', String(tabSize));
    localStorage.setItem('teetcode_font_size', String(fontSize));
    setSaved(true);
    setTimeout(() => setSaved(false), 2500);
  };

  return (
    <div className="p-4 sm:p-6 max-w-4xl mx-auto space-y-6 bg-[#1A1A1A] text-[#EFF1F6]">
      <div className="border-b border-[#333333] pb-5">
        <h1 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2.5">
          <Settings size={22} className="text-[#FFA116]" />
          <span>Editor Settings</span>
        </h1>
        <p className="text-xs sm:text-sm text-[#A1A1AA] mt-1">
          Customize code editor indentation and font size.
        </p>
      </div>

      <div className="space-y-6">
        <div className="p-6 bg-[#222222] border border-[#333333] rounded-2xl space-y-4 text-xs">
          <div className="border-b border-[#333333] pb-3">
            <h2 className="text-sm font-bold text-white uppercase tracking-wider flex items-center gap-2">
              <Terminal size={16} className="text-[#FFA116]" />
              <span>Editor Preferences</span>
            </h2>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div className="space-y-1.5">
              <label className="text-[#A1A1AA] font-medium">Tab Indentation:</label>
              <select
                value={tabSize}
                onChange={(e) => setTabSize(Number(e.target.value))}
                className="w-full p-2.5 bg-[#1A1A1A] border border-[#3C3C3C] rounded-lg text-white focus:outline-none focus:border-[#FFA116]"
              >
                <option value={2}>2 Spaces</option>
                <option value={4}>4 Spaces (Standard)</option>
              </select>
            </div>

            <div className="space-y-1.5">
              <label className="text-[#A1A1AA] font-medium">Font Size:</label>
              <select
                value={fontSize}
                onChange={(e) => setFontSize(Number(e.target.value))}
                className="w-full p-2.5 bg-[#1A1A1A] border border-[#3C3C3C] rounded-lg text-white focus:outline-none focus:border-[#FFA116]"
              >
                <option value={12}>12px (Compact)</option>
                <option value={13}>13px (Default)</option>
                <option value={14}>14px (Comfort)</option>
                <option value={16}>16px (Large)</option>
              </select>
            </div>
          </div>
        </div>

        <div className="flex justify-end">
          <button
            onClick={handleSave}
            className="px-6 py-2.5 bg-[#FFA116] text-black font-bold text-xs uppercase tracking-wider rounded-lg hover:bg-[#FFB03A] transition-all flex items-center gap-2 shadow-md cursor-pointer"
          >
            {saved ? <Check size={14} /> : <Save size={14} />}
            <span>{saved ? 'Preferences Saved' : 'Save Changes'}</span>
          </button>
        </div>
      </div>
    </div>
  );
};
