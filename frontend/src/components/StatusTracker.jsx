import { CheckCircle, Circle, Loader, XCircle } from 'lucide-react';

const steps = [
  { key: 'strategy', label: 'Strategy', description: 'Analyzing market & personas' },
  { key: 'content', label: 'Content', description: 'Creating content pieces' },
  { key: 'lead_capture', label: 'Lead Capture', description: 'Building landing page' },
  { key: 'whatsapp', label: 'WhatsApp', description: 'Designing bot flow' },
  { key: 'dashboard', label: 'Complete', description: 'Finalizing campaign' },
];

export default function StatusTracker({ status }) {
  const getIcon = (stepStatus) => {
    switch (stepStatus) {
      case 'done':
        return (
          <div className="animate-bounce-in">
            <CheckCircle className="w-7 h-7" style={{ color: 'var(--success)' }} />
          </div>
        );
      case 'running':
        return (
          <div className="animate-pulse-glow rounded-full">
            <Loader className="w-7 h-7 animate-spin" style={{ color: 'var(--brand-hsl)' }} />
          </div>
        );
      case 'failed':
        return <XCircle className="w-7 h-7" style={{ color: 'var(--error)' }} />;
      default:
        return <Circle className="w-7 h-7" style={{ color: 'var(--border-hover)' }} />;
    }
  };

  const doneCount = Object.values(status || {}).filter(s => s === 'done').length;
  const totalSteps = steps.length;
  const progressPercent = (doneCount / totalSteps) * 100;

  return (
    <div
      className="card p-6 mb-6 animate-fade-in-up"
    >
      {/* Header with progress bar */}
      <div className="flex items-center justify-between mb-2">
        <h2 className="text-sm font-semibold" style={{ color: 'var(--text-primary)' }}>
          Pipeline Progress
        </h2>
        <span
          className="text-xs font-semibold px-2.5 py-1 rounded-full"
          style={{
            background: doneCount === totalSteps ? 'var(--success-bg)' : 'var(--brand-subtle)',
            color: doneCount === totalSteps ? 'var(--success)' : 'var(--brand-hsl)',
          }}
        >
          {doneCount}/{totalSteps} Complete
        </span>
      </div>

      {/* Progress bar */}
      <div
        className="w-full h-1.5 rounded-full mb-6 overflow-hidden"
        style={{ background: 'var(--bg-inset)' }}
      >
        <div
          className="h-full rounded-full transition-all duration-700 ease-out"
          style={{
            width: `${progressPercent}%`,
            background: doneCount === totalSteps
              ? 'var(--success)'
              : 'linear-gradient(90deg, var(--brand-hsl), hsl(200, 90%, 56%))',
          }}
        />
      </div>

      {/* Steps */}
      <div className="flex items-start justify-between">
        {steps.map((step, idx) => {
          const stepStatus = status?.[step.key] || 'pending';
          return (
            <div key={step.key} className="flex items-center flex-1">
              <div className="flex flex-col items-center w-full">
                {getIcon(stepStatus)}
                <span
                  className="text-xs mt-2 font-semibold"
                  style={{
                    color: stepStatus === 'done' ? 'var(--success)'
                      : stepStatus === 'running' ? 'var(--brand-hsl)'
                      : stepStatus === 'failed' ? 'var(--error)'
                      : 'var(--text-muted)',
                  }}
                >
                  {step.label}
                </span>
                <span className="text-[10px] mt-0.5 text-center" style={{ color: 'var(--text-muted)' }}>
                  {stepStatus === 'running' ? (
                    <span className="flex items-center gap-1">
                      <span className="typing-dot" />
                      <span className="typing-dot" />
                      <span className="typing-dot" />
                    </span>
                  ) : step.description}
                </span>
              </div>

              {idx < steps.length - 1 && (
                <div
                  className="h-[2px] flex-1 mx-1 mt-[-18px] rounded-full transition-all duration-500"
                  style={{
                    background: stepStatus === 'done' ? 'var(--success)' : 'var(--border)',
                  }}
                />
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
