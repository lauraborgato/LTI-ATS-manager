export type UserRole = 'admin' | 'recruiter' | 'hiring_manager' | 'candidate'

export interface User {
  id: number
  email: string
  full_name: string
  role: UserRole
}

export interface Candidate {
  id: number
  full_name: string
  email: string
  phone: string
  status: CandidateStatus
  applied_at: string
  job_id: number
}

export type CandidateStatus =
  | 'applied'
  | 'screening'
  | 'interview'
  | 'offer'
  | 'hired'
  | 'rejected'

export interface Job {
  id: number
  title: string
  department: string
  status: 'open' | 'closed' | 'draft'
  created_at: string
}

export interface PaginatedResponse<T> {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}
