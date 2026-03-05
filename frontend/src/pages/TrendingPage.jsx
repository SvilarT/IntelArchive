import React from 'react';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';
import { TrendingUp, Eye, Flame } from 'lucide-react';
import Navbar from '@/components/Navbar';
import DocumentCard from '@/components/DocumentCard';
import LoadingSpinner from '@/components/LoadingSpinner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const TrendingPage = () => {
  const { data: trending, isLoading } = useQuery({
    queryKey: ['trending'],
    queryFn: async () => {
      const response = await axios.get(`${API}/trending`);
      return response.data;
    },
  });

  const { data: highInterest } = useQuery({
    queryKey: ['high-interest'],
    queryFn: async () => {
      const response = await axios.get(`${API}/documents?sort_by=interest_rating&limit=10`);
      return response.data;
    },
  });

  return (
    <div className="min-h-screen" data-testid="trending-page">
      <Navbar />

      {/* Hero */}
      <div className="border-b border-white/10 noise-texture" data-testid="trending-hero">
        <div className="max-w-6xl mx-auto px-4 py-16">
          <div className="flex items-center space-x-4 mb-4">
            <TrendingUp className="text-primary" size={32} />
            <h1 className="text-4xl font-bold" data-testid="trending-title">TRENDING INTELLIGENCE</h1>
          </div>
          <p className="text-muted-foreground max-w-2xl">
            Most viewed and discussed declassified documents this week
          </p>
        </div>
      </div>

      <div className="max-w-6xl mx-auto px-4 py-12">
        <div className="grid lg:grid-cols-3 gap-8">
          {/* Main Column - Trending by Views */}
          <div className="lg:col-span-2 space-y-8">
            <div>
              <div className="flex items-center space-x-2 mb-6">
                <Eye className="text-primary" size={20} />
                <h2 className="text-xs font-bold tracking-wider text-muted-foreground">
                  MOST VIEWED THIS WEEK
                </h2>
              </div>
              
              {isLoading ? (
                <div className="flex justify-center py-12">
                  <LoadingSpinner />
                </div>
              ) : trending && trending.length > 0 ? (
                <div className="space-y-6" data-testid="trending-documents">
                  {trending.map((doc) => (
                    <DocumentCard key={doc.id} document={doc} />
                  ))}
                </div>
              ) : (
                <div className="text-center py-12 text-muted-foreground">
                  No trending documents yet
                </div>
              )}
            </div>
          </div>

          {/* Sidebar - Highest Interest */}
          <div>
            <div className="sticky top-20">
              <div className="flex items-center space-x-2 mb-6">
                <Flame className="text-orange-500" size={20} />
                <h2 className="text-xs font-bold tracking-wider text-muted-foreground">
                  HIGHEST INTELLIGENCE VALUE
                </h2>
              </div>
              
              {highInterest && highInterest.length > 0 ? (
                <div className="space-y-4" data-testid="high-interest-documents">
                  {highInterest.map((doc, index) => (
                    <a
                      key={doc.id}
                      href={`/document/${doc.id}`}
                      className="block p-4 bg-white/5 border border-white/10 hover:border-primary/50 transition-all group"
                      data-testid={`high-interest-${index}`}
                    >
                      <div className="flex items-start justify-between mb-2">
                        <span className="text-xs text-muted-foreground mono">#{index + 1}</span>
                        <span className="text-sm font-bold text-orange-500 mono">
                          {doc.interest_rating.toFixed(1)}
                        </span>
                      </div>
                      <h3 className="text-sm font-bold group-hover:text-primary transition-colors line-clamp-2">
                        {doc.title}
                      </h3>
                      <div className="mt-2 flex items-center space-x-2">
                        <span className="text-[10px] text-muted-foreground mono px-2 py-1 bg-white/5">
                          {doc.agency}
                        </span>
                      </div>
                    </a>
                  ))}
                </div>
              ) : (
                <div className="text-center py-6 text-muted-foreground text-sm">
                  No documents available
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TrendingPage;