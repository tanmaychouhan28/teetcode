export type Difficulty = 'Easy' | 'Medium' | 'Hard';

export interface User {
  id: number;
  email: string;
  username: string;
  full_name: string;
  streak: number;
  created_at: string;
}

export interface ProblemListItem {
  id: number;
  leetcode_id: number;
  company: string;
  section_order: number;
  slug: string;
  title: string;
  difficulty: Difficulty;
  topics: string[];
  estimated_time: string;
  acceptance_rate: number;
  is_solved?: boolean;
  is_attempted?: boolean;
}

export interface TestCase {
  input: string;
  expected_output: string;
  is_hidden?: boolean;
}

export interface HintTier {
  level: number;
  title: string;
  content: string;
}

export interface ProblemDetail {
  id: number;
  leetcode_id: number;
  company: string;
  slug: string;
  title: string;
  difficulty: Difficulty;
  topics: string[];
  description: string;
  constraints: string[];
  examples: {
    input: string;
    output: string;
    explanation?: string;
  }[];
  starter_code: Record<string, string>;
  test_cases: TestCase[];
  hints: HintTier[];
  solution_explanation?: string;
  optimal_time_complexity: string;
  optimal_space_complexity: string;
  estimated_time: string;
}

export interface TestCaseResult {
  input: string;
  expected_output: string;
  actual_output: string;
  passed: boolean;
  execution_time_ms: number;
  error?: string | null;
}

export interface CodeRunResponse {
  status: 'Accepted' | 'Wrong Answer' | 'Runtime Error' | 'Time Limit Exceeded' | 'Security Error' | 'Execution Error';
  passed_count: number;
  total_count: number;
  execution_time_ms: number;
  memory_kb: number;
  results: TestCaseResult[];
  stdout?: string;
  stderr?: string;
}

export interface NoteItem {
  id: number;
  topic: string;
  title: string;
  content: string;
  tags: string[];
  created_at: string;
  updated_at: string;
}

export interface CompanyBreakdownItem {
  total: number;
  solved: number;
  easy: { solved: number; total: number };
  medium: { solved: number; total: number };
  hard: { solved: number; total: number };
}

export interface AnalyticsData {
  summary: {
    problems_solved: number;
    total_problems: number;
    current_streak: number;
    accuracy: number;
    weakest_topic: string;
    total_attempts: number;
    active_days_this_month: number;
  };
  company_breakdown?: Record<string, CompanyBreakdownItem>;
  velocity_history: { week: string; solved: number; accuracy: number }[];
  topic_breakdown: { topic: string; accuracy: number; solved: number; total: number; status: string }[];
  difficulty_distribution: {
    easy: { solved: number; total: number; percentage: number };
    medium: { solved: number; total: number; percentage: number };
    hard: { solved: number; total: number; percentage: number };
  };
}
