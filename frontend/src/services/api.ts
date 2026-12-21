import {
  ProblemListItem,
  ProblemDetail,
  CodeRunResponse,
  NoteItem,
  AnalyticsData,
  User
} from '../types';

const rawApiBase = import.meta.env.VITE_API_URL as string | undefined;
const API_BASE_URL = rawApiBase ? `${rawApiBase.replace(/\/$/, '')}/api` : '/api';

function getAuthHeader(): Record<string, string> {
  const token = localStorage.getItem('teetcode_token') || localStorage.getItem('dsa_coach_token');
  return token ? { Authorization: `Bearer ${token}` } : {};
}

export const api = {
  // Auth
  async login(username_or_email: string, password: string): Promise<{ access_token: string; user: User }> {
    const res = await fetch(`${API_BASE_URL}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username_or_email, password }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Login failed' }));
      throw new Error(err.detail || 'Invalid username/email or password');
    }
    return await res.json();
  },

  async register(username: string, email: string, password: string, full_name?: string): Promise<{ access_token: string; user: User }> {
    const res = await fetch(`${API_BASE_URL}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, email, password, full_name: full_name || username }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Registration failed' }));
      throw new Error(err.detail || 'Could not create account');
    }
    return await res.json();
  },

  async demoLogin(): Promise<{ access_token: string; user: User }> {
    const res = await fetch(`${API_BASE_URL}/auth/demo`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
    });
    if (!res.ok) {
      throw new Error('Demo login failed');
    }
    return await res.json();
  },

  async getMe(): Promise<User> {
    const res = await fetch(`${API_BASE_URL}/auth/me`, {
      headers: { ...getAuthHeader() }
    });
    if (!res.ok) throw new Error('Failed to fetch profile');
    return await res.json();
  },

  async logout(): Promise<void> {
    try {
      await fetch(`${API_BASE_URL}/auth/logout`, {
        method: 'POST',
        headers: { ...getAuthHeader() },
      });
    } catch {
      // Ignore network errors on logout
    }
  },

  // Problems
  async getProblems(filters?: {
    company?: string;
    topic?: string;
    difficulty?: string;
    status?: string;
    search?: string;
    sort?: string;
  }): Promise<ProblemListItem[]> {
    try {
      const params = new URLSearchParams();
      if (filters?.company) params.append('company', filters.company);
      if (filters?.topic) params.append('topic', filters.topic);
      if (filters?.difficulty) params.append('difficulty', filters.difficulty);
      if (filters?.status) params.append('status', filters.status);
      if (filters?.search) params.append('search', filters.search);
      if (filters?.sort) params.append('sort', filters.sort);

      const res = await fetch(`${API_BASE_URL}/problems?${params.toString()}`, {
        headers: { ...getAuthHeader() }
      });
      if (!res.ok) throw new Error('Failed to fetch problems');
      return await res.json();
    } catch {
      return [];
    }
  },

  async getProblem(slug: string): Promise<ProblemDetail | null> {
    try {
      const res = await fetch(`${API_BASE_URL}/problems/${slug}`, {
        headers: { ...getAuthHeader() }
      });
      if (!res.ok) return null;
      return await res.json();
    } catch {
      return null;
    }
  },

  // Code Execution & Submit
  async runCode(problemId: number, language: string, code: string, customTestcase?: string): Promise<CodeRunResponse> {
    try {
      const res = await fetch(`${API_BASE_URL}/code/run`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ problem_id: problemId, language, code, custom_testcase: customTestcase }),
      });
      if (!res.ok) {
        const errData = await res.json().catch(() => null);
        return {
          status: 'Runtime Error',
          passed_count: 0,
          total_count: 0,
          execution_time_ms: 0,
          memory_kb: 0,
          results: [],
          stderr: errData?.detail || `Execution failed (HTTP ${res.status}).`
        };
      }
      return await res.json();
    } catch {
      return {
        status: 'Runtime Error',
        passed_count: 0,
        total_count: 0,
        execution_time_ms: 0,
        memory_kb: 0,
        results: [],
        stderr: 'Could not connect to execution backend. Please ensure the server is running on port 8000.'
      };
    }
  },

  async submitCode(problemId: number, language: string, code: string): Promise<{
    submission_id?: number;
    execution: CodeRunResponse;
    complexity?: {
      time_complexity: string;
      space_complexity: string;
      best_time_complexity: string;
      best_space_complexity: string;
      is_optimal: boolean;
      reason: string;
    };
  }> {
    try {
      const res = await fetch(`${API_BASE_URL}/code/submit`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', ...getAuthHeader() },
        body: JSON.stringify({ problem_id: problemId, language, code }),
      });
      if (!res.ok) {
        const errData = await res.json().catch(() => null);
        return {
          execution: {
            status: 'Runtime Error',
            passed_count: 0,
            total_count: 0,
            execution_time_ms: 0,
            memory_kb: 0,
            results: [],
            stderr: errData?.detail || `Submission failed (HTTP ${res.status}). Please sign in again if your session expired.`
          }
        };
      }
      return await res.json();
    } catch {
      return {
        execution: {
          status: 'Runtime Error',
          passed_count: 0,
          total_count: 0,
          execution_time_ms: 0,
          memory_kb: 0,
          results: [],
          stderr: 'Could not connect to execution backend. Please ensure the server is running on port 8000.'
        }
      };
    }
  },

  async getSubmissions(problemId: number): Promise<any[]> {
    try {
      const res = await fetch(`${API_BASE_URL}/code/submissions/${problemId}`, {
        headers: { ...getAuthHeader() }
      });
      if (!res.ok) return [];
      return await res.json();
    } catch {
      return [];
    }
  },

  // Analytics
  async getAnalytics(): Promise<AnalyticsData> {
    try {
      const res = await fetch(`${API_BASE_URL}/analytics`, {
        headers: { ...getAuthHeader() }
      });
      if (!res.ok) throw new Error('Failed to fetch analytics');
      return await res.json();
    } catch {
      return {
        summary: {
          problems_solved: 0,
          total_problems: 0,
          current_streak: 0,
          accuracy: 0,
          weakest_topic: 'N/A',
          total_attempts: 0,
          active_days_this_month: 0
        },
        velocity_history: [],
        topic_breakdown: [],
        difficulty_distribution: {
          easy: { solved: 0, total: 0, percentage: 0 },
          medium: { solved: 0, total: 0, percentage: 0 },
          hard: { solved: 0, total: 0, percentage: 0 }
        }
      };
    }
  },

  // Notes
  async getNotes(topic?: string): Promise<NoteItem[]> {
    try {
      const url = topic ? `${API_BASE_URL}/notes?topic=${encodeURIComponent(topic)}` : `${API_BASE_URL}/notes`;
      const res = await fetch(url, { headers: { ...getAuthHeader() } });
      if (!res.ok) throw new Error('Failed to fetch notes');
      return await res.json();
    } catch {
      return [];
    }
  },

  async createNote(topic: string, title: string, content: string, tags?: string): Promise<NoteItem> {
    const res = await fetch(`${API_BASE_URL}/notes`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...getAuthHeader() },
      body: JSON.stringify({ topic, title, content, tags }),
    });
    if (!res.ok) throw new Error('Failed to create note');
    return await res.json();
  },

  async updateNote(id: number, title: string, content: string, topic?: string, tags?: string): Promise<NoteItem> {
    const res = await fetch(`${API_BASE_URL}/notes/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json', ...getAuthHeader() },
      body: JSON.stringify({ title, content, topic, tags }),
    });
    if (!res.ok) throw new Error('Failed to update note');
    return await res.json();
  },

  async deleteNote(id: number): Promise<void> {
    const res = await fetch(`${API_BASE_URL}/notes/${id}`, {
      method: 'DELETE',
      headers: { ...getAuthHeader() }
    });
    if (!res.ok) throw new Error('Failed to delete note');
  }
};
