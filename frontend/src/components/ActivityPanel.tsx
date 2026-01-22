import React from 'react';
import { ActivityLog } from '../types';

interface ActivityPanelProps {
  activities: ActivityLog[];
  loading?: boolean;
}

const iconForAction = (action: ActivityLog['action']) => {
  switch (action) {
    case 'task_created':
      return '+';
    case 'task_updated':
      return '~';
    case 'task_deleted':
      return 'x';
    case 'task_moved':
      return '>';
    default:
      return '-';
  }
};

const labelForAction = (action: ActivityLog['action']) => {
  switch (action) {
    case 'task_created':
      return 'created';
    case 'task_updated':
      return 'updated';
    case 'task_deleted':
      return 'deleted';
    case 'task_moved':
      return 'moved';
    default:
      return 'updated';
  }
};

const formatRelativeTime = (value: string) => {
  const timestamp = new Date(value).getTime();
  if (Number.isNaN(timestamp)) return '';
  const diffMs = Date.now() - timestamp;
  const diffSeconds = Math.max(Math.floor(diffMs / 1000), 0);
  if (diffSeconds < 60) return 'just now';
  const diffMinutes = Math.floor(diffSeconds / 60);
  if (diffMinutes < 60) return `${diffMinutes} minute${diffMinutes === 1 ? '' : 's'} ago`;
  const diffHours = Math.floor(diffMinutes / 60);
  if (diffHours < 24) return `${diffHours} hour${diffHours === 1 ? '' : 's'} ago`;
  const diffDays = Math.floor(diffHours / 24);
  if (diffDays < 7) return `${diffDays} day${diffDays === 1 ? '' : 's'} ago`;
  return new Date(value).toLocaleDateString();
};

const describeActivity = (activity: ActivityLog) => {
  const actionLabel = labelForAction(activity.action);
  const taskLabel = activity.details ? `'${activity.details}'` : 'a task';
  return `${activity.user.name} ${actionLabel} ${taskLabel}`;
};

const ActivityPanel: React.FC<ActivityPanelProps> = ({ activities, loading }) => {
  const visibleActivities = activities.slice(0, 20);

  return (
    <div className="h-full flex flex-col">
      <div className="px-4 py-4 border-b">
        <h2 className="text-lg font-semibold text-gray-800">Activity</h2>
        <p className="text-xs text-gray-500">Last updates on this board</p>
      </div>
      <div className="flex-1 overflow-y-auto">
        {loading ? (
          <div className="px-4 py-4 text-sm text-gray-500">Loading activity...</div>
        ) : visibleActivities.length === 0 ? (
          <div className="px-4 py-4 text-sm text-gray-500">No activity yet.</div>
        ) : (
          <div className="divide-y">
            {visibleActivities.map((activity) => (
              <div key={activity.id} className="px-4 py-3 flex gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gray-100 text-gray-600 text-sm font-semibold">
                  {iconForAction(activity.action)}
                </div>
                <div className="flex-1">
                  <div className="text-sm text-gray-800">{describeActivity(activity)}</div>
                  <div className="text-xs text-gray-500">{formatRelativeTime(activity.created_at)}</div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default ActivityPanel;
