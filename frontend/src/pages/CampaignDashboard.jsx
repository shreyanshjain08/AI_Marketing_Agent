import { useNavigate, useParams } from 'react-router-dom';
import { Target, FileText, Globe, MessageCircle, Users, CheckCircle, XCircle, Loader, Clock, TrendingUp } from 'lucide-react';
import StatusTracker from '../components/StatusTracker';

const sectionConfig = [
  {
    id: 'strategy', title: 'Marketing Strategy', icon: Target,
    description: 'Target personas, channels & USP analysis',
    path: '/strategy', statusKey: 'strategy',
    gradient: 'linear-gradient(135deg, hsl(252, 78%, 60%), hsl(280, 68%, 56%))',
    iconBg: 'hsla(252, 78%, 60%, 0.12)',
    iconColor: 'hsl(252, 78%, 60%)',
  },
  {
    id: 'content', title: 'Content Library', icon: FileText,
    description: 'Platform-specific content pieces',
    path: '/content', statusKey: 'content',
    gradient: 'linear-gradient(135deg, hsl(280, 68%, 56%), hsl(320, 72%, 56%))',
    iconBg: 'hsla(280, 68%, 56%, 0.12)',
    iconColor: 'hsl(280, 68%, 56%)',
  },
  {
    id: 'landing', title: 'Landing Page', icon: Globe,
    description: 'Conversion-optimized page copy',
    path: '/landing', statusKey: 'lead_capture',
    gradient: 'linear-gradient(135deg, hsl(152, 68%, 46%), hsl(168, 76%, 42%))',
    iconBg: 'hsla(152, 68%, 46%, 0.12)',
    iconColor: 'hsl(152, 68%, 46%)',
  },
  {
    id: 'whatsapp', title: 'WhatsApp Bot', icon: MessageCircle,
    description: 'Conversational lead qualifier',
    path: '/whatsapp', statusKey: 'whatsapp',
    gradient: 'linear-gradient(135deg, hsl(168, 76%, 42%), hsl(190, 80%, 46%))',
    iconBg: 'hsla(168, 76%, 42%, 0.12)',
    iconColor: 'hsl(168, 76%, 42%)',
  },
  {
    id: 'leads', title: 'Lead Management', icon: Users,
    description: 'Track and manage captured leads',
    path: '/leads', statusKey: null,
    gradient: 'linear-gradient(135deg, hsl(210, 92%, 56%), hsl(230, 80%, 60%))',
    iconBg: 'hsla(210, 92%, 56%, 0.12)',
    iconColor: 'hsl(210, 92%, 56%)',
  },
];

