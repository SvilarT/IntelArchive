import React, { useState } from 'react';
import { useQuery, useMutation } from '@tanstack/react-query';
import axios from 'axios';
import { Activity, Database, FileSearch, Play, RefreshCw } from 'lucide-react';
import Navbar from '@/components/Navbar';
import { Button } from '@/components/ui/button';
import { toast } from 'sonner';
import LoadingSpinner from '@/components/LoadingSpinner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const CrawlerAdmin = () => {
  const [isRunning, setIsRunning] = useState(false);

  const { data: stats, refetch: refetchStats, isLoading: statsLoading } = useQuery({
    queryKey: ['crawl-stats'],
    queryFn: async () => {
      const response = await axios.get(`${API}/crawl/stats`);
      return response.data;
    },
    refetchInterval: 5000,
  });

  const { data: status, refetch: refetchStatus } = useQuery({
    queryKey: ['crawl-status'],
    queryFn: async () => {
      const response = await axios.get(`${API}/crawl/status`);
      return response.data;
    },
    refetchInterval: 5000,
  });

  const triggerCrawl = useMutation({
    mutationFn: async () => {
      const response = await axios.post(`${API}/crawl/trigger?documents_per_source=5`);
      return response.data;
    },
    onSuccess: () => {
      setIsRunning(true);
      toast.success('Crawler started! Documents will be analyzed and added to the feed.');
      setTimeout(() => {
        setIsRunning(false);
        refetchStats();
        refetchStatus();
      }, 10000);
    },
    onError: () => {
      toast.error('Failed to start crawler');
      setIsRunning(false);
    },
  });

  return (
    <div className="min-h-screen" data-testid="crawler-admin">
      <Navbar />

      <div className="border-b border-white/10 noise-texture">
        <div className="max-w-6xl mx-auto px-4 py-16">
          <div className="flex items-center space-x-4 mb-4">
            <Activity className="text-primary" size={32} />
            <h1 className="text-4xl font-bold" data-testid="admin-title">
              CRAWLER CONTROL
            </h1>
          </div>
          <p className="text-muted-foreground max-w-2xl">
            Monitor and control the automated document discovery system
          </p>
        </div>
      </div>

      <div className="max-w-6xl mx-auto px-4 py-12">
        <div className="grid md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white/5 border border-white/10 p-6" data-testid="total-docs-card">
            <div className="flex items-center justify-between mb-4">
              <Database className="text-primary" size={24} />
              <span className="text-3xl font-bold mono">
                {statsLoading ? '...' : stats?.total_documents || 0}
              </span>
            </div>
            <h3 className="text-xs font-bold tracking-wider text-muted-foreground">
              TOTAL DOCUMENTS
            </h3>
          </div>

          <div className="bg-white/5 border border-white/10 p-6" data-testid="unanalyzed-card">
            <div className="flex items-center justify-between mb-4">
              <FileSearch className="text-yellow-500" size={24} />
              <span className="text-3xl font-bold mono text-yellow-500">
                {status?.unanalyzed_documents || 0}
              </span>
            </div>
            <h3 className="text-xs font-bold tracking-wider text-muted-foreground">
              PENDING ANALYSIS
            </h3>
          </div>

          <div className="bg-white/5 border border-white/10 p-6" data-testid="raw-docs-card">
            <div className="flex items-center justify-between mb-4">
              <RefreshCw className="text-blue-500" size={24} />
              <span className="text-3xl font-bold mono text-blue-500">
                {stats?.raw_documents || 0}
              </span>
            </div>
            <h3 className="text-xs font-bold tracking-wider text-muted-foreground">
              RAW DOCUMENTS
            </h3>
          </div>
        </div>

        <div className="bg-white/5 border border-white/10 p-8 mb-8" data-testid="trigger-section">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl font-bold mb-2">RUN CRAWLER</h2>
              <p className="text-sm text-muted-foreground">
                Crawl 6 government sources for new declassified documents
              </p>
            </div>
            <Button
              onClick={() => triggerCrawl.mutate()}
              disabled={isRunning || triggerCrawl.isPending}
              className="btn-primary flex items-center space-x-2"
              data-testid="trigger-crawl-btn"
            >
              {isRunning || triggerCrawl.isPending ? (
                <>
                  <LoadingSpinner />
                  <span>RUNNING...</span>
                </>
              ) : (
                <>
                  <Play size={16} />
                  <span>START CRAWL</span>
                </>
              )}
            </Button>
          </div>

          {isRunning && (
            <div className="mt-6 p-4 bg-primary/10 border border-primary/20" data-testid="crawl-progress">
              <p className="text-sm text-foreground/90">
                Crawler is running in the background. New documents will appear in the feed once analyzed.
                This process typically takes 30-60 seconds.
              </p>
            </div>
          )}
        </div>

        {stats?.documents_by_agency && stats.documents_by_agency.length > 0 && (
          <div className="bg-white/5 border border-white/10 p-8" data-testid="agency-stats">
            <h2 className="text-xl font-bold mb-6">DOCUMENTS BY AGENCY</h2>
            <div className="space-y-4">
              {stats.documents_by_agency.map((item, index) => (
                <div key={index} className="flex items-center justify-between" data-testid={`agency-${index}`}>
                  <div className="flex items-center space-x-4 flex-1">
                    <span className="text-xs mono text-muted-foreground w-8">#{index + 1}</span>
                    <span className="font-bold mono">{item._id}</span>
                  </div>
                  <div className="flex items-center space-x-4">
                    <div className="w-48 h-2 bg-white/5 overflow-hidden">
                      <div
                        className="h-full bg-primary"
                        style={{
                          width: `${(item.count / stats.total_documents) * 100}%`,
                        }}
                      />
                    </div>
                    <span className="text-lg font-bold mono w-12 text-right">{item.count}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default CrawlerAdmin;
