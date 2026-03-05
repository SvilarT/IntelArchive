import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { Calendar, Eye, MessageSquare } from 'lucide-react';
import { motion } from 'framer-motion';
import ReactionButtons from './ReactionButtons';

const DocumentCard = ({ document }) => {
  const getInterestLabel = (rating) => {
    if (rating >= 9) return 'HIGHLY REVEALING';
    if (rating >= 7) return 'MAJOR INTELLIGENCE';
    if (rating >= 4) return 'HISTORICALLY NOTABLE';
    return 'ARCHIVE MATERIAL';
  };

  const getInterestColor = (rating) => {
    if (rating >= 9) return 'text-red-500';
    if (rating >= 7) return 'text-orange-500';
    if (rating >= 4) return 'text-yellow-500';
    return 'text-gray-500';
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className="document-card p-6 group"
      data-testid="document-card"
    >
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div className="space-y-2 flex-1">
          <div className="flex items-center space-x-3">
            <span className="badge-classified" data-testid="agency-badge">{document.agency}</span>
            <span className="text-xs text-muted-foreground mono flex items-center space-x-1" data-testid="document-date">
              <Calendar size={12} />
              <span>{new Date(document.date).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })}</span>
            </span>
          </div>
          
          <Link to={`/document/${document.id}`} data-testid="document-title-link">
            <h2 className="text-xl font-bold hover:text-primary transition-colors" data-testid="document-title">
              {document.title}
            </h2>
          </Link>
        </div>
        
        {/* Interest Rating */}
        <div className="ml-4 text-right" data-testid="interest-rating">
          <div className={`text-2xl font-bold mono ${getInterestColor(document.interest_rating)}`}>
            {document.interest_rating.toFixed(1)}
          </div>
          <div className="text-[10px] text-muted-foreground mono tracking-wider">
            {getInterestLabel(document.interest_rating)}
          </div>
        </div>
      </div>

      {/* Interest Bar */}
      <div className="mb-6" data-testid="interest-bar">
        <div className="h-1 bg-white/5 overflow-hidden">
          <div
            className="h-full bg-primary transition-all duration-500"
            style={{ width: `${document.interest_rating * 10}%` }}
          />
        </div>
      </div>

      {/* Summary */}
      <div className="mb-6" data-testid="document-summary">
        <p className="text-muted-foreground leading-relaxed">
          {document.summary}
        </p>
      </div>

      {/* Highlighted Quote */}
      {document.highlighted_quote && (
        <div className="mb-6 pl-4 border-l-2 border-primary" data-testid="highlighted-quote">
          <p className="text-sm italic text-foreground/90">
            &ldquo;{document.highlighted_quote}&rdquo;
          </p>
        </div>
      )}

      {/* Key Takeaways */}
      <div className="mb-6" data-testid="key-takeaways">
        <h3 className="text-xs font-bold tracking-wider mb-3 text-muted-foreground">KEY REVELATIONS</h3>
        <ul className="space-y-2">
          {document.key_takeaways.slice(0, 3).map((takeaway, index) => (
            <li key={index} className="flex items-start space-x-2 text-sm" data-testid={`takeaway-${index}`}>
              <span className="text-primary mt-1">▸</span>
              <span className="text-muted-foreground">{takeaway}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Tags */}
      <div className="mb-6 flex flex-wrap gap-2" data-testid="document-tags">
        {document.tags.map((tag) => (
          <span
            key={tag}
            className="text-xs mono px-2 py-1 bg-white/5 text-muted-foreground hover:bg-white/10 transition-colors cursor-pointer"
            data-testid={`tag-${tag}`}
          >
            #{tag.toLowerCase().replace(/\s+/g, '_')}
          </span>
        ))}
      </div>

      {/* Footer */}
      <div className="flex items-center justify-between pt-4 border-t border-white/5">
        {/* Reactions */}
        <ReactionButtons document={document} />
        
        {/* Stats */}
        <div className="flex items-center space-x-4 text-xs text-muted-foreground mono" data-testid="document-stats">
          <span className="flex items-center space-x-1">
            <Eye size={14} />
            <span>{document.views || 0}</span>
          </span>
          <Link
            to={`/document/${document.id}#comments`}
            className="flex items-center space-x-1 hover:text-foreground transition-colors"
            data-testid="comments-link"
          >
            <MessageSquare size={14} />
            <span>{document.comments_count || 0}</span>
          </Link>
        </div>
      </div>
    </motion.div>
  );
};

export default DocumentCard;