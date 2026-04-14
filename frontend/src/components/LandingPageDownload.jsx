import { useState } from 'react';
import { Download, Eye, Check } from 'lucide-react';
import { api } from '../api/client';

const templates = [
  {
    id: 'modern_gradient',
    name: 'Modern Gradient',
    description: 'Colorful gradients with glassmorphism effects',
    preview: '🎨',
    color: 'from-indigo-500 to-purple-600'
  },
  {
    id: 'minimal_clean',
    name: 'Minimal Clean',
    description: 'Simple and professional white design',
    preview: '⚪',
    color: 'from-gray-400 to-gray-600'
  },
  {
    id: 'bold_vibrant',
    name: 'Bold & Vibrant',
    description: 'Eye-catching colors and large typography',
    preview: '🔥',
    color: 'from-red-500 to-orange-600'
  },
  {
    id: 'dark_mode',
    name: 'Dark Mode',
    description: 'Modern dark theme with neon accents',
    preview: '🌙',
    color: 'from-gray-800 to-black'
  }
];

export default function LandingPageDownload({ campaignId }) {
  const [selectedTemplate, setSelectedTemplate] = useState('modern_gradient');
  const [downloading, setDownloading] = useState(false);
  const [generating, setGenerating] = useState(false);

  const handleGenerate = async () => {
    setGenerating(true);
    try {
      await api.generateLandingPageHTML(campaignId);
      alert('HTML generated successfully! You can now download or preview.');
    } catch (error) {
      console.error('Generation failed:', error);
      alert('Failed to generate HTML. Please try again.');
    } finally {
      setGenerating(false);
    }
  };

  const handleDownload = async () => {
    setDownloading(true);
    try {
      const response = await api.downloadLandingPage(campaignId, selectedTemplate);
      
      // Create blob and download
      const blob = new Blob([response.data], { type: 'text/html' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `landing-page-${campaignId}-${selectedTemplate}.html`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Download failed:', error);
      alert('Failed to download landing page. Please try again.');
    } finally {
      setDownloading(false);
    }
  };

  const handlePreview = () => {
    const previewUrl = api.previewLandingPage(campaignId, selectedTemplate);
    window.open(previewUrl, '_blank');
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="card p-6">
        <div className="flex items-center gap-3 mb-4">
          <span className="text-3xl">📥</span>
          <div>
            <h2 className="text-2xl font-bold" style={{ color: 'var(--text-primary)' }}>
              Download Landing Page
            </h2>
            <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
              Choose a template and download ready-to-use HTML file
            </p>
          </div>
        </div>

        {/* Features */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mt-4">
          {[
            { icon: '✅', text: 'Mobile Responsive' },
            { icon: '⚡', text: 'Fast Loading' },
            { icon: '🎨', text: 'Professional Design' },
            { icon: '📝', text: 'Easy to Customize' }
          ].map((feature, idx) => (
            <div key={idx} className="flex items-center gap-2 text-sm" style={{ color: 'var(--text-muted)' }}>
              <span>{feature.icon}</span>
              <span>{feature.text}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Template Selection */}
      <div className="card p-6">
        <h3 className="text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>
          Choose Template Style
        </h3>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {templates.map((template) => (
            <button
              key={template.id}
              onClick={() => setSelectedTemplate(template.id)}
              className={`relative p-6 rounded-xl border-2 transition-all duration-200 text-left ${
                selectedTemplate === template.id
                  ? 'border-indigo-500 bg-indigo-50 dark:bg-indigo-900/20'
                  : 'border-gray-200 dark:border-gray-700 hover:border-indigo-300'
              }`}
            >
              {/* Selected Indicator */}
              {selectedTemplate === template.id && (
                <div className="absolute top-3 right-3 w-6 h-6 bg-indigo-500 rounded-full flex items-center justify-center">
                  <Check className="w-4 h-4 text-white" />
                </div>
              )}

              {/* Preview Icon */}
              <div className={`text-4xl mb-3 bg-gradient-to-r ${template.color} bg-clip-text text-transparent`}>
                {template.preview}
              </div>

              {/* Template Info */}
              <h4 className="font-semibold text-lg mb-1" style={{ color: 'var(--text-primary)' }}>
                {template.name}
              </h4>
              <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
                {template.description}
              </p>
            </button>
          ))}
        </div>
      </div>

      {/* Actions */}
      <div className="card p-6">
        {/* Generate Button (if HTML not available) */}
        <div className="mb-4">
          <button
            onClick={handleGenerate}
            disabled={generating}
            className="w-full flex items-center justify-center gap-2 px-6 py-3 bg-green-500 text-white rounded-lg font-semibold hover:bg-green-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {generating ? '⏳ Generating HTML...' : '🔄 Generate HTML Templates'}
          </button>
          <p className="text-xs text-center mt-2" style={{ color: 'var(--text-muted)' }}>
            Click if download/preview doesn't work
          </p>
        </div>

        <div className="flex flex-col sm:flex-row gap-4">
          {/* Preview Button */}
          <button
            onClick={handlePreview}
            className="flex-1 flex items-center justify-center gap-2 px-6 py-3 bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 rounded-lg font-semibold hover:bg-gray-200 dark:hover:bg-gray-700 transition-colors"
          >
            <Eye className="w-5 h-5" />
            Preview in Browser
          </button>

          {/* Download Button */}
          <button
            onClick={handleDownload}
            disabled={downloading}
            className="flex-1 flex items-center justify-center gap-2 px-6 py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-semibold hover:from-indigo-600 hover:to-purple-700 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <Download className="w-5 h-5" />
            {downloading ? 'Downloading...' : 'Download HTML File'}
          </button>
        </div>

        {/* Instructions */}
        <div className="mt-6 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-200 dark:border-blue-800">
          <h4 className="font-semibold text-sm mb-2 text-blue-900 dark:text-blue-100">
            📚 How to Use Your Downloaded File:
          </h4>
          <ol className="text-sm space-y-1 text-blue-800 dark:text-blue-200 list-decimal list-inside">
            <li>Download the HTML file</li>
            <li>Upload to Netlify, Vercel, or your hosting</li>
            <li>Your landing page is live! ✨</li>
            <li>Customize colors and text by editing the HTML</li>
          </ol>
        </div>

        {/* Hosting Options */}
        <div className="mt-4 grid grid-cols-3 gap-3">
          {[
            { name: 'Netlify', url: 'https://netlify.com/drop', icon: '🚀' },
            { name: 'Vercel', url: 'https://vercel.com', icon: '▲' },
            { name: 'GitHub Pages', url: 'https://pages.github.com', icon: '📄' }
          ].map((host) => (
            <a
              key={host.name}
              href={host.url}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center justify-center gap-2 p-3 bg-gray-50 dark:bg-gray-800 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors text-sm font-medium"
              style={{ color: 'var(--text-primary)' }}
            >
              <span>{host.icon}</span>
              <span>{host.name}</span>
            </a>
          ))}
        </div>
      </div>
    </div>
  );
}