export default function CampaignDashboard({ status, campaignData }) {
  const navigate = useNavigate();
  const { campaignId } = useParams();

  const getSectionStatus = (section) => {
    if (!section.statusKey) return 'done';
    return status?.[section.statusKey] || 'pending';
  };

  const getSummary = (section) => {
    if (!campaignData) return null;
    switch (section.id) {
      case 'strategy':
        return campaignData.personas?.length
          ? `${campaignData.personas.length} personas · ${campaignData.channels?.length || 0} channels`
          : null;
      case 'content':
        return campaignData.content_pieces?.length
          ? `${campaignData.content_pieces.length} pieces ready`
          : null;
      case 'landing':
        return campaignData.landing_page ? 'Page generated' : null;
      case 'whatsapp':
        return campaignData.whatsapp_flow?.length
          ? `${campaignData.whatsapp_flow.length} conversation steps`
          : null;
      case 'leads':
        return 'Track & export leads';
      default:
        return null;
    }
  };

  const hasData = (section) => {
    if (!campaignData) return section.id === 'leads';
    switch (section.id) {
      case 'strategy': return campaignData.personas?.length > 0;
      case 'content': return campaignData.content_pieces?.length > 0;
      case 'landing': return campaignData.landing_page != null;
      case 'whatsapp': return campaignData.whatsapp_flow?.length > 0 || campaignData.whatsapp_bot != null;
      case 'leads': return true;
      default: return false;
    }
  };

  const getStatusBadge = (sectionStatus) => {
    switch (sectionStatus) {
      case 'done':
        return (
          <div className="flex items-center gap-1.5 text-xs font-semibold px-2.5 py-1 rounded-full"
            style={{ background: 'var(--success-bg)', color: 'var(--success)' }}>
            <CheckCircle className="w-3.5 h-3.5" /> Ready
          </div>
        );
      case 'running':
        return (
          <div className="flex items-center gap-1.5 text-xs font-semibold px-2.5 py-1 rounded-full"
            style={{ background: 'var(--brand-subtle)', color: 'var(--brand-hsl)' }}>
            <Loader className="w-3.5 h-3.5 animate-spin" /> Working
          </div>
        );
      case 'failed':
        return (
          <div className="flex items-center gap-1.5 text-xs font-semibold px-2.5 py-1 rounded-full"
            style={{ background: 'var(--error-bg)', color: 'var(--error)' }}>
            <XCircle className="w-3.5 h-3.5" /> Failed
          </div>
        );
      default:
        return (
          <div className="flex items-center gap-1.5 text-xs font-semibold px-2.5 py-1 rounded-full"
            style={{ background: 'var(--bg-inset)', color: 'var(--text-muted)' }}>
            <Clock className="w-3.5 h-3.5" /> Pending
          </div>
        );
    }
  };

  const stats = [
    { label: 'Personas', value: campaignData?.personas?.length || 0, color: 'hsl(252, 78%, 60%)' },
    { label: 'Content', value: campaignData?.content_pieces?.length || 0, color: 'hsl(280, 68%, 56%)' },
    { label: 'Channels', value: campaignData?.channels?.length || 0, color: 'hsl(152, 68%, 46%)' },
    { label: 'Progress', value: `${Object.values(status || {}).filter(s => s === 'done').length}/5`, color: 'hsl(210, 92%, 56%)' },
  ];

  return (
    <div className="animate-fade-in">
      <StatusTracker status={status} />

      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <h2 className="text-2xl font-bold" style={{ color: 'var(--text-primary)' }}>Campaign Overview</h2>
          <p className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>
            Click on any completed section to view details
          </p>
        </div>
      </div>

      {/* Section cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-6 stagger-children">
        {sectionConfig.map((section) => {
          const sectionStatus = getSectionStatus(section);
          const isClickable = sectionStatus === 'done' && hasData(section);
          const Icon = section.icon;

          return (
            <div
              key={section.id}
              onClick={() => isClickable && navigate(`/campaign/${campaignId}${section.path}`)}
              className={`card p-5 transition-all duration-300 ${
                isClickable ? 'card-interactive cursor-pointer' : ''
              } ${sectionStatus === 'running' ? 'animate-pulse-glow' : ''}`}
              style={{
                opacity: sectionStatus === 'pending' ? 0.5 : 1,
                borderTop: `3px solid ${sectionStatus === 'done' ? section.iconColor : 'var(--border)'}`,
              }}
            >
              <div className="flex items-start justify-between mb-4">
                <div
                  className="w-11 h-11 rounded-xl flex items-center justify-center"
                  style={{ background: section.iconBg }}
                >
                  <Icon className="w-5 h-5" style={{ color: section.iconColor }} />
                </div>
                {getStatusBadge(sectionStatus)}
              </div>

              <h3 className="text-base font-semibold mb-1" style={{ color: 'var(--text-primary)' }}>
                {section.title}
              </h3>
              <p className="text-xs mb-3" style={{ color: 'var(--text-muted)' }}>
                {section.description}
              </p>

              {getSummary(section) && sectionStatus === 'done' && (
                <p className="text-xs font-medium" style={{ color: section.iconColor }}>
                  {getSummary(section)}
                </p>
              )}

              {sectionStatus === 'running' && (
                <div className="flex items-center gap-2">
                  <span className="typing-dot" />
                  <span className="typing-dot" />
                  <span className="typing-dot" />
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* Stats bar */}
      <div className="grid grid-cols-4 gap-3">
        {stats.map((stat, i) => (
          <div
            key={i}
            className="card p-4 text-center animate-fade-in-up"
            style={{ animationDelay: `${0.3 + i * 0.05}s` }}
          >
            <p className="text-xs font-medium mb-1" style={{ color: 'var(--text-muted)' }}>{stat.label}</p>
            <p className="text-2xl font-bold" style={{ color: stat.color }}>
              {stat.value}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
