import { X, Loader, Check } from 'lucide-react';
import { useState } from 'react';

export default function VariationsModal({ isOpen, onClose, variations, onSelect, loading }) {
  const [selectedIndex, setSelectedIndex] = useState(null);

  if (!isOpen) return null;

  const handleSelect = (index) => {
    setSelectedIndex(index);
    if (onSelect) onSelect(variations[index]);
  };

  return (
    <div
      className="fixed inset-0 flex items-center justify-center z-50 p-4 animate-fade-in"
      style={{ background: 'var(--bg-overlay)' }}
      onClick={onClose}
    >
      <div
        className="card max-w-5xl w-full max-h-[85vh] overflow-hidden flex flex-col animate-fade-in-scale"
        style={{ boxShadow: 'var(--shadow-xl)' }}
        onClick={e => e.stopPropagation()}
      >
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b" style={{ borderColor: 'var(--border)' }}>
          <div>
            <h2 className="text-xl font-bold" style={{ color: 'var(--text-primary)' }}>
              Choose Your Variation
            </h2>
            <p className="text-xs mt-1" style={{ color: 'var(--text-muted)' }}>
              Select the option that best fits your brand
            </p>
          </div>
          <button
            onClick={onClose}
            className="w-9 h-9 rounded-xl flex items-center justify-center transition-colors"
            style={{ background: 'var(--bg-inset)', color: 'var(--text-muted)' }}
            onMouseEnter={e => { e.currentTarget.style.background = 'var(--border)'; }}
            onMouseLeave={e => { e.currentTarget.style.background = 'var(--bg-inset)'; }}
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Content */}
        <div className="flex-1 overflow-y-auto p-6">
          {loading ? (
            <div className="flex flex-col items-center justify-center py-16">
              <Loader className="w-10 h-10 animate-spin mb-4" style={{ color: 'var(--brand-hsl)' }} />
              <p className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Generating variations...</p>
              <p className="text-xs mt-1" style={{ color: 'var(--text-muted)' }}>This may take a moment</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {variations.map((variation, index) => (
                <div
                  key={index}
                  onClick={() => handleSelect(index)}
                  className="card p-5 cursor-pointer transition-all duration-200"
                  style={{
                    borderColor: selectedIndex === index ? 'var(--brand-hsl)' : 'var(--border)',
                    borderWidth: selectedIndex === index ? '2px' : '1px',
                    background: selectedIndex === index ? 'var(--brand-subtle)' : 'var(--bg-card)',
                    transform: selectedIndex === index ? 'scale(1.02)' : 'scale(1)',
                  }}
                >
                  <div className="flex items-center justify-between mb-4">
                    <span className="badge" style={{ background: 'var(--bg-inset)', color: 'var(--text-secondary)' }}>
                      Option {variation.variation_number}
                    </span>
                    {selectedIndex === index && (
                      <div className="w-6 h-6 rounded-full flex items-center justify-center animate-bounce-in"
                        style={{ background: 'var(--brand-hsl)' }}>
                        <Check className="w-3.5 h-3.5 text-white" />
                      </div>
                    )}
                  </div>

                  <div className="space-y-3">
                    {variation.data.personas && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider mb-1" style={{ color: 'var(--text-muted)' }}>Personas</p>
                        <p className="text-sm font-medium" style={{ color: 'var(--text-primary)' }}>
                          {variation.data.personas.slice(0, 3).map(p => p.segment_name).join(', ')}
                        </p>
                      </div>
                    )}

                    {variation.data.usp && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider mb-1" style={{ color: 'var(--text-muted)' }}>USP</p>
                        <p className="text-xs line-clamp-2" style={{ color: 'var(--text-secondary)' }}>
                          {variation.data.usp}
                        </p>
                      </div>
                    )}

                    {variation.data.content_pieces && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider mb-1" style={{ color: 'var(--text-muted)' }}>Content</p>
                        <p className="text-sm font-medium" style={{ color: 'var(--text-primary)' }}>
                          {variation.data.content_pieces.length} pieces
                        </p>
                        <p className="text-xs line-clamp-1 mt-0.5" style={{ color: 'var(--text-secondary)' }}>
                          {variation.data.content_pieces[0]?.headline}
                        </p>
                      </div>
                    )}

                    {variation.data.landing_page && (
                      <div>
                        <p className="text-[10px] font-semibold uppercase tracking-wider mb-1" style={{ color: 'var(--text-muted)' }}>Landing Page</p>
                        <p className="text-xs line-clamp-2" style={{ color: 'var(--text-secondary)' }}>
                          {variation.data.landing_page.hero?.headline}
                        </p>
                      </div>
                    )}

                    <div className="pt-2 border-t" style={{ borderColor: 'var(--border)' }}>
                      <span className="badge" style={{ background: 'var(--bg-inset)', color: 'var(--text-muted)' }}>
                        {variation.tone}
                      </span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Footer */}
        <div className="p-6 border-t flex justify-end gap-3" style={{ borderColor: 'var(--border)' }}>
          <button onClick={onClose} className="btn btn-secondary">
            Cancel
          </button>
          <button
            onClick={() => {
              if (selectedIndex !== null && onSelect) {
                onSelect(variations[selectedIndex]);
                onClose();
              }
            }}
            disabled={selectedIndex === null}
            className="btn btn-primary"
          >
            Use Selected
          </button>
        </div>
      </div>
    </div>
  );
}
