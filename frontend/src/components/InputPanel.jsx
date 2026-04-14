import { useState } from 'react';
import { Sparkles, ArrowRight, Zap, BarChart3, Globe, MessageCircle, Users } from 'lucide-react';
import ThemeToggle from './ThemeToggle';

const examples = [
  { text: "I run a gym in Jaipur, get me more members especially women", icon: "💪" },
  { text: "Dental clinic in Mumbai, want more appointments", icon: "🦷" },
  { text: "Home bakery, want online cake orders in Delhi", icon: "🎂" },
  { text: "Driving school in Pune, need student enquiries", icon: "🚗" },
];

const features = [
  { icon: BarChart3, label: "Market Strategy", desc: "5 personas, 8 channels" },
  { icon: Zap, label: "Content Library", desc: "15 ready-to-post pieces" },
  { icon: Globe, label: "Landing Page", desc: "Conversion-optimized copy" },
  { icon: MessageCircle, label: "WhatsApp Bot", desc: "6-step lead qualifier" },
  { icon: Users, label: "Lead Tracking", desc: "Real-time dashboard" },
];

export default function InputPanel({ onSubmit, loading }) {
  const [input, setInput] = useState('');
  const [focused, setFocused] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (input.trim()) onSubmit(input);
  };

  return (
    <div className="min-h-screen mesh-bg flex flex-col" style={{ background: 'var(--bg-primary)' }}>
      {/* Top bar */}
      <div className="flex items-center justify-between px-6 py-4 relative z-10">
        <div className="flex items-center gap-3">
          <div
            className="w-9 h-9 rounded-xl flex items-center justify-center gradient-bg"
            style={{ boxShadow: '0 0 20px var(--brand-glow)' }}
          >
            <Sparkles className="w-5 h-5 text-white" />
          </div>
          <span className="font-bold text-lg" style={{ color: 'var(--text-primary)' }}>
            MarketingAI
          </span>
        </div>
        <ThemeToggle />
      </div>

      {/* Main content */}
      <div className="flex-1 flex items-center justify-center px-4 pb-8 relative z-10">
        <div className="max-w-2xl w-full">
          {/* Hero text */}
          <div className="text-center mb-10 animate-fade-in-up">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full text-xs font-semibold mb-6"
              style={{
                background: 'var(--brand-subtle)',
                color: 'var(--brand-hsl)',
                border: '1px solid',
                borderColor: 'hsla(252, 78%, 60%, 0.2)',
              }}
            >
              <Zap className="w-3.5 h-3.5" />
              AI-Powered Marketing in 60 Seconds
            </div>

            <h1 className="text-5xl font-extrabold mb-4 tracking-tight leading-[1.1]" style={{ color: 'var(--text-primary)' }}>
              Your <span className="gradient-text">AI Marketing</span><br />
              Employee is Here
            </h1>

            <p className="text-lg max-w-lg mx-auto" style={{ color: 'var(--text-secondary)' }}>
              Describe your business in one sentence. Get a complete marketing system — strategy, content, landing page, and WhatsApp bot.
            </p>
          </div>

          {/* Input card */}
          <div
            className="rounded-2xl p-1 mb-8 animate-fade-in-up"
            style={{
              animationDelay: '0.1s',
              background: focused
                ? 'linear-gradient(135deg, hsl(252, 78%, 60%), hsl(200, 90%, 56%))'
                : 'var(--border)',
              transition: 'background 0.4s ease',
            }}
          >
            <form
              onSubmit={handleSubmit}
              className="rounded-[14px] p-6"
              style={{ background: 'var(--bg-card)' }}
            >
              <textarea
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onFocus={() => setFocused(true)}
                onBlur={() => setFocused(false)}
                placeholder="e.g. I run a small gym in Jaipur, want more members especially women..."
                className="input resize-none text-base"
                style={{ minHeight: '110px', border: 'none', background: 'var(--bg-inset)', fontSize: '16px' }}
                disabled={loading}
              />
              <div className="flex items-center justify-between mt-4">
                <span className="text-xs" style={{ color: 'var(--text-muted)' }}>
                  {input.length > 0 ? `${input.length} characters` : 'Powered by AI agents'}
                </span>
                <button
                  type="submit"
                  disabled={loading || !input.trim()}
                  className="btn btn-primary px-6 py-3 text-base"
                  style={!loading && input.trim() ? { boxShadow: '0 0 25px var(--brand-glow)' } : {}}
                >
                  {loading ? (
                    <>
                      <svg className="w-5 h-5 animate-spin" viewBox="0 0 24 24" fill="none">
                        <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="3" strokeLinecap="round" className="opacity-25" />
                        <path d="M4 12a8 8 0 018-8" stroke="currentColor" strokeWidth="3" strokeLinecap="round" />
                      </svg>
                      Generating...
                    </>
                  ) : (
                    <>
                      Generate Campaign
                      <ArrowRight className="w-4 h-4" />
                    </>
                  )}
                </button>
              </div>
            </form>
          </div>

          {/* Examples */}
          <div className="mb-10 animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
            <p className="text-xs font-medium text-center mb-3" style={{ color: 'var(--text-muted)' }}>
              Try an example
            </p>
            <div className="flex flex-wrap gap-2 justify-center">
              {examples.map((ex, idx) => (
                <button
                  key={idx}
                  onClick={() => setInput(ex.text)}
                  disabled={loading}
                  className="flex items-center gap-2 px-4 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 hover:scale-[1.02]"
                  style={{
                    background: 'var(--bg-card)',
                    color: 'var(--text-secondary)',
                    border: '1px solid var(--border)',
                  }}
                  onMouseEnter={e => {
                    e.target.style.borderColor = 'var(--brand-hsl)';
                    e.target.style.color = 'var(--text-primary)';
                  }}
                  onMouseLeave={e => {
                    e.target.style.borderColor = 'var(--border)';
                    e.target.style.color = 'var(--text-secondary)';
                  }}
                >
                  <span>{ex.icon}</span>
                  <span>{ex.text.length > 38 ? ex.text.slice(0, 38) + '...' : ex.text}</span>
                </button>
              ))}
            </div>
          </div>

          {/* What you'll get strip */}
          <div className="animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
            <div className="flex items-center justify-center gap-6 flex-wrap">
              {features.map((f, i) => {
                const Icon = f.icon;
                return (
                  <div key={i} className="flex items-center gap-2.5 group">
                    <div
                      className="w-8 h-8 rounded-lg flex items-center justify-center transition-all duration-300 group-hover:scale-110"
                      style={{ background: 'var(--brand-subtle)' }}
                    >
                      <Icon className="w-4 h-4" style={{ color: 'var(--brand-hsl)' }} />
                    </div>
                    <div>
                      <p className="text-xs font-semibold" style={{ color: 'var(--text-primary)' }}>{f.label}</p>
                      <p className="text-[10px]" style={{ color: 'var(--text-muted)' }}>{f.desc}</p>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
