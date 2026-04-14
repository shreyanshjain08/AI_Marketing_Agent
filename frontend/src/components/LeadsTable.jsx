import { useEffect, useState } from 'react';
import { Download, Users, Mail, Phone, Clock, Search } from 'lucide-react';
import { api } from '../api/client';
import { useToast } from './Toast';

export default function LeadsTable({ campaignId }) {
  const [leads, setLeads] = useState([]);
  const [count, setCount] = useState(0);
  const [searchTerm, setSearchTerm] = useState('');
  const toast = useToast();

  useEffect(() => {
    if (!campaignId) return;

    const fetchLeads = async () => {
      try {
        const [leadsRes, countRes] = await Promise.all([
          api.getLeads(campaignId),
          api.getLeadCount(campaignId),
        ]);
        setLeads(leadsRes.data);
        setCount(countRes.data.count);
      } catch (error) {
        console.error('Failed to fetch leads:', error);
      }
    };

    fetchLeads();
    const interval = setInterval(fetchLeads, 10000);
    return () => clearInterval(interval);
  }, [campaignId]);

  const exportToCSV = () => {
    const headers = ['Name', 'Email', 'Phone', 'Source', 'Created At'];
    const rows = leads.map(lead => [
      lead.name,
      lead.email || '',
      lead.phone || '',
      lead.source,
      new Date(lead.created_at).toLocaleString(),
    ]);
    const csv = [headers, ...rows].map(row => row.join(',')).join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `leads-${campaignId}.csv`;
    a.click();
    toast.success('Leads exported as CSV');
  };

  const filtered = leads.filter(lead =>
    !searchTerm ||
    lead.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    lead.email?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    lead.phone?.includes(searchTerm)
  );

  const sourceColors = {
    landing_page: { bg: 'var(--brand-subtle)', color: 'var(--brand-hsl)' },
    whatsapp: { bg: 'var(--success-bg)', color: 'var(--success)' },
    manual: { bg: 'var(--info-bg)', color: 'var(--info)' },
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="card p-5">
        <div className="flex items-center justify-between flex-wrap gap-3">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl flex items-center justify-center" style={{ background: 'hsla(210, 92%, 56%, 0.12)' }}>
              <Users className="w-5 h-5" style={{ color: 'hsl(210, 92%, 56%)' }} />
            </div>
            <div>
              <h2 className="text-xl font-bold" style={{ color: 'var(--text-primary)' }}>Captured Leads</h2>
              <p className="text-xs" style={{ color: 'var(--text-muted)' }}>{count} total leads</p>
            </div>
            <span className="badge" style={{ background: 'var(--brand-subtle)', color: 'var(--brand-hsl)', fontSize: '13px' }}>
              {count}
            </span>
          </div>
          <div className="flex items-center gap-3">
            {/* Search */}
            <div className="relative">
              <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2" style={{ color: 'var(--text-muted)' }} />
              <input
                type="text"
                value={searchTerm}
                onChange={e => setSearchTerm(e.target.value)}
                placeholder="Search leads..."
                className="input py-2 pl-9 pr-3 text-xs"
                style={{ width: '180px' }}
              />
            </div>
            {leads.length > 0 && (
              <button onClick={exportToCSV} className="btn py-2" style={{ background: 'var(--success)', color: 'white' }}>
                <Download className="w-4 h-4" /> Export CSV
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Table or empty state */}
      {filtered.length === 0 ? (
        <div className="card p-12 text-center">
          <Users className="w-12 h-12 mx-auto mb-4" style={{ color: 'var(--text-muted)', opacity: 0.4 }} />
          <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>
            {leads.length === 0 ? 'No Leads Captured Yet' : 'No Matching Leads'}
          </h3>
          <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
            {leads.length === 0
              ? 'Share your landing page to start collecting leads!'
              : 'Try adjusting your search term.'}
          </p>
        </div>
      ) : (
        <div className="card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr style={{ borderBottom: '1px solid var(--border)' }}>
                  {['Name', 'Email', 'Phone', 'Source', 'Time'].map(header => (
                    <th key={header} className="text-left py-3.5 px-5 text-xs font-semibold uppercase tracking-wider"
                      style={{ color: 'var(--text-muted)', background: 'var(--bg-inset)' }}>
                      {header}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {filtered.map((lead, idx) => {
                  const sc = sourceColors[lead.source] || sourceColors.manual;
                  return (
                    <tr key={lead.id}
                      className="transition-colors duration-150"
                      style={{ borderBottom: '1px solid var(--border)' }}
                      onMouseEnter={e => e.currentTarget.style.background = 'var(--bg-inset)'}
                      onMouseLeave={e => e.currentTarget.style.background = 'transparent'}
                    >
                      <td className="py-3.5 px-5">
                        <div className="flex items-center gap-2.5">
                          <div
                            className="w-8 h-8 rounded-full flex items-center justify-center font-semibold text-xs"
                            style={{ background: 'var(--brand-subtle)', color: 'var(--brand-hsl)' }}
                          >
                            {lead.name?.charAt(0)?.toUpperCase()}
                          </div>
                          <span className="text-sm font-medium" style={{ color: 'var(--text-primary)' }}>{lead.name}</span>
                        </div>
                      </td>
                      <td className="py-3.5 px-5">
                        {lead.email ? (
                          <span className="flex items-center gap-1.5 text-sm" style={{ color: 'var(--text-secondary)' }}>
                            <Mail className="w-3.5 h-3.5" style={{ color: 'var(--text-muted)' }} />
                            {lead.email}
                          </span>
                        ) : (
                          <span className="text-sm" style={{ color: 'var(--text-muted)' }}>—</span>
                        )}
                      </td>
                      <td className="py-3.5 px-5">
                        {lead.phone ? (
                          <span className="flex items-center gap-1.5 text-sm" style={{ color: 'var(--text-secondary)' }}>
                            <Phone className="w-3.5 h-3.5" style={{ color: 'var(--text-muted)' }} />
                            {lead.phone}
                          </span>
                        ) : (
                          <span className="text-sm" style={{ color: 'var(--text-muted)' }}>—</span>
                        )}
                      </td>
                      <td className="py-3.5 px-5">
                        <span className="badge" style={{ background: sc.bg, color: sc.color }}>
                          {lead.source}
                        </span>
                      </td>
                      <td className="py-3.5 px-5">
                        <span className="flex items-center gap-1.5 text-xs" style={{ color: 'var(--text-muted)' }}>
                          <Clock className="w-3.5 h-3.5" />
                          {new Date(lead.created_at).toLocaleString()}
                        </span>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
