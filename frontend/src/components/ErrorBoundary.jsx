import { Component } from 'react';
import { AlertTriangle, RefreshCw } from 'lucide-react';

class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    console.error('ErrorBoundary caught:', error, errorInfo);
    fetch('/api/v1/log_error', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ 
        error: error.toString(), 
        info: errorInfo.componentStack 
      })
    }).catch(console.error);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen flex items-center justify-center p-4 mesh-bg" style={{ background: 'var(--bg-primary)' }}>
          <div className="card max-w-md w-full p-8 text-center animate-fade-in-scale" style={{ boxShadow: 'var(--shadow-xl)' }}>
            <div
              className="w-16 h-16 rounded-2xl flex items-center justify-center mx-auto mb-5"
              style={{ background: 'var(--error-bg)' }}
            >
              <AlertTriangle className="w-8 h-8" style={{ color: 'var(--error)' }} />
            </div>
            <h2 className="text-xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
              Something Went Wrong
            </h2>
            <p className="text-sm mb-6" style={{ color: 'var(--text-secondary)' }}>
              The application encountered an error while rendering. This is likely a temporary issue.
            </p>
            <details className="mb-6 text-left">
              <summary className="cursor-pointer text-xs font-medium" style={{ color: 'var(--text-muted)' }}>
                Error details
              </summary>
              <pre
                className="mt-2 text-xs p-3 rounded-lg overflow-auto max-h-32 font-mono"
                style={{ background: 'var(--bg-inset)', color: 'var(--error)' }}
              >
                {this.state.error?.toString()}
              </pre>
            </details>
            <button
              onClick={() => window.location.reload()}
              className="btn btn-primary w-full justify-center py-3"
            >
              <RefreshCw className="w-4 h-4" />
              Reload Page
            </button>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}

export default ErrorBoundary;
