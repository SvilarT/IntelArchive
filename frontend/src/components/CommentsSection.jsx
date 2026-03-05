import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import axios from 'axios';
import { MessageSquare, Send, ThumbsUp } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const CommentsSection = ({ documentId }) => {
  const [newComment, setNewComment] = useState('');
  const [userName, setUserName] = useState('');
  const queryClient = useQueryClient();

  const { data: comments, isLoading } = useQuery({
    queryKey: ['comments', documentId],
    queryFn: async () => {
      const response = await axios.get(`${API}/comments/${documentId}`);
      return response.data;
    },
  });

  const createCommentMutation = useMutation({
    mutationFn: async (commentData) => {
      const response = await axios.post(`${API}/comments`, commentData);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['comments', documentId]);
      setNewComment('');
      toast.success('Comment posted successfully');
    },
    onError: () => {
      toast.error('Failed to post comment');
    },
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (!newComment.trim()) {
      toast.error('Comment cannot be empty');
      return;
    }
    
    if (!userName.trim()) {
      toast.error('Please enter your name');
      return;
    }

    createCommentMutation.mutate({
      document_id: documentId,
      user_name: userName.trim(),
      content: newComment.trim(),
    });
  };

  return (
    <div className="space-y-6" data-testid="comments-section">
      <div className="flex items-center space-x-2">
        <MessageSquare className="text-primary" size={20} />
        <h2 className="text-xs font-bold tracking-wider text-muted-foreground">
          DISCUSSION ({comments?.length || 0})
        </h2>
      </div>

      {/* Comment Form */}
      <form onSubmit={handleSubmit} className="space-y-4" data-testid="comment-form">
        <div>
          <input
            type="text"
            placeholder="Your name"
            value={userName}
            onChange={(e) => setUserName(e.target.value)}
            className="w-full bg-white/5 border border-white/10 px-4 py-3 text-sm focus:border-primary outline-none transition-colors"
            data-testid="comment-name-input"
          />
        </div>
        <div className="relative">
          <textarea
            placeholder="Share your analysis or insights..."
            value={newComment}
            onChange={(e) => setNewComment(e.target.value)}
            rows={4}
            className="w-full bg-white/5 border border-white/10 px-4 py-3 text-sm focus:border-primary outline-none transition-colors resize-none"
            data-testid="comment-text-input"
          />
        </div>
        <div className="flex justify-end">
          <Button
            type="submit"
            disabled={createCommentMutation.isPending}
            className="btn-primary flex items-center space-x-2"
            data-testid="submit-comment-btn"
          >
            <span>{createCommentMutation.isPending ? 'POSTING...' : 'POST COMMENT'}</span>
            <Send size={14} />
          </Button>
        </div>
      </form>

      {/* Comments List */}
      <div className="space-y-4" data-testid="comments-list">
        {isLoading ? (
          <div className="text-center py-8 text-muted-foreground">Loading comments...</div>
        ) : comments && comments.length > 0 ? (
          comments.map((comment) => (
            <div
              key={comment.id}
              className="bg-white/5 border border-white/10 p-4 space-y-2"
              data-testid={`comment-${comment.id}`}
            >
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <span className="text-sm font-bold mono" data-testid="comment-author">
                    {comment.user_name}
                  </span>
                  <span className="text-xs text-muted-foreground mono">
                    {new Date(comment.created_at).toLocaleDateString('en-US', {
                      month: 'short',
                      day: 'numeric',
                      year: 'numeric',
                      hour: '2-digit',
                      minute: '2-digit',
                    })}
                  </span>
                </div>
                <button
                  className="flex items-center space-x-1 text-xs text-muted-foreground hover:text-foreground transition-colors"
                  data-testid="comment-upvote-btn"
                >
                  <ThumbsUp size={12} />
                  <span>{comment.upvotes || 0}</span>
                </button>
              </div>
              <p className="text-sm text-foreground/90" data-testid="comment-content">
                {comment.content}
              </p>
            </div>
          ))
        ) : (
          <div className="text-center py-8 text-muted-foreground" data-testid="no-comments">
            No comments yet. Be the first to share your analysis.
          </div>
        )}
      </div>
    </div>
  );
};

export default CommentsSection;
