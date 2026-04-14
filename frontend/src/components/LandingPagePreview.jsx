import { useState } from 'react';
import { api } from '../api/client';
import { useToast } from './Toast';
import { CheckCircle, Shield, Star, Clock, ArrowRight, Lock } from 'lucide-react';

export default function LandingPagePreview({ context, campaignId }) {
  const [formData, setFormData] = useState({});
  const [submitted, setSubmitted] = useState(false);
  const toast = useToast();

  if (!context?.landing_page) {
    return (
      <div className="card p-12 text-center animate-fade-in">
        <Globe className="w-12 h-12 mx-auto mb-4" style={{ color: 'var(--text-muted)' }} />
        <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>No Landing Page Yet</h3>
        <p className="text-sm" style={{ color: 'var(--text-muted)' }}>Landing page is still being generated...</p>
      </div>
    );
  }

  const { landing_page } = context;
  const hero = landing_page.hero || {};
  const valueProps = landing_page.value_propositions || [];
  const formFields = landing_page.form_fields || ['name', 'email', 'phone'];
  const testimonials = landing_page.social_proof?.testimonials || [];
  const trustBadges = landing_page.social_proof?.trust_badges || [];
  const howItWorks = landing_page.how_it_works || [];
  const faq = landing_page.faq || [];
  const ctaText = landing_page.final_cta?.cta_text || hero.cta_text || 'Get Started';

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.createLead({
        campaign_id: campaignId,
        name: formData.name || 'Anonymous',
        email: formData.email,
        phone: formData.phone,
        source: 'landing_page',
        metadata_json: JSON.stringify(formData),
      });
      setSubmitted(true);
      toast.success('Lead captured successfully!');
      setTimeout(() => setSubmitted(false), 3000);
      setFormData({});
    } catch (error) {
      toast.error('Failed to submit lead');
    }
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="card p-5 flex items-center gap-3">
        <span className="text-2xl">🌐</span>
        <div>
          <h2 className="text-xl font-bold" style={{ color: 'var(--text-primary)' }}>Landing Page Preview</h2>
          <p className="text-xs" style={{ color: 'var(--text-muted)' }}>Interactive preview with working lead capture</p>
        </div>
      </div>

      {/* Browser mockup */}
      <div className="card overflow-hidden" style={{ boxShadow: 'var(--shadow-xl)' }}>
        {/* Browser chrome */}
        <div className="flex items-center gap-3 px-4 py-3 border-b" style={{ background: 'var(--bg-elevated)', borderColor: 'var(--border)' }}>
          <div className="flex gap-1.5">
            <div className="w-3 h-3 rounded-full" style={{ background: '#FF5F57' }} />
            <div className="w-3 h-3 rounded-full" style={{ background: '#FEBC2E' }} />
            <div className="w-3 h-3 rounded-full" style={{ background: '#28C840' }} />
          </div>
          <div
            className="flex-1 px-4 py-1.5 rounded-lg text-xs font-mono"
            style={{ background: 'var(--bg-inset)', color: 'var(--text-muted)' }}
          >
            🔒 your-business.com
          </div>
        </div>

        {/* Page content */}
        <div style={{ background: 'var(--bg-card)' }}>
          {/* Hero Section */}
          <div
            className="text-center px-8 py-16"
            style={{
              background: 'linear-gradient(180deg, var(--brand-subtle) 0%, var(--bg-card) 100%)',
            }}
          >
            <h1
              className="text-3xl md:text-4xl font-extrabold mb-4 leading-tight"
              style={{ color: 'var(--text-primary)' }}
            >
              {hero.headline || 'Welcome'}
            </h1>
            <p className="text-lg max-w-xl mx-auto mb-2" style={{ color: 'var(--text-secondary)' }}>
              {hero.subheadline || ''}
            </p>
            {hero.description && (
              <p className="text-sm max-w-lg mx-auto mb-6" style={{ color: 'var(--text-muted)' }}>
                {hero.description}
              </p>
            )}
            <button className="btn btn-primary px-8 py-3 text-base">
              {hero.cta_text || 'Get Started'} <ArrowRight className="w-4 h-4" />
            </button>
            {hero.cta_subtext && (
              <p className="text-xs mt-2" style={{ color: 'var(--text-muted)' }}>{hero.cta_subtext}</p>
            )}
          </div>

          {/* Value Propositions */}
          {valueProps.length > 0 && (
            <div className="px-8 py-10">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 max-w-2xl mx-auto">
                {valueProps.map((vp, idx) => (
                  <div key={idx} className="flex items-start gap-3 p-4 rounded-xl" style={{ background: 'var(--bg-inset)' }}>
                    <CheckCircle className="w-5 h-5 flex-shrink-0 mt-0.5" style={{ color: 'var(--success)' }} />
                    <div>
                      <p className="text-sm font-semibold" style={{ color: 'var(--text-primary)' }}>
                        {vp.benefit || vp}
                      </p>
                      {vp.outcome && <p className="text-xs mt-0.5" style={{ color: 'var(--text-muted)' }}>{vp.outcome}</p>}
                      {vp.timeframe && (
                        <span className="inline-flex items-center gap-1 text-[10px] mt-1 font-semibold" style={{ color: 'var(--brand-hsl)' }}>
                          <Clock className="w-3 h-3" /> {vp.timeframe}
                        </span>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* How it works */}
          {howItWorks.length > 0 && (
            <div className="px-8 py-10 border-t" style={{ borderColor: 'var(--border)' }}>
              <h3 className="text-xl font-bold text-center mb-8" style={{ color: 'var(--text-primary)' }}>How It Works</h3>
              <div className="flex items-start justify-center gap-4 max-w-3xl mx-auto flex-wrap">
                {howItWorks.map((step, idx) => (
                  <div key={idx} className="text-center flex-1 min-w-[140px]">
                    <div
                      className="w-10 h-10 rounded-full flex items-center justify-center mx-auto mb-3 font-bold text-sm"
                      style={{ background: 'var(--brand-hsl)', color: 'white' }}
                    >
                      {step.step || idx + 1}
                    </div>
                    <h4 className="text-sm font-semibold mb-1" style={{ color: 'var(--text-primary)' }}>{step.title}</h4>
                    <p className="text-xs" style={{ color: 'var(--text-muted)' }}>{step.description}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Lead Form */}
          <div className="px-8 py-10 border-t" style={{ borderColor: 'var(--border)' }}>
            <div className="max-w-md mx-auto">
              <div className="card p-6" style={{ boxShadow: 'var(--shadow-lg)', border: '2px solid var(--brand-hsl)' }}>
                {submitted ? (
                  <div className="text-center py-6 animate-bounce-in">
                    <CheckCircle className="w-14 h-14 mx-auto mb-3" style={{ color: 'var(--success)' }} />
                    <h3 className="text-lg font-bold mb-1" style={{ color: 'var(--text-primary)' }}>Thank You!</h3>
                    <p className="text-sm" style={{ color: 'var(--text-muted)' }}>We'll be in touch soon.</p>
                  </div>
                ) : (
                  <form onSubmit={handleSubmit}>
                    <h3 className="text-lg font-semibold mb-4 text-center" style={{ color: 'var(--text-primary)' }}>
                      {landing_page.form_headline || 'Get Started Today'}
                    </h3>
                    {formFields.map((field, idx) => (
                      <input
                        key={idx}
                        type={field.includes('email') ? 'email' : field.includes('phone') ? 'tel' : 'text'}
                        placeholder={field.replace('_', ' ').charAt(0).toUpperCase() + field.replace('_', ' ').slice(1)}
                        value={formData[field] || ''}
                        onChange={(e) => setFormData({ ...formData, [field]: e.target.value })}
                        className="input mb-3"
                        required={field === 'name' || field === 'phone'}
                      />
                    ))}
                    <button type="submit" className="btn btn-primary w-full py-3 text-base justify-center">
                      {ctaText} <ArrowRight className="w-4 h-4" />
                    </button>
                    {landing_page.form_privacy && (
                      <p className="flex items-center justify-center gap-1 text-[10px] mt-3" style={{ color: 'var(--text-muted)' }}>
                        <Lock className="w-3 h-3" /> {landing_page.form_privacy}
                      </p>
                    )}
                  </form>
                )}
              </div>
            </div>
          </div>

          {/* Testimonials */}
          {testimonials.length > 0 && (
            <div className="px-8 py-10 border-t" style={{ borderColor: 'var(--border)' }}>
              <h3 className="text-xl font-bold text-center mb-6" style={{ color: 'var(--text-primary)' }}>
                What Our Customers Say
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 max-w-2xl mx-auto">
                {testimonials.map((t, idx) => (
                  <div key={idx} className="p-5 rounded-xl" style={{ background: 'var(--bg-inset)' }}>
                    <div className="flex gap-1 mb-2">
                      {[...Array(5)].map((_, i) => (
                        <Star key={i} className="w-3.5 h-3.5 fill-current" style={{ color: 'var(--warning)' }} />
                      ))}
                    </div>
                    <p className="text-sm italic mb-3" style={{ color: 'var(--text-secondary)' }}>"{t.quote}"</p>
                    <div className="flex items-center gap-2">
                      <div
                        className="w-8 h-8 rounded-full flex items-center justify-center font-bold text-xs"
                        style={{ background: 'var(--brand-subtle)', color: 'var(--brand-hsl)' }}
                      >
                        {t.name?.charAt(0)}
                      </div>
                      <div>
                        <p className="text-xs font-semibold" style={{ color: 'var(--text-primary)' }}>{t.name}</p>
                        <p className="text-[10px]" style={{ color: 'var(--text-muted)' }}>{t.title}</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>

              {/* Trust badges */}
              {trustBadges.length > 0 && (
                <div className="flex items-center justify-center gap-3 mt-6 flex-wrap">
                  {trustBadges.map((badge, i) => (
                    <span key={i} className="flex items-center gap-1.5 text-xs font-medium px-3 py-1.5 rounded-full"
                      style={{ background: 'var(--bg-inset)', color: 'var(--text-muted)' }}>
                      <Shield className="w-3 h-3" /> {badge}
                    </span>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* FAQ */}
          {faq.length > 0 && (
            <div className="px-8 py-10 border-t" style={{ borderColor: 'var(--border)' }}>
              <h3 className="text-xl font-bold text-center mb-6" style={{ color: 'var(--text-primary)' }}>
                Frequently Asked Questions
              </h3>
              <div className="max-w-xl mx-auto space-y-3">
                {faq.map((item, idx) => (
                  <div key={idx} className="p-4 rounded-xl" style={{ background: 'var(--bg-inset)' }}>
                    <h4 className="text-sm font-semibold mb-1" style={{ color: 'var(--text-primary)' }}>{item.question}</h4>
                    <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>{item.answer}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
