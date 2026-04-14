import { Copy, Check, RefreshCw, Download, ChevronDown, ChevronUp, Eye } from 'lucide-react';
import { useState } from 'react';
import { api } from '../api/client';
import { useParams } from 'react-router-dom';
import { useToast } from './Toast';

const platformConfig = {
  Instagram: { gradient: 'linear-gradient(135deg, #833AB4, #FD1D1D, #F77737)', icon: '📸' },
  Facebook: { gradient: 'linear-gradient(135deg, #1877F2, #42A5F5)', icon: '👍' },
  Google: { gradient: 'linear-gradient(135deg, #4285F4, #34A853)', icon: '🔍' },
  WhatsApp: { gradient: 'linear-gradient(135deg, #25D366, #128C7E)', icon: '💬' },
  SMS: { gradient: 'linear-gradient(135deg, #7C3AED, #6D28D9)', icon: '📱' },
  Email: { gradient: 'linear-gradient(135deg, #EA4335, #FBBC05)', icon: '📧' },
  LinkedIn: { gradient: 'linear-gradient(135deg, #0A66C2, #0077B5)', icon: '💼' },
  Twitter: { gradient: 'linear-gradient(135deg, #1DA1F2, #14171A)', icon: '🐦' },
  YouTube: { gradient: 'linear-gradient(135deg, #FF0000, #CC0000)', icon: '▶️' },
  Blog: { gradient: 'linear-gradient(135deg, #4CAF50, #2E7D32)', icon: '✍️' },
};

