import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';
import { Calendar, ExternalLink, ArrowLeft, Shield } from 'lucide-react';
import Navbar from '@/components/Navbar';
import ReactionButtons from '@/components/ReactionButtons';
import CommentsSection from '@/components/CommentsSection';
import LoadingSpinner from '@/components/LoadingSpinner';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const DocumentDetail = () => {
  const { id } = useParams();

  const { data: document, isLoading, isError } = useQuery({
    queryKey: ['document', id],
    queryFn: async () => {
      const response = await axios.get(`${API}/documents/${id}`);
      return response.data;
    },
  });

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <LoadingSpinner />
      </div>
    );
  }

  if (isError || !document) {
    return (
      <div className="min-h-screen flex flex-col items-center justify-center space-y-4">
        <p className="text-destructive">Document not found</p>
        <Link to="/">
          <Button>Return to Feed</Button>
        </Link>
      </div>
    );
  }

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
    <div className="min-h-screen" data-testid="document-detail">
      <Navbar />

      {/* Header */}
      <div className="border-b border-white/10">
        <div className="max-w-4xl mx-auto px-4 py-8">
          <Link to="/" className="inline-flex items-center space-x-2 text-sm text-muted-foreground hover:text-foreground mb-6 transition-colors" data-testid="back-button">
            <ArrowLeft size={16} />
            <span>BACK TO FEED</span>
          </Link>

          <div className="flex items-start justify-between">
            <div className="space-y-4 flex-1">
              <div className="flex items-center space-x-3">
                <span className="badge-classified" data-testid="agency-badge">{document.agency}</span>
                <span className="text-xs text-muted-foreground mono flex items-center space-x-1" data-testid="document-date">
                  <Calendar size={12} />
                  <span>{new Date(document.date).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })}</span>
                </span>
              </div>

              <h1 className="text-3xl lg:text-4xl font-bold" data-testid="document-title">{document.title}</h1>

              <p className="text-sm text-muted-foreground" data-testid="archive-repo">
                Source: {document.archive_repository}
              </p>
            </div>

            <div className="ml-6 text-right" data-testid="interest-rating">
              <div className={`text-4xl font-bold mono ${getInterestColor(document.interest_rating)}`}>
                {document.interest_rating.toFixed(1)}
              </div>
              <div className="text-[10px] text-muted-foreground mono tracking-wider">
                {getInterestLabel(document.interest_rating)}
              </div>
            </div>
          </div>

          {/* Interest Bar */}
          <div className="mt-6" data-testid="interest-bar">
            <div className="h-1 bg-white/5 overflow-hidden">
              <div
                className="h-full bg-primary transition-all"
                style={{ width: `${document.interest_rating * 10}%` }}
              />
            </div>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-4xl mx-auto px-4 py-12">
        <div className="space-y-12">
          {/* Summary */}
          <section data-testid="summary-section">
            <h2 className="text-xs font-bold tracking-wider mb-4 text-muted-foreground">INTELLIGENCE BRIEF</h2>
            <p className="text-lg leading-relaxed text-foreground/90">{document.summary}</p>
          </section>

          {/* Highlighted Quote */}
          {document.highlighted_quote && (
            <section className="pl-6 border-l-4 border-primary" data-testid="quote-section">
              <p className="text-xl italic text-foreground/90">
                &ldquo;{document.highlighted_quote}&rdquo;
              </p>
            </section>
          )}

          {/* Key Takeaways */}
          <section data-testid="takeaways-section">
            <h2 className="text-xs font-bold tracking-wider mb-4 text-muted-foreground">KEY REVELATIONS</h2>
            <ul className="space-y-3">
              {document.key_takeaways.map((takeaway, index) => (
                <li key={index} className="flex items-start space-x-3" data-testid={`takeaway-${index}`}>
                  <span className="text-primary mt-1 text-lg">▸</span>
                  <span className="text-foreground/90">{takeaway}</span>
                </li>
              ))}
            </ul>
          </section>

          {/* Historical Context */}
          {document.historical_context && (
            <section data-testid="context-section">
              <h2 className="text-xs font-bold tracking-wider mb-4 text-muted-foreground">HISTORICAL CONTEXT</h2>
              <div className="bg-white/5 p-6 border border-white/10">
                <p className="text-foreground/90">{document.historical_context}</p>
              </div>
            </section>
          )}

          {/* Entities */}
          {document.entities && (
            <section className="grid md:grid-cols-3 gap-6" data-testid="entities-section">
              {document.entities.people && document.entities.people.length > 0 && (
                <div>
                  <h3 className="text-xs font-bold tracking-wider mb-3 text-muted-foreground">KEY INDIVIDUALS</h3>
                  <ul className="space-y-2">
                    {document.entities.people.map((person, i) => (
                      <li key={i} className="text-sm text-foreground/80 mono">{person}</li>
                    ))}
                  </ul>
                </div>
              )}
              {document.entities.organizations && document.entities.organizations.length > 0 && (
                <div>
                  <h3 className="text-xs font-bold tracking-wider mb-3 text-muted-foreground">ORGANIZATIONS</h3>
                  <ul className="space-y-2">
                    {document.entities.organizations.map((org, i) => (
                      <li key={i} className="text-sm text-foreground/80 mono">{org}</li>
                    ))}
                  </ul>
                </div>
              )}
              {document.entities.locations && document.entities.locations.length > 0 && (
                <div>
                  <h3 className="text-xs font-bold tracking-wider mb-3 text-muted-foreground">LOCATIONS</h3>
                  <ul className="space-y-2">
                    {document.entities.locations.map((loc, i) => (
                      <li key={i} className="text-sm text-foreground/80 mono">{loc}</li>
                    ))}
                  </ul>
                </div>
              )}
            </section>
          )}

          {/* Tags */}
          <section data-testid="tags-section">
            <h2 className="text-xs font-bold tracking-wider mb-4 text-muted-foreground">CLASSIFICATION TAGS</h2>
            <div className="flex flex-wrap gap-2">
              {document.tags.map((tag) => (
                <span
                  key={tag}
                  className="text-xs mono px-3 py-2 bg-white/5 text-muted-foreground border border-white/10 hover:bg-white/10 transition-colors cursor-pointer"
                  data-testid={`tag-${tag}`}
                >
                  #{tag.toLowerCase().replace(/\s+/g, '_')}
                </span>
              ))}
            </div>
          </section>

          {/* Source Verification */}
          <section className="bg-white/5 p-6 border border-white/10" data-testid="source-section">
            <div className="flex items-start justify-between">
              <div className="space-y-2">
                <div className="flex items-center space-x-2">
                  <Shield className="text-green-500" size={20} />
                  <h3 className="text-xs font-bold tracking-wider text-muted-foreground">SOURCE VERIFIED</h3>
                </div>
                <p className="text-sm text-foreground/80">Archive: {document.archive_repository}</p>
                {document.source_url && (
                  <a
                    href={document.source_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center space-x-2 text-sm text-primary hover:underline"
                    data-testid="source-link"
                  >
                    <span>View Original Document</span>
                    <ExternalLink size={14} />
                  </a>
                )}
              </div>

              <Dialog>
                <DialogTrigger asChild>
                  <Button variant="outline" size="sm" className="btn-secondary" data-testid="view-full-text-btn">
                    VIEW FULL TEXT
                  </Button>
                </DialogTrigger>
                <DialogContent className="max-w-3xl max-h-[80vh] overflow-y-auto bg-card">
                  <DialogHeader>
                    <DialogTitle>Full Document Text</DialogTitle>
                  </DialogHeader>
                  <div className="whitespace-pre-wrap font-mono text-sm text-foreground/80" data-testid="full-text">
                    {document.full_text || 'Full text not available'}
                  </div>
                </DialogContent>
              </Dialog>
            </div>
          </section>

          {/* Reactions */}
          <section className="flex items-center justify-center py-6 border-y border-white/10" data-testid="reactions-section">
            <ReactionButtons document={document} />
          </section>

          {/* Comments */}
          <section id="comments" data-testid="comments-section">
            <CommentsSection documentId={document.id} />
          </section>
        </div>
      </div>
    </div>
  );
};

export default DocumentDetail;