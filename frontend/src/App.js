import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { Toaster } from '@/components/ui/sonner';
import MainFeed from '@/pages/MainFeed';
import DocumentDetail from '@/pages/DocumentDetail';
import SearchPage from '@/pages/SearchPage';
import TrendingPage from '@/pages/TrendingPage';
import CrawlerAdmin from '@/pages/CrawlerAdmin';
import NotificationsPage from '@/pages/NotificationsPage';
import '@/App.css';

const queryClient = new QueryClient();

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <div className="App dark">
        <BrowserRouter>
          <Routes>
            <Route path="/" element={<MainFeed />} />
            <Route path="/document/:id" element={<DocumentDetail />} />
            <Route path="/search" element={<SearchPage />} />
            <Route path="/trending" element={<TrendingPage />} />
            <Route path="/notifications" element={<NotificationsPage />} />
            <Route path="/admin/crawler" element={<CrawlerAdmin />} />
          </Routes>
        </BrowserRouter>
        <Toaster />
      </div>
    </QueryClientProvider>
  );
}

export default App;