export default function ContentPanel({ context, onRegenerate }) {
  const { campaignId } = useParams();
  const toast = useToast();
  const [copiedIndex, setCopiedIndex] = useState(null);
  const [regenerating, setRegenerating] = useState(false);
  const [expandedIndex, setExpandedIndex] = useState(null);

  if (!context?.content_pieces?.length) {
    return (
      <div className="card p-12 text-center animate-fade-in">
        <span className="text-4xl mb-4 block">📝</span>
        <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>No Content Yet</h3>
        <p className="text-sm" style={{ color: 'var(--text-muted)' }}>Content is still being generated...</p>
      </div>
    );
  }

  const handleRegenerate = async () => {
    if (!campaignId) return;
    setRegenerating(true);
    try {
      const response = await api.regenerateAgent(campaignId, 'content');
      if (onRegenerate) onRegenerate(response.data.context);
      toast.success('Content regenerated successfully');
    } catch (error) {
      toast.error('Failed to regenerate content');
    } finally {
      setRegenerating(false);
    }
  };

  const handleExportAll = () => {
    const text = context.content_pieces.map((content, i) =>
      `CONTENT PIECE ${i+1}: ${content.platform} - ${content.content_type}\n\n` +
      `Headline: ${content.headline}\n\n` +
      `Body:\n${content.body}\n\n` +
      `CTA: ${content.cta}\n\n` +
      `${content.hashtags?.length ? `Hashtags: ${content.hashtags.join(' ')}\n` : ''}` +
      `---\n\n`
    ).join('');
    const blob = new Blob([text], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'marketing-content.txt';
    a.click();
    toast.success('All content exported');
  };

  const copyToClipboard = (content, index) => {
    const text = `${content.headline}\n\n${content.body}\n\n${content.cta}`;
    navigator.clipboard.writeText(text);
    setCopiedIndex(index);
    toast.info('Copied to clipboard');
    setTimeout(() => setCopiedIndex(null), 2000);
  };

  const getPlatform = (name) => {
    const key = Object.keys(platformConfig).find(k =>
      name?.toLowerCase().includes(k.toLowerCase())
    );
    return platformConfig[key] || { gradient: 'linear-gradient(135deg, #6B7280, #4B5563)', icon: '📄' };
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="card p-5">
        <div className="flex items-center justify-between flex-wrap gap-3">
          <div className="flex items-center gap-3">
            <span className="text-2xl">📝</span>
            <div>
              <h2 className="text-xl font-bold" style={{ color: 'var(--text-primary)' }}>Content Library</h2>
              <p className="text-xs" style={{ color: 'var(--text-muted)' }}>
                {context.content_pieces.length} pieces across {new Set(context.content_pieces.map(c => c.platform)).size} platforms
              </p>
            </div>
          </div>
          <div className="flex gap-2">
            <button onClick={handleExportAll} className="btn btn-secondary py-2">
              <Download className="w-4 h-4" /> Export All
            </button>
            <button onClick={handleRegenerate} disabled={regenerating} className="btn btn-primary py-2">
              <RefreshCw className={`w-4 h-4 ${regenerating ? 'animate-spin' : ''}`} />
              {regenerating ? 'Working...' : 'Regenerate'}
            </button>
          </div>
        </div>
      </div>

      {/* Content grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 stagger-children">
        {context.content_pieces.map((content, idx) => {
          const platform = getPlatform(content.platform);
          const isExpanded = expandedIndex === idx;

          return (
            <div key={idx} className="card overflow-hidden card-interactive">
              {/* Platform header bar */}
              <div
                className="px-4 py-2.5 flex items-center justify-between"
                style={{ background: platform.gradient }}
              >
                <div className="flex items-center gap-2">
                  <span className="text-sm">{platform.icon}</span>
                  <span className="text-white text-xs font-semibold">{content.platform}</span>
                  <span className="text-white/60 text-[10px] px-2 py-0.5 rounded-full bg-white/15">
                    {content.content_type}
                  </span>
                </div>
                <button
                  onClick={(e) => { e.stopPropagation(); copyToClipboard(content, idx); }}
                  className="text-white/70 hover:text-white transition-colors p-1"
                >
                  {copiedIndex === idx
                    ? <Check className="w-4 h-4" />
                    : <Copy className="w-4 h-4" />}
                </button>
              </div>

              {/* Content body */}
              <div className="p-4">
                <h3 className="font-bold text-sm mb-2" style={{ color: 'var(--text-primary)' }}>
                  {content.headline}
                </h3>
                <p className={`text-xs leading-relaxed mb-3 ${isExpanded ? '' : 'line-clamp-3'}`}
                  style={{ color: 'var(--text-secondary)' }}>
                  {content.body}
                </p>

                {/* CTA */}
                <div className="rounded-lg p-2.5 mb-3" style={{ background: 'var(--brand-subtle)', border: '1px solid hsla(252, 78%, 60%, 0.15)' }}>
                  <p className="text-xs font-semibold" style={{ color: 'var(--brand-hsl)' }}>{content.cta}</p>
                </div>

                {/* Expand/collapse */}
                <button
                  onClick={() => setExpandedIndex(isExpanded ? null : idx)}
                  className="flex items-center gap-1 text-[11px] font-medium mb-2"
                  style={{ color: 'var(--text-muted)' }}
                >
                  {isExpanded ? <><ChevronUp className="w-3 h-3" /> Less</> : <><ChevronDown className="w-3 h-3" /> More</>}
                </button>

                {/* Expanded details */}
                {isExpanded && (
                  <div className="space-y-2 pt-2 border-t animate-fade-in-up" style={{ borderColor: 'var(--border)' }}>
                    {content.visual_suggestion && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider" style={{ color: 'var(--text-muted)' }}>Visual</p>
                        <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>{content.visual_suggestion}</p>
                      </div>
                    )}
                    {content.best_time_to_post && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider" style={{ color: 'var(--text-muted)' }}>Best Time</p>
                        <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>{content.best_time_to_post}</p>
                      </div>
                    )}
                    {content.hook && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider" style={{ color: 'var(--text-muted)' }}>Hook</p>
                        <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>{content.hook}</p>
                      </div>
                    )}
                  </div>
                )}

                {/* Hashtags */}
                {content.hashtags?.length > 0 && (
                  <div className="flex flex-wrap gap-1 mt-2">
                    {content.hashtags.slice(0, isExpanded ? undefined : 4).map((tag, i) => (
                      <span key={i} className="text-[10px] font-medium" style={{ color: 'var(--brand-hsl)' }}>
                        #{tag.replace('#', '')}
                      </span>
                    ))}
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
