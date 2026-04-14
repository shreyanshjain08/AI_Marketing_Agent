import { createContext, useContext, useState, useCallback } from 'react';
import { CheckCircle, AlertCircle, Info, XCircle, X } from 'lucide-react';

const ToastContext = createContext(null);

export function useToast() {
  const ctx = useContext(ToastContext);
  if (!ctx) throw new Error('useToast must be used within ToastProvider');
  return ctx;
}

const icons = {
  success: CheckCircle,
  error: XCircle,
  warning: AlertCircle,
  info: Info,
};

const styles = {
  success: {
    bg: 'var(--success-bg)',
    border: 'var(--success)',
    icon: 'var(--success)',
    text: 'var(--success-text)',
  },
  error: {
    bg: 'var(--error-bg)',
    border: 'var(--error)',
    icon: 'var(--error)',
    text: 'var(--error-text)',
  },
  warning: {
    bg: 'var(--warning-bg)',
    border: 'var(--warning)',
    icon: 'var(--warning)',
    text: 'var(--warning-text)',
  },
  info: {
    bg: 'var(--info-bg)',
    border: 'var(--info)',
    icon: 'var(--info)',
    text: 'var(--info-text)',
  },
};

function Toast({ toast, onDismiss }) {
  const Icon = icons[toast.type] || Info;
  const style = styles[toast.type] || styles.info;

  return (
    <div
      style={{
        background: style.bg,
        borderLeft: `3px solid ${style.border}`,
        animation: toast.removing ? 'toast-out 0.3s ease-out forwards' : 'toast-in 0.4s ease-out',
      }}
      className="flex items-start gap-3 px-4 py-3 rounded-xl shadow-lg backdrop-blur-sm min-w-[320px] max-w-[420px]"
    >
      <Icon
        className="w-5 h-5 flex-shrink-0 mt-0.5"
        style={{ color: style.icon }}
      />
      <div className="flex-1 min-w-0">
        {toast.title && (
          <p className="font-semibold text-sm" style={{ color: 'var(--text-primary)' }}>
            {toast.title}
          </p>
        )}
        <p className="text-sm" style={{ color: style.text }}>
          {toast.message}
        </p>
      </div>
      <button
        onClick={() => onDismiss(toast.id)}
        className="flex-shrink-0 p-1 rounded-lg hover:opacity-70 transition-opacity"
        style={{ color: 'var(--text-muted)' }}
      >
        <X className="w-4 h-4" />
      </button>
    </div>
  );
}

export function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([]);

  const addToast = useCallback((message, type = 'info', title = null, duration = 4000) => {
    const id = Date.now() + Math.random();
    setToasts(prev => [...prev, { id, message, type, title, removing: false }]);

    if (duration > 0) {
      setTimeout(() => {
        setToasts(prev => prev.map(t => t.id === id ? { ...t, removing: true } : t));
        setTimeout(() => {
          setToasts(prev => prev.filter(t => t.id !== id));
        }, 300);
      }, duration);
    }

    return id;
  }, []);

  const dismiss = useCallback((id) => {
    setToasts(prev => prev.map(t => t.id === id ? { ...t, removing: true } : t));
    setTimeout(() => {
      setToasts(prev => prev.filter(t => t.id !== id));
    }, 300);
  }, []);

  const toast = useCallback({
    success: (msg, title) => addToast(msg, 'success', title),
    error: (msg, title) => addToast(msg, 'error', title),
    warning: (msg, title) => addToast(msg, 'warning', title),
    info: (msg, title) => addToast(msg, 'info', title),
  }, [addToast]);

  // Fix: toast needs to be an object
  const api = {
    success: (msg, title) => addToast(msg, 'success', title),
    error: (msg, title) => addToast(msg, 'error', title),
    warning: (msg, title) => addToast(msg, 'warning', title),
    info: (msg, title) => addToast(msg, 'info', title),
    dismiss,
  };

  return (
    <ToastContext.Provider value={api}>
      {children}
      {/* Toast container */}
      <div className="fixed bottom-6 right-6 z-[100] flex flex-col-reverse gap-3 pointer-events-none">
        {toasts.map(t => (
          <div key={t.id} className="pointer-events-auto">
            <Toast toast={t} onDismiss={dismiss} />
          </div>
        ))}
      </div>
    </ToastContext.Provider>
  );
}
