import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Search, TrendingUp, Bell } from 'lucide-react';
import { Button } from '@/components/ui/button';

const Navbar = () => {
  const navigate = useNavigate();

  return (
    <nav className="border-b border-white/10 sticky top-0 z-50 backdrop-blur-md bg-background/80" data-testid="navbar">
      <div className="max-w-6xl mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-3" data-testid="nav-logo">
            <div className="w-8 h-8 bg-primary flex items-center justify-center">
              <span className="text-xs font-bold mono">TB</span>
            </div>
            <span className="text-sm font-bold tracking-wider mono">THE BLACK BOX</span>
          </Link>

          {/* Navigation */}
          <div className="flex items-center space-x-6">
            <button
              onClick={() => navigate('/search')}
              className="flex items-center space-x-2 text-sm text-muted-foreground hover:text-foreground transition-colors"
              data-testid="nav-search-btn"
            >
              <Search size={18} />
              <span className="hidden sm:inline">SEARCH</span>
            </button>
            
            <button
              onClick={() => navigate('/trending')}
              className="flex items-center space-x-2 text-sm text-muted-foreground hover:text-foreground transition-colors"
              data-testid="nav-trending-btn"
            >
              <TrendingUp size={18} />
              <span className="hidden sm:inline">TRENDING</span>
            </button>
            
            <button
              onClick={() => navigate('/notifications')}
              className="flex items-center space-x-2 text-sm text-muted-foreground hover:text-foreground transition-colors"
              data-testid="nav-notifications-btn"
            >
              <Bell size={18} />
              <span className="hidden sm:inline">ALERTS</span>
            </button>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;