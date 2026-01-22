import React, { useEffect, useState } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { useDispatch, useSelector } from 'react-redux';
import { RootState, setCurrentBoard, logout } from '../store';
import { getBoard, addMember, removeMember, updateBoard, getBoardActivity } from '../api';
import KanbanBoard from '../components/KanbanBoard';
import ActivityPanel from '../components/ActivityPanel';
import { ActivityLog } from '../types';

const BoardDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const { currentBoard } = useSelector((state: RootState) => state.boards);
  const { user } = useSelector((state: RootState) => state.auth);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showMemberModal, setShowMemberModal] = useState(false);
  const [newMemberEmail, setNewMemberEmail] = useState('');
  const [newMemberRole, setNewMemberRole] = useState('member');
  const [isEditingTitle, setIsEditingTitle] = useState(false);
  const [editTitle, setEditTitle] = useState('');
  const [activityLogs, setActivityLogs] = useState<ActivityLog[]>([]);
  const [activityLoading, setActivityLoading] = useState(false);
  const [showActivityPanel, setShowActivityPanel] = useState(true);

  const loadBoard = async () => {
    if (!id) return;
    try {
      const board = await getBoard(parseInt(id));
      dispatch(setCurrentBoard(board));
      setEditTitle(board.title);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to load board');
    } finally {
      setLoading(false);
    }
  };

  const loadActivity = async () => {
    if (!id) return;
    setActivityLoading(true);
    try {
      const logs = await getBoardActivity(parseInt(id));
      setActivityLogs(logs);
    } catch (err: any) {
      console.error('Failed to load activity:', err);
    } finally {
      setActivityLoading(false);
    }
  };

  useEffect(() => {
    loadBoard();
    loadActivity();
    return () => {
      dispatch(setCurrentBoard(null));
    };
  }, [id]);

  const handleAddMember = async () => {
    if (!newMemberEmail.trim() || !currentBoard) return;
    try {
      await addMember(currentBoard.id, newMemberEmail, newMemberRole);
      setNewMemberEmail('');
      setShowMemberModal(false);
      loadBoard();
      loadActivity();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to add member');
    }
  };

  const handleRemoveMember = async (userId: number) => {
    if (!currentBoard) return;
    if (!window.confirm('Remove this member from the board?')) return;
    try {
      await removeMember(currentBoard.id, userId);
      loadBoard();
      loadActivity();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to remove member');
    }
  };

  const handleUpdateTitle = async () => {
    if (!editTitle.trim() || !currentBoard || editTitle === currentBoard.title) {
      setIsEditingTitle(false);
      return;
    }
    try {
      await updateBoard(currentBoard.id, editTitle);
      loadBoard();
      loadActivity();
      setIsEditingTitle(false);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to update board');
    }
  };

  const handleLogout = () => {
    dispatch(logout());
    navigate('/login');
  };

  const isAdmin = currentBoard?.members.some(
    (m) => m.user.id === user?.id && m.role === 'admin'
  );

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl text-gray-600">Loading...</div>
      </div>
    );
  }

  if (error && !currentBoard) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="text-xl text-red-600 mb-4">{error}</div>
          <Link to="/boards" className="text-blue-500 hover:underline">
            Back to boards
          </Link>
        </div>
      </div>
    );
  }

  if (!currentBoard) return null;

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col">
      <header className="bg-white shadow">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <div className="flex items-center gap-4">
            <Link to="/boards" className="text-gray-600 hover:text-gray-800">
              &larr; Back
            </Link>
            {isEditingTitle ? (
              <input
                type="text"
                value={editTitle}
                onChange={(e) => setEditTitle(e.target.value)}
                onBlur={handleUpdateTitle}
                onKeyDown={(e) => e.key === 'Enter' && handleUpdateTitle()}
                className="text-2xl font-bold border-b-2 border-blue-500 outline-none"
                autoFocus
              />
            ) : (
              <h1
                className={`text-2xl font-bold text-gray-800 ${
                  isAdmin ? 'cursor-pointer hover:text-blue-600' : ''
                }`}
                onClick={() => isAdmin && setIsEditingTitle(true)}
              >
                {currentBoard.title}
              </h1>
            )}
          </div>
          <div className="flex items-center gap-4">
            <button
              onClick={() => setShowActivityPanel((prev) => !prev)}
              className="px-3 py-2 border rounded text-gray-600 hover:text-gray-800 hover:border-gray-400"
            >
              {showActivityPanel ? 'Hide Activity' : 'Show Activity'}
            </button>
            {isAdmin && (
              <button
                onClick={() => setShowMemberModal(true)}
                className="px-4 py-2 bg-green-500 text-white rounded hover:bg-green-600"
              >
                Add Member
              </button>
            )}
            <span className="text-gray-600">{user?.name}</span>
            <button
              onClick={handleLogout}
              className="px-4 py-2 text-red-600 hover:text-red-800"
            >
              Logout
            </button>
          </div>
        </div>
      </header>

      {error && (
        <div className="container mx-auto px-4 mt-4">
          <div className="p-3 bg-red-100 text-red-700 rounded">{error}</div>
        </div>
      )}

      <div className="bg-white shadow-sm border-b">
        <div className="container mx-auto px-4 py-2">
          <div className="flex items-center gap-2 text-sm">
            <span className="text-gray-500">Members:</span>
            {currentBoard.members.map((member) => (
              <span
                key={member.id}
                className={`inline-flex items-center px-2 py-1 rounded text-sm ${
                  member.role === 'admin'
                    ? 'bg-purple-100 text-purple-700'
                    : 'bg-gray-100 text-gray-700'
                }`}
              >
                {member.user.name}
                {member.role === 'admin' && ' (Admin)'}
                {isAdmin && member.user.id !== currentBoard.owner.id && (
                  <button
                    onClick={() => handleRemoveMember(member.user.id)}
                    className="ml-1 text-red-500 hover:text-red-700"
                  >
                    &times;
                  </button>
                )}
              </span>
            ))}
          </div>
        </div>
      </div>

      <main className="flex-1 overflow-x-auto py-6">
        <div className="container mx-auto px-4 flex gap-6">
          <div className="flex-1 min-w-0">
            <KanbanBoard
              board={currentBoard}
              onBoardUpdate={loadBoard}
              onActivityRefresh={loadActivity}
            />
          </div>
          {showActivityPanel && (
            <aside className="w-72 flex-shrink-0">
              <div className="bg-white rounded-lg shadow-sm border h-[70vh] flex flex-col">
                <ActivityPanel activities={activityLogs} loading={activityLoading} />
              </div>
            </aside>
          )}
        </div>
      </main>

      {showMemberModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg shadow-xl p-6 w-full max-w-md mx-4">
            <h2 className="text-xl font-semibold mb-4">Add Member</h2>
            <div className="space-y-4">
              <div>
                <label className="block text-gray-700 mb-1">Email</label>
                <input
                  type="email"
                  value={newMemberEmail}
                  onChange={(e) => setNewMemberEmail(e.target.value)}
                  className="w-full px-3 py-2 border rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="user@example.com"
                />
              </div>
              <div>
                <label className="block text-gray-700 mb-1">Role</label>
                <select
                  value={newMemberRole}
                  onChange={(e) => setNewMemberRole(e.target.value)}
                  className="w-full px-3 py-2 border rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  <option value="member">Member</option>
                  <option value="admin">Admin</option>
                </select>
              </div>
            </div>
            <div className="flex justify-end gap-2 mt-6">
              <button
                onClick={() => {
                  setShowMemberModal(false);
                  setNewMemberEmail('');
                }}
                className="px-4 py-2 border rounded hover:bg-gray-50"
              >
                Cancel
              </button>
              <button
                onClick={handleAddMember}
                className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
              >
                Add Member
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default BoardDetailPage;
