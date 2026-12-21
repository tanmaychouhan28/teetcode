from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

# Auth Schemas
class UserRegister(BaseModel):
    email: EmailStr
    username: str
    password: str
    full_name: Optional[str] = "Tanmay"

class UserLogin(BaseModel):
    username_or_email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    full_name: str
    streak: int
    created_at: datetime

    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

# Problem Schemas
class ProblemListItem(BaseModel):
    id: int
    leetcode_id: int
    company: str
    section_order: int = 0
    slug: str
    title: str
    difficulty: str
    topics: List[str]
    estimated_time: str
    acceptance_rate: float
    is_solved: Optional[bool] = False
    is_attempted: Optional[bool] = False

class ProblemDetail(BaseModel):
    id: int
    leetcode_id: int
    company: str
    slug: str
    title: str
    difficulty: str
    topics: List[str]
    description: str
    constraints: List[str]
    examples: List[Dict[str, Any]]
    starter_code: Dict[str, str]
    test_cases: List[Dict[str, Any]]
    hints: List[Dict[str, Any]]
    solution_explanation: Optional[str] = None
    optimal_time_complexity: str
    optimal_space_complexity: str
    estimated_time: str

# Code Execution Schemas
class CodeRunRequest(BaseModel):
    problem_id: int
    language: str # python, cpp, java
    code: str = Field(..., max_length=50000)
    custom_testcase: Optional[str] = Field(default=None, max_length=10000)

class TestCaseResult(BaseModel):
    input: str
    expected_output: str
    actual_output: str
    passed: bool
    execution_time_ms: float
    error: Optional[str] = None

class CodeRunResponse(BaseModel):
    status: str # Accepted, Wrong Answer, Runtime Error, Time Limit Exceeded, Compilation Error
    passed_count: int
    total_count: int
    execution_time_ms: float
    memory_kb: float
    results: List[TestCaseResult]
    stdout: Optional[str] = None
    stderr: Optional[str] = None

# Submission Schemas
class SubmissionCreate(BaseModel):
    problem_id: int
    language: str
    code: str = Field(..., max_length=50000)

# Practice Generation
class PracticeGenerateRequest(BaseModel):
    topic: str
    difficulty: str
    count: int = 5
    goal: str = "Prepare for interviews"

# Notes
class NoteCreate(BaseModel):
    topic: str
    title: str
    content: str
    tags: Optional[str] = ""

class NoteUpdate(BaseModel):
    title: Optional[str] = None
    topic: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[str] = None
