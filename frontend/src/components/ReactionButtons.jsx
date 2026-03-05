import React, { useState } from 'react';
import axios from 'axios';
import { toast } from 'sonner';
import { Flame, Brain, Eye, Search as SearchIcon, Scroll } from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const ReactionButtons = ({ document }) => {
  const [reactions, setReactions] = useState(document.reactions || {});
  const [activeReaction, setActiveReaction] = useState(null);

  const reactionTypes = [
    { type: 'explosive', icon: Flame, label: 'Explosive', color: 'text-orange-500' },
    { type: 'insightful', icon: Brain, label: 'Insightful', color: 'text-blue-500' },
    { type: 'disturbing', icon: Eye, label: 'Disturbing', color: 'text-purple-500' },
    { type: 'suspicious', icon: SearchIcon, label: 'Suspicious', color: 'text-yellow-500' },
    { type: 'historic', icon: Scroll, label: 'Historic', color: 'text-green-500' },
  ];

  const handleReaction = async (reactionType) => {
    try {
      // Generate a simple user ID (in a real app, use proper authentication)
      const userId = localStorage.getItem('userId') || (() => {
        const id = `user_${Date.now()}`;
        localStorage.setItem('userId', id);
        return id;
      })();

      await axios.post(`${API}/reactions`, {
        document_id: document.id,
        reaction_type: reactionType,
        user_id: userId,
      });

      setReactions((prev) => ({
        ...prev,
        [reactionType]: (prev[reactionType] || 0) + 1,
      }));
      
      setActiveReaction(reactionType);
      toast.success(`Reaction added: ${reactionType}`);
    } catch (error) {
      toast.error('Failed to add reaction');
    }
  };

  return (
    <div className="flex items-center space-x-2" data-testid="reaction-buttons">
      {reactionTypes.map(({ type, icon: Icon, label, color }) => (
        <button
          key={type}
          onClick={() => handleReaction(type)}
          className={`flex items-center space-x-1 px-2 py-1 rounded hover:bg-white/5 transition-all ${activeReaction === type ? 'bg-white/10' : ''}`}
          title={label}
          data-testid={`reaction-${type}`}
        >
          <Icon size={16} className={`${color} ${activeReaction === type ? 'scale-125' : ''} transition-transform`} />
          <span className="text-xs text-muted-foreground mono">
            {reactions[type] || 0}
          </span>
        </button>
      ))}
    </div>
  );
};

export default ReactionButtons;