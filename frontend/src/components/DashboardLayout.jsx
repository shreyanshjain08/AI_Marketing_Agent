import { useNavigate, useLocation } from 'react-router-dom';
import { Sparkles, LayoutDashboard, Target, FileText, Globe, MessageCircle, Users, ArrowLeft, ChevronLeft, ChevronRight } from 'lucide-react';
import ThemeToggle from './ThemeToggle';
import { useState } from 'react';
import { useCampaignStore } from '../store/campaignStore';

const navItems = [
  { id: 'overview', label: 'Overview', icon: LayoutDashboard, path: '' },
  { id: 'strategy', label: 'Strategy', icon: Target, path: '/strategy' },
  { id: 'content', label: 'Content', icon: FileText, path: '/content' },
  { id: 'landing', label: 'Landing Page', icon: Globe, path: '/landing' },
  { id: 'whatsapp', label: 'WhatsApp Bot', icon: MessageCircle, path: '/whatsapp' },
  { id: 'leads', label: 'Leads', icon: Users, path: '/leads' },
];

export default function DashboardLayout({ children, onBack }) {
  const navigate = useNavigate();
  const location = useLocation();
  const [collapsed, setCollapsed] = useState(false);
  const { campaignId } = useCampaignStore();

  const getActive = () => {
    const path = location.pathname;
    if (path.endsWith('/strategy')) return 'strategy';
    if (path.endsWith('/content')) return 'content';
    if (path.endsWith('/landing')) return 'landing';
    if (path.endsWith('/whatsapp')) return 'whatsapp';
    if (path.endsWith('/leads')) return 'leads';
    return 'overview';
  };

  const active = getActive();

  return (
    <div className="min-h-screen flex" style={{ background: 'var(--bg-primary)' }}>
      {/* Sidebar */}
      <aside
        className="flex flex-col border-r transition-all duration-300 sticky top-0 h-screen"
        style={{
          width: collapsed ? '72px' : '240px',
          background: 'var(--bg-card)',
          borderColor: 'var(--border)',
        }}
      >
        {/* Logo */}
        <div className="flex items-center gap-3 px-4 py-5 border-b" style={{ borderColor: 'var(--border)' }}>
          <div
            className="w-9 h-9 rounded-xl flex items-center justify-center gradient-bg flex-shrink-0"
            style={{ boxShadow: '0 0 16px var(--brand-glow)' }}
          >
            <Sparkles className="w-5 h-5 text-white" />
          </div>
          {!collapsed && (
            <span className="font-bold text-sm truncate animate-fade-in" style={{ color: 'var(--text-primary)' }}>
              MarketingAI
            </span>
          )}
        </div>

        {/* Nav items */}
        <nav className="flex-1 px-3 py-4 space-y-1">
          {navItems.map(item => {
            const Icon = item.icon;
            const isActive = active === item.id;
            const navPath = `/campaign/${campaignId}${item.path}`;

            return (
              <button
                key={item.id}
                onClick={() => navigate(navPath)}
                className="w-full flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all duration-200"
                style={{
                  background: isActive ? 'var(--brand-subtle)' : 'transparent',
                  color: isActive ? 'var(--brand-hsl)' : 'var(--text-secondary)',
                }}
                title={collapsed ? item.label : undefined}
                onMouseEnter={e => {
                  if (!isActive) e.currentTarget.style.background = 'var(--bg-inset)';
                }}
                onMouseLeave={e => {
                  if (!isActive) e.currentTarget.style.background = 'transparent';
                }}
              >
                <Icon className="w-5 h-5 flex-shrink-0" />
                {!collapsed && <span>{item.label}</span>}
                {isActive && !collapsed && (
                  <div
                    className="ml-auto w-1.5 h-1.5 rounded-full animate-bounce-in"
                    style={{ background: 'var(--brand-hsl)' }}
                  />
                )}
              </button>
            );
          })}
        </nav>

        {/* Bottom section */}
        <div className="px-3 py-4 border-t space-y-2" style={{ borderColor: 'var(--border)' }}>
          <button
            onClick={onBack}
            className="w-full flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all duration-200"
            style={{ color: 'var(--text-muted)' }}
            onMouseEnter={e => { e.currentTarget.style.background = 'var(--bg-inset)'; e.currentTarget.style.color = 'var(--text-primary)'; }}
            onMouseLeave={e => { e.currentTarget.style.background = 'transparent'; e.currentTarget.style.color = 'var(--text-muted)'; }}
          >
            <ArrowLeft className="w-5 h-5 flex-shrink-0" />
            {!collapsed && <span>New Campaign</span>}
          </button>

          <div className={`flex ${collapsed ? 'justify-center' : 'justify-between'} items-center px-1`}>
            <ThemeToggle />
            {!collapsed && (
              <button
                onClick={() => setCollapsed(true)}
                className="p-2 rounded-lg transition-colors"
                style={{ color: 'var(--text-muted)' }}
                onMouseEnter={e => { e.currentTarget.style.background = 'var(--bg-inset)'; }}
                onMouseLeave={e => { e.currentTarget.style.background = 'transparent'; }}
              >
                <ChevronLeft className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>

        {/* Collapse toggle when collapsed */}
        {collapsed && (
          <div className="px-3 pb-4 flex justify-center">
            <button
              onClick={() => setCollapsed(false)}
              className="p-2 rounded-lg transition-colors"
              style={{ color: 'var(--text-muted)' }}
              onMouseEnter={e => { e.currentTarget.style.background = 'var(--bg-inset)'; }}
              onMouseLeave={e => { e.currentTarget.style.background = 'transparent'; }}
            >
              <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        )}
      </aside>

      {/* Main content */}
      <main className="flex-1 min-w-0 overflow-y-auto">
        <div className="max-w-6xl mx-auto px-6 py-6">
          {children}
        </div>
      </main>
    </div>
  );
}
