import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';
import { Search, Filter } from 'lucide-react';
import Navbar from '@/components/Navbar';
import DocumentCard from '@/components/DocumentCard';
import LoadingSpinner from '@/components/LoadingSpinner';
import { Button } from '@/components/ui/button';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const SearchPage = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedAgency, setSelectedAgency] = useState('');
  const [selectedTag, setSelectedTag] = useState('');
  const navigate = useNavigate();

  const { data: agencies } = useQuery({
    queryKey: ['agencies'],
    queryFn: async () => {
      const response = await axios.get(`${API}/agencies`);
      return response.data;
    },
  });

  const { data: tags } = useQuery({
    queryKey: ['tags'],
    queryFn: async () => {
      const response = await axios.get(`${API}/tags`);
      return response.data;
    },
  });

  const { data: documents, isLoading } = useQuery({
    queryKey: ['search', searchQuery, selectedAgency, selectedTag],
    queryFn: async () => {
      const params = new URLSearchParams();
      if (searchQuery) params.append('search', searchQuery);
      if (selectedAgency) params.append('agency', selectedAgency);
      if (selectedTag) params.append('tag', selectedTag);
      params.append('limit', '50');
      
      const response = await axios.get(`${API}/documents?${params.toString()}`);
      return response.data;
    },
  });

  return (
    <div className="min-h-screen" data-testid="search-page">
      <Navbar />

      {/* Search Hero */}
      <div className="border-b border-white/10 noise-texture" data-testid="search-hero">
        <div className="max-w-4xl mx-auto px-4 py-16">
          <h1 className="text-4xl font-bold mb-8" data-testid="search-title">INTELLIGENCE SEARCH</h1>
          
          {/* Search Input */}
          <div className="relative mb-8">
            <input
              type="text"
              placeholder="Search documents, topics, keywords..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="search-input"
              data-testid="search-input"
            />
            <Search className="absolute right-0 top-1/2 -translate-y-1/2 text-muted-foreground" size={20} />
          </div>

          {/* Filters */}
          <div className="grid md:grid-cols-2 gap-4" data-testid="search-filters">
            {/* Agency Filter */}
            <div>
              <label className="text-xs font-bold tracking-wider mb-2 block text-muted-foreground">
                FILTER BY AGENCY
              </label>
              <select
                value={selectedAgency}
                onChange={(e) => setSelectedAgency(e.target.value)}
                className="w-full bg-white/5 border border-white/10 px-4 py-3 text-sm focus:border-primary outline-none transition-colors"
                data-testid="agency-filter"
              >
                <option value="">All Agencies</option>
                {agencies?.map((agency) => (
                  <option key={agency} value={agency}>
                    {agency}
                  </option>
                ))}
              </select>
            </div>

            {/* Tag Filter */}
            <div>
              <label className="text-xs font-bold tracking-wider mb-2 block text-muted-foreground">
                FILTER BY TOPIC
              </label>
              <select
                value={selectedTag}
                onChange={(e) => setSelectedTag(e.target.value)}
                className="w-full bg-white/5 border border-white/10 px-4 py-3 text-sm focus:border-primary outline-none transition-colors"
                data-testid="tag-filter"
              >
                <option value="">All Topics</option>
                {tags?.slice(0, 20).map((tag) => (
                  <option key={tag.name} value={tag.name}>
                    {tag.name} ({tag.count})
                  </option>
                ))}
              </select>
            </div>
          </div>

          {/* Clear Filters */}
          {(searchQuery || selectedAgency || selectedTag) && (
            <div className="mt-4">
              <Button
                variant="ghost"
                size="sm"
                onClick={() => {
                  setSearchQuery('');
                  setSelectedAgency('');
                  setSelectedTag('');
                }}
                className="text-xs text-muted-foreground hover:text-foreground"
                data-testid="clear-filters-btn"
              >
                CLEAR FILTERS
              </Button>
            </div>
          )}
        </div>
      </div>

      {/* Results */}
      <div className="max-w-4xl mx-auto px-4 py-12">
        {isLoading ? (
          <div className="flex justify-center py-12">
            <LoadingSpinner />
          </div>
        ) : documents && documents.length > 0 ? (
          <div className="space-y-8" data-testid="search-results">
            <div className="text-sm text-muted-foreground mono">
              {documents.length} document{documents.length !== 1 ? 's' : ''} found
            </div>
            {documents.map((doc) => (
              <DocumentCard key={doc.id} document={doc} />
            ))}
          </div>
        ) : (
          <div className="text-center py-12" data-testid="no-results">
            <p className="text-muted-foreground">No documents found matching your criteria</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default SearchPage;