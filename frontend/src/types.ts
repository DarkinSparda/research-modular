export interface User {
  id: number;
  email: string;
  name: string;
}

export interface AuthResponse {
  user: User;
  token: string;
}

export interface Owner {
  id: number;
  name: string;
}

export interface Board {
  id: number;
  title: string;
  owner: Owner;
  created_at: string;
}

export interface Member {
  id: number;
  user: User;
  role: string;
}

export interface Task {
  id: number;
  title: string;
  description: string | null;
  position: number;
  list_id?: number;
  assignee_id: number | null;
  due_date: string | null;
}

export interface List {
  id: number;
  title: string;
  position: number;
  tasks: Task[];
}

export interface BoardDetail {
  id: number;
  title: string;
  owner: Owner;
  members: Member[];
  lists: List[];
}

export type ActivityAction = 'task_created' | 'task_updated' | 'task_deleted' | 'task_moved';

export interface ActivityLog {
  id: number;
  action: ActivityAction;
  task_id: number | null;
  details: string | null;
  created_at: string;
  user: {
    id: number;
    name: string;
  };
}
