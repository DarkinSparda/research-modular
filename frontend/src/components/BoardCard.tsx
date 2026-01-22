import React from 'react';
import { Link } from 'react-router-dom';
import { Board } from '../types';

interface BoardCardProps {
  board: Board;
  onDelete: (id: number) => void;
}

const BoardCard: React.FC<BoardCardProps> = ({ board, onDelete }) => {
  return (
    <div className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow">
      <Link to={`/boards/${board.id}`}>
        <h3 className="text-xl font-semibold mb-2 text-gray-800 hover:text-blue-600">
          {board.title}
        </h3>
      </Link>
      <p className="text-gray-600 text-sm mb-3">Owner: {board.owner.name}</p>
      <p className="text-gray-400 text-xs mb-4">
        Created: {new Date(board.created_at).toLocaleDateString()}
      </p>
      <div className="flex justify-between items-center">
        <Link
          to={`/boards/${board.id}`}
          className="text-blue-500 hover:text-blue-700"
        >
          Open Board
        </Link>
        <button
          onClick={() => onDelete(board.id)}
          className="text-red-500 hover:text-red-700 text-sm"
        >
          Delete
        </button>
      </div>
    </div>
  );
};

export default BoardCard;
