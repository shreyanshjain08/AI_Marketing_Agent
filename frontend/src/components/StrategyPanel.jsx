import { Users, Target, RefreshCw, Download, Copy, Check, Sparkles, Edit2, Save, X, TrendingUp, ChevronDown, ChevronUp } from 'lucide-react';
import { useState } from 'react';
import { api } from '../api/client';
import { useParams } from 'react-router-dom';
import { useToast } from './Toast';
import VariationsModal from './VariationsModal';

export default function StrategyPanel({ context, onRegenerate }) {
  const { campaignId } = useParams();
  const toast = useToast();
  const [regenerating, setRegenerating] = useState(false);
  const [copied, setCopied] = useState(false);
  const [showVariations, setShowVariations] = useState(false);
  const [variations, setVariations] = useState([]);
  const [loadingVariations, setLoadingVariations] = useState(false);
  const [selectedTone, setSelectedTone] = useState('professional');
  const [editMode, setEditMode] = useState(false);
  const [editedUSP, setEditedUSP] = useState('');
  const [editedCompetitorGap, setEditedCompetitorGap] = useState('');
  const [expandedPersona, setExpandedPersona] = useState(null);

  if (!context?.personas?.length) {
    return (
      <div className="card p-12 text-center animate-fade-in">
        <Target className="w-12 h-12 mx-auto mb-4" style={{ color: 'var(--text-muted)' }} />
        <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>No Strategy Data Yet</h3>
        <p className="text-sm" style={{ color: 'var(--text-muted)' }}>Strategy is still being generated...</p>
      </div>
    );
  }

  const personas = context.personas || [];
  const channels = context.channels || [];
  const usp = context.usp || context.competitive_advantage || 'Unique value proposition';
  const competitorGap = context.competitor_gap || context.competitive_advantage || 'Competitive advantage';

  const handleGenerateVariations = async () => {
    if (!campaignId) return;
    setLoadingVariations(true);
    setShowVariations(true);
    try {
      const response = await api.generateVariations(campaignId, 'strategy', 3, selectedTone);
      setVariations(response.data.variations);
    } catch (error) {
      toast.error('Failed to generate variations');
      setShowVariations(false);
    } finally {
      setLoadingVariations(false);
    }
  };

  const handleSelectVariation = (variation) => {
    if (onRegenerate) onRegenerate(variation.data);
    toast.success('Strategy variation applied');
  };

  const handleEdit = () => {
    setEditMode(true);
    setEditedUSP(usp);
    setEditedCompetitorGap(competitorGap);
  };

  const handleSaveEdit = () => {
    if (onRegenerate) {
      onRegenerate({
        ...context,
        usp: editedUSP,
        competitor_gap: editedCompetitorGap,
        competitive_advantage: editedCompetitorGap,
      });
    }
    setEditMode(false);
    toast.success('Changes saved');
  };

  const handleCancelEdit = () => {
    setEditMode(false);
    setEditedUSP(usp);
    setEditedCompetitorGap(competitorGap);
  };

  const handleRegenerate = async () => {
    if (!campaignId) return;
    setRegenerating(true);
    try {
      const response = await api.regenerateAgent(campaignId, 'strategy');
      if (onRegenerate) onRegenerate(response.data.context);
      toast.success('Strategy regenerated successfully');
    } catch (error) {
      toast.error('Failed to regenerate strategy');
    } finally {
      setRegenerating(false);
    }
  };

  const handleExport = () => {
    const text = `MARKETING STRATEGY\n\nUSP: ${usp}\n\nCOMPETITIVE ADVANTAGE: ${competitorGap}\n\nPERSONAS:\n${personas.map((p, i) => `${i+1}. ${p.segment_name}\n   Age: ${p.demographics?.age_range}\n   Pain Points: ${(p.pain_points || []).join(', ')}\n`).join('\n')}\n\nCHANNELS:\n${channels.map((c, i) => `${i+1}. ${c.name} (Priority ${c.priority || i+1})\n   ${c.reason || c.why_it_works}\n`).join('\n')}`;
    const blob = new Blob([text], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'marketing-strategy.txt';
    a.click();
    toast.success('Strategy exported');
  };

  const handleCopy = () => {
    const text = `USP: ${usp}\n\nPersonas: ${personas.map(p => p.segment_name).join(', ')}\n\nChannels: ${channels.map(c => c.name).join(', ')}`;
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
    toast.info('Copied to clipboard');
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="card p-5">
        <div className="flex items-center justify-between flex-wrap gap-3">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl flex items-center justify-center" style={{ background: 'hsla(252, 78%, 60%, 0.12)' }}>
              <Target className="w-5 h-5" style={{ color: 'var(--brand-hsl)' }} />
            </div>
            <div>
              <h2 className="text-xl font-bold" style={{ color: 'var(--text-primary)' }}>Marketing Strategy</h2>
              <p className="text-xs" style={{ color: 'var(--text-muted)' }}>{personas.length} personas · {channels.length} channels</p>
            </div>
          </div>

          <div className="flex gap-2 items-center flex-wrap">
            <select
              value={selectedTone}
              onChange={(e) => setSelectedTone(e.target.value)}
              className="input py-2 px-3 text-xs w-auto"
              style={{ minWidth: '120px' }}
            >
              <option value="professional">Professional</option>
              <option value="casual">Casual</option>
              <option value="aggressive">Aggressive</option>
            </select>

            {editMode ? (
              <>
                <button onClick={handleSaveEdit} className="btn btn-primary py-2">
                  <Save className="w-4 h-4" /> Save
                </button>
                <button onClick={handleCancelEdit} className="btn btn-secondary py-2">
                  <X className="w-4 h-4" /> Cancel
                </button>
              </>
            ) : (
              <>
                <button onClick={handleEdit} className="btn btn-ghost"><Edit2 className="w-4 h-4" /></button>
                <button onClick={handleCopy} className="btn btn-ghost">
                  {copied ? <Check className="w-4 h-4" style={{ color: 'var(--success)' }} /> : <Copy className="w-4 h-4" />}
                </button>
                <button onClick={handleExport} className="btn btn-secondary py-2">
                  <Download className="w-4 h-4" /> Export
                </button>
                <button onClick={handleGenerateVariations} className="btn py-2" style={{ background: 'hsl(280, 68%, 56%)', color: 'white' }}>
                  <Sparkles className="w-4 h-4" /> 3 Options
                </button>
                <button onClick={handleRegenerate} disabled={regenerating} className="btn btn-primary py-2">
                  <RefreshCw className={`w-4 h-4 ${regenerating ? 'animate-spin' : ''}`} />
                  {regenerating ? 'Working...' : 'Regenerate'}
                </button>
              </>
            )}
          </div>
        </div>
      </div>

      <VariationsModal
        isOpen={showVariations}
        onClose={() => setShowVariations(false)}
        variations={variations}
        onSelect={handleSelectVariation}
        loading={loadingVariations}
      />

      {/* USP & Competitive Advantage */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="card p-5" style={{ borderLeft: '3px solid var(--brand-hsl)' }}>
          <h3 className="text-xs font-semibold uppercase tracking-wider mb-2" style={{ color: 'var(--brand-hsl)' }}>
            Unique Selling Proposition
          </h3>
          {editMode ? (
            <textarea value={editedUSP} onChange={(e) => setEditedUSP(e.target.value)} className="input text-sm" rows={3} />
          ) : (
            <p className="text-sm leading-relaxed" style={{ color: 'var(--text-secondary)' }}>{usp}</p>
          )}
        </div>
        <div className="card p-5" style={{ borderLeft: '3px solid var(--success)' }}>
          <h3 className="text-xs font-semibold uppercase tracking-wider mb-2" style={{ color: 'var(--success)' }}>
            Competitive Advantage
          </h3>
          {editMode ? (
            <textarea value={editedCompetitorGap} onChange={(e) => setEditedCompetitorGap(e.target.value)} className="input text-sm" rows={3} />
          ) : (
            <p className="text-sm leading-relaxed" style={{ color: 'var(--text-secondary)' }}>{competitorGap}</p>
          )}
        </div>
      </div>

      {/* Personas */}
      <div>
        <div className="flex items-center gap-2 mb-4">
          <Users className="w-5 h-5" style={{ color: 'var(--brand-hsl)' }} />
          <h3 className="text-lg font-semibold" style={{ color: 'var(--text-primary)' }}>Target Personas</h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 stagger-children">
          {personas.map((persona, idx) => {
            const isExpanded = expandedPersona === idx;
            return (
              <div
                key={idx}
                className="card p-5 cursor-pointer card-interactive"
                onClick={() => setExpandedPersona(isExpanded ? null : idx)}
              >
                <div className="flex items-start justify-between mb-3">
                  <div
                    className="w-10 h-10 rounded-full flex items-center justify-center font-bold text-sm"
                    style={{
                      background: `hsl(${(idx * 60) + 200}, 60%, 92%)`,
                      color: `hsl(${(idx * 60) + 200}, 60%, 40%)`,
                    }}
                  >
                    {persona.segment_name?.charAt(0) || 'P'}
                  </div>
                  {isExpanded ? <ChevronUp className="w-4 h-4" style={{ color: 'var(--text-muted)' }} />
                    : <ChevronDown className="w-4 h-4" style={{ color: 'var(--text-muted)' }} />}
                </div>

                <h4 className="font-semibold text-sm mb-1" style={{ color: 'var(--text-primary)' }}>
                  {persona.segment_name}
                </h4>
                <p className="text-xs mb-3" style={{ color: 'var(--text-muted)' }}>
                  {persona.demographics?.age_range} · {persona.demographics?.occupation}
                </p>

                {/* Pain points */}
                <div className="mb-3">
                  <p className="text-[10px] font-semibold uppercase tracking-wider mb-1.5" style={{ color: 'var(--text-muted)' }}>Pain Points</p>
                  <div className="flex flex-wrap gap-1">
                    {(persona.pain_points || []).slice(0, isExpanded ? undefined : 3).map((pain, i) => (
                      <span key={i} className="text-[11px] px-2 py-0.5 rounded-full"
                        style={{ background: 'var(--error-bg)', color: 'var(--error-text)' }}>
                        {pain}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Expanded content */}
                {isExpanded && (
                  <div className="space-y-3 animate-fade-in-up pt-2 border-t" style={{ borderColor: 'var(--border)' }}>
                    <div>
                      <p className="text-[10px] font-semibold uppercase tracking-wider mb-1.5" style={{ color: 'var(--text-muted)' }}>Desires</p>
                      <div className="flex flex-wrap gap-1">
                        {(persona.desires || []).map((d, i) => (
                          <span key={i} className="text-[11px] px-2 py-0.5 rounded-full"
                            style={{ background: 'var(--success-bg)', color: 'var(--success-text)' }}>
                            {d}
                          </span>
                        ))}
                      </div>
                    </div>
                    <div>
                      <p className="text-[10px] font-semibold uppercase tracking-wider mb-1.5" style={{ color: 'var(--text-muted)' }}>Channels</p>
                      <div className="flex flex-wrap gap-1">
                        {(persona.preferred_channels || []).map((ch, i) => (
                          <span key={i} className="text-[11px] px-2 py-0.5 rounded-full"
                            style={{ background: 'var(--info-bg)', color: 'var(--info-text)' }}>
                            {ch}
                          </span>
                        ))}
                      </div>
                    </div>
                    <div>
                      <p className="text-[10px] font-semibold uppercase tracking-wider mb-1" style={{ color: 'var(--text-muted)' }}>
                        Buying Trigger
                      </p>
                      <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>{persona.buying_trigger}</p>
                    </div>
                    <div>
                      <p className="text-[10px] font-semibold uppercase tracking-wider mb-1" style={{ color: 'var(--text-muted)' }}>
                        Message Angle
                      </p>
                      <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>{persona.message_angle}</p>
                    </div>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </div>

      {/* Channels */}
      {channels.length > 0 && (
        <div>
          <div className="flex items-center gap-2 mb-4">
            <TrendingUp className="w-5 h-5" style={{ color: 'var(--success)' }} />
            <h3 className="text-lg font-semibold" style={{ color: 'var(--text-primary)' }}>Recommended Channels</h3>
          </div>
          <div className="space-y-3 stagger-children">
            {channels.sort((a, b) => (a.priority || 0) - (b.priority || 0)).map((channel, idx) => (
              <div key={idx} className="card p-4 flex items-start gap-4">
                <div
                  className="w-9 h-9 rounded-xl flex items-center justify-center flex-shrink-0 font-bold text-sm"
                  style={{
                    background: idx < 3 ? 'var(--brand-hsl)' : 'var(--bg-inset)',
                    color: idx < 3 ? 'white' : 'var(--text-muted)',
                  }}
                >
                  {channel.priority || idx + 1}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-1">
                    <h4 className="font-semibold text-sm" style={{ color: 'var(--text-primary)' }}>{channel.name}</h4>
                    {idx < 3 && (
                      <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full"
                        style={{ background: 'var(--warning-bg)', color: 'var(--warning-text)' }}>
                        Top Pick
                      </span>
                    )}
                  </div>
                  <p className="text-xs mb-2" style={{ color: 'var(--text-secondary)' }}>
                    {channel.reason || channel.why_it_works}
                  </p>
                  <div className="flex gap-2 flex-wrap">
                    <span className="badge" style={{ background: 'var(--brand-subtle)', color: 'var(--brand-hsl)' }}>
                      {channel.estimated_reach || channel.expected_reach}
                    </span>
                    <span className="badge" style={{ background: 'var(--info-bg)', color: 'var(--info-text)' }}>
                      {channel.content_format || channel.content_strategy}
                    </span>
                    {channel.budget_estimate && (
                      <span className="badge" style={{ background: 'var(--success-bg)', color: 'var(--success-text)' }}>
                        {channel.budget_estimate}
                      </span>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
