import React, { useState } from 'react';
import { DragDropContext, DropResult } from '@hello-pangea/dnd';
import { BoardDetail, Task } from '../types';
import ListColumn from './ListColumn';
import TaskModal from './TaskModal';
import { createList, moveTask } from '../api';

interface KanbanBoardProps {
  board: BoardDetail;
  onBoardUpdate: () => void;
  onActivityRefresh?: () => void;
}

const KanbanBoard: React.FC<KanbanBoardProps> = ({ board, onBoardUpdate, onActivityRefresh }) => {
  const [selectedTask, setSelectedTask] = useState<Task | null>(null);
  const [isAddingList, setIsAddingList] = useState(false);
  const [newListTitle, setNewListTitle] = useState('');
  const [loading, setLoading] = useState(false);

  const handleDragEnd = async (result: DropResult) => {
    const { source, destination, draggableId } = result;

    if (!destination) return;
    if (
      source.droppableId === destination.droppableId &&
      source.index === destination.index
    ) {
      return;
    }

    const taskId = parseInt(draggableId.replace('task-', ''));
    const destListId = parseInt(destination.droppableId.replace('list-', ''));
    const newPosition = destination.index;

    try {
      await moveTask(taskId, destListId, newPosition);
      onBoardUpdate();
      onActivityRefresh?.();
    } catch (err) {
      console.error('Failed to move task:', err);
    }
  };

  const handleAddList = async () => {
    if (!newListTitle.trim()) return;
    setLoading(true);
    try {
      await createList(board.id, newListTitle);
      setNewListTitle('');
      setIsAddingList(false);
      onBoardUpdate();
    } catch (err) {
      console.error('Failed to create list:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleTaskUpdate = (updatedTask: Task) => {
    onBoardUpdate();
    onActivityRefresh?.();
  };

  const handleTaskDelete = (taskId: number) => {
    onBoardUpdate();
    onActivityRefresh?.();
  };

  return (
    <DragDropContext onDragEnd={handleDragEnd}>
      <div className="flex gap-4 overflow-x-auto pb-4 px-4">
        {board.lists.map((list) => (
          <ListColumn
            key={list.id}
            list={list}
            members={board.members}
            onTaskClick={setSelectedTask}
            onListUpdate={onBoardUpdate}
            onActivityRefresh={onActivityRefresh}
          />
        ))}

        <div className="flex-shrink-0 w-72">
          {isAddingList ? (
            <div className="bg-gray-200 rounded-lg p-3">
              <input
                type="text"
                value={newListTitle}
                onChange={(e) => setNewListTitle(e.target.value)}
                placeholder="Enter list title..."
                className="w-full px-3 py-2 rounded border focus:outline-none focus:ring-2 focus:ring-blue-500"
                onKeyDown={(e) => e.key === 'Enter' && handleAddList()}
                autoFocus
              />
              <div className="flex gap-2 mt-2">
                <button
                  onClick={handleAddList}
                  disabled={loading}
                  className="px-3 py-1 bg-blue-500 text-white rounded hover:bg-blue-600 disabled:opacity-50"
                >
                  Add List
                </button>
                <button
                  onClick={() => {
                    setIsAddingList(false);
                    setNewListTitle('');
                  }}
                  className="px-3 py-1 border rounded hover:bg-gray-100"
                >
                  Cancel
                </button>
              </div>
            </div>
          ) : (
            <button
              onClick={() => setIsAddingList(true)}
              className="w-full py-3 bg-gray-200 hover:bg-gray-300 rounded-lg text-gray-700 transition-colors"
            >
              + Add List
            </button>
          )}
        </div>
      </div>

      {selectedTask && (
        <TaskModal
          task={selectedTask}
          members={board.members}
          onClose={() => setSelectedTask(null)}
          onUpdate={handleTaskUpdate}
          onDelete={handleTaskDelete}
        />
      )}
    </DragDropContext>
  );
};

export default KanbanBoard;
