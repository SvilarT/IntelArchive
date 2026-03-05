import React from 'react';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';
import { Bell, Flame, Calendar } from 'lucide-react';
import { Link } from 'react-router-dom';
import Navbar from '@/components/Navbar';
import LoadingSpinner from '@/components/LoadingSpinner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const NotificationsPage = () => {
  const { data: notifications, isLoading } = useQuery({
    queryKey: ['notifications'],
    queryFn: async () => {
      const response = await axios.get(`${API}/notifications?limit=20`);
      return response.data;
    },
    refetchInterval: 10000, // Refresh every 10 seconds
  });

  return (
    <div className="min-h-screen" data-testid="notifications-page">
      <Navbar />

      <div className="border-b border-white/10 noise-texture">
        <div className="max-w-4xl mx-auto px-4 py-16">
          <div className="flex items-center space-x-4 mb-4">
            <Bell className="text-primary" size={32} />
            <h1 className="text-4xl font-bold" data-testid="notifications-title">
              INTELLIGENCE ALERTS
            </h1>
          </div>
          <p className="text-muted-foreground max-w-2xl">
            High-interest documents (9.0+ rating) automatically detected by the discovery system
          </p>
        </div>
      </div>

      <div className="max-w-4xl mx-auto px-4 py-12">
        {isLoading ? (
          <div className="flex justify-center py-12">
            <LoadingSpinner />
          </div>
        ) : notifications && notifications.length > 0 ? (
          <div className="space-y-4" data-testid="notifications-list">
            {notifications.map((notification) => (
              <Link
                key={notification.id}
                to={`/document/${notification.document_id}`}
                className="block"
                data-testid={`notification-${notification.id}`}
              >
                <div className="bg-white/5 border border-primary/30 p-6 hover:border-primary/60 transition-all group">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-2">
                        <Flame className="text-primary" size={20} />
                        <span className="text-xs font-bold tracking-wider text-primary mono">
                          HIGH INTEREST ALERT
                        </span>
                        <span className="text-xs text-muted-foreground mono flex items-center space-x-1">
                          <Calendar size={12} />
                          <span>
                            {new Date(notification.notified_at).toLocaleDateString('en-US', {
                              month: 'short',
                              day: 'numeric',
                              hour: '2-digit',
                              minute: '2-digit',
                            })}
                          </span>
                        </span>
                      </div>
                      
                      <h2 className="text-xl font-bold group-hover:text-primary transition-colors mb-2">
                        {notification.document_title}
                      </h2>
                      
                      <div className="flex items-center space-x-4 text-sm">
                        <span className="mono px-2 py-1 bg-white/5 text-muted-foreground">
                          {notification.agency}
                        </span>
                        <span className="text-primary font-bold mono">
                          Interest Rating: {notification.interest_rating.toFixed(1)}
                        </span>
                      </div>
                    </div>
                    
                    <div className="ml-4">
                      <div className="w-16 h-16 bg-primary/10 border-2 border-primary flex items-center justify-center">
                        <span className="text-2xl font-bold text-primary mono">
                          {notification.interest_rating.toFixed(1)}
                        </span>
                      </div>
                    </div>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        ) : (
          <div className="text-center py-12" data-testid="no-notifications">
            <Bell className="mx-auto mb-4 text-muted-foreground" size={48} />
            <p className="text-muted-foreground">
              No high-interest alerts yet. The system will notify when documents rated 9.0+ are discovered.
            </p>
          </div>
        )}
      </div>
    </div>
  );
};

export default NotificationsPage;
