import React, { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { useInView } from 'react-intersection-observer';
import axios from 'axios';
import Navbar from '@/components/Navbar';
import DocumentCard from '@/components/DocumentCard';
import LoadingSpinner from '@/components/LoadingSpinner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const MainFeed = () => {
  const [documents, setDocuments] = useState([]);
  const [page, setPage] = useState(0);
  const [hasMore, setHasMore] = useState(true);
  const { ref, inView } = useInView();

  const { data, isLoading, isError } = useQuery({
    queryKey: ['documents', page],
    queryFn: async () => {
      const response = await axios.get(`${API}/documents?skip=${page * 20}&limit=20`);
      return response.data;
    },
    enabled: hasMore,
  });

  useEffect(() => {
    if (data) {
      // If we got fewer documents than requested, we've reached the end
      if (data.length < 20) {
        setHasMore(false);
      }
      // Only add new documents if we got any
      if (data.length > 0) {
        setDocuments((prev) => [...prev, ...data]);
      }
    }
  }, [data]);

  useEffect(() => {
    if (inView && !isLoading && hasMore) {
      setPage((prev) => prev + 1);
    }
  }, [inView, isLoading, hasMore]);

  return (
    <div className="min-h-screen" data-testid="main-feed">
      <Navbar />
      
      {/* Hero Section */}
      <div className="relative border-b border-white/10 noise-texture" data-testid="hero-section">
        <div className="max-w-6xl mx-auto px-4 py-24">
          <div className="space-y-6">
            <div className="inline-block">
              <span className="badge-classified" data-testid="classified-badge">DECLASSIFIED INTELLIGENCE</span>
            </div>
            <h1 className="text-5xl lg:text-7xl font-bold tracking-tight" data-testid="hero-title">
              THE BLACK
              <br />
              <span className="text-primary">BOX</span>
            </h1>
            <p className="text-xl text-muted-foreground max-w-2xl" data-testid="hero-description">
              Real government documents. Real secrets. Now declassified.
              <br />
              Continuously discovering and analyzing intelligence from 25+ archives.
            </p>
          </div>
        </div>
      </div>

      {/* Feed */}
      <div className="max-w-2xl mx-auto px-4 py-12" data-testid="documents-feed">
        <div className="space-y-8">
          {documents.map((doc) => (
            <DocumentCard key={doc.id} document={doc} />
          ))}
          
          {isLoading && (
            <div className="flex justify-center py-8" data-testid="loading-spinner">
              <LoadingSpinner />
            </div>
          )}
          
          {isError && (
            <div className="text-center py-8 text-destructive" data-testid="error-message">
              Failed to load documents. Please try again.
            </div>
          )}
          
          {/* Infinite scroll trigger */}
          <div ref={ref} className="h-4" data-testid="scroll-trigger" />
        </div>
      </div>
    </div>
  );
};

export default MainFeed;