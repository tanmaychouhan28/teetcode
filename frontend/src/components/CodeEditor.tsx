import React from 'react';
import Editor, { OnMount } from '@monaco-editor/react';

interface CodeEditorProps {
  value: string;
  onChange: (val: string) => void;
  language: string;
  fontSize?: number;
}

export const CodeEditor: React.FC<CodeEditorProps> = ({
  value,
  onChange,
  language,
  fontSize = 13
}) => {
  const getMonacoLanguage = (lang: string) => {
    switch (lang.toLowerCase()) {
      case 'cpp':
      case 'c++':
        return 'cpp';
      case 'python':
      case 'py':
        return 'python';
      case 'javascript':
      case 'js':
        return 'javascript';
      case 'java':
        return 'java';
      default:
        return 'cpp';
    }
  };

  const handleEditorDidMount: OnMount = (editor, monaco) => {
    monaco.editor.defineTheme('teetcode-dark', {
      base: 'vs-dark',
      inherit: true,
      rules: [
        { token: 'comment', foreground: '6A9955', fontStyle: 'italic' },
        { token: 'keyword', foreground: '569CD6' },
        { token: 'string', foreground: 'CE9178' },
        { token: 'number', foreground: 'B5CEA8' },
        { token: 'type', foreground: '4EC9B0' },
        { token: 'function', foreground: 'DCDCAA' },
      ],
      colors: {
        'editor.background': '#1E1E1E',
        'editor.foreground': '#D4D4D4',
        'editorCursor.foreground': '#FFA116',
        'editor.lineHighlightBackground': '#262626',
        'editorLineNumber.foreground': '#606060',
        'editorLineNumber.activeForeground': '#FFA116',
        'editorIndentGuide.background': '#333333',
        'editorIndentGuide.activeBackground': '#555555',
      }
    });
    monaco.editor.setTheme('teetcode-dark');
  };

  return (
    <div className="relative w-full h-full bg-[#1E1E1E] overflow-hidden">
      <Editor
        height="100%"
        width="100%"
        language={getMonacoLanguage(language)}
        value={value}
        theme="vs-dark"
        onMount={handleEditorDidMount}
        onChange={(val) => onChange(val || '')}
        options={{
          fontSize: fontSize,
          fontFamily: "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, monospace",
          fontLigatures: true,
          minimap: { enabled: false },
          scrollBeyondLastLine: false,
          automaticLayout: true,
          tabSize: 4,
          lineNumbers: 'on',
          renderLineHighlight: 'line',
          padding: { top: 12, bottom: 12 },
          cursorBlinking: 'smooth',
          smoothScrolling: true,
          bracketPairColorization: { enabled: true },
          guides: {
            bracketPairs: true,
            indentation: true,
          },
          folding: true,
          wordWrap: 'off',
        }}
      />
    </div>
  );
};

export default CodeEditor;
