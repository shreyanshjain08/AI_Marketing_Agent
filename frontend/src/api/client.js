import axios from 'axios';

const client = axios.create({
  baseURL: '/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 120_000, // 2 minutes — LLM pipeline can take 60-90s
});

// ── Response interceptor — log errors centrally ───────────────────────────
client.interceptors.response.use(
  (response) => response,
  (error) => {
    const status = error.response?.status;
    const message = error.response?.data?.message || error.message;
    console.error(`[API Error] ${status} — ${message}`);
    return Promise.reject(error);
  }
);

export const api = {
  // ── Campaign ──────────────────────────────────────────────────────────
  generateCampaign: (rawInput) =>
    client.post('/campaign/generate', { raw_input: rawInput }),

  getCampaign: (campaignId) =>
    client.get(`/campaign/${campaignId}`),

  getCampaignStatus: (campaignId) =>
    client.get(`/campaign/${campaignId}/status`),

  archiveCampaign: (campaignId) =>
    client.delete(`/campaign/${campaignId}`),

  // ── Campaign history ──────────────────────────────────────────────────
  listCampaigns: (skip = 0, limit = 20, status = null) =>
    client.get('/campaigns', { params: { skip, limit, ...(status && { status }) } }),

  // ── Regenerate / Variations ───────────────────────────────────────────
  regenerateAgent: (campaignId, agent, tone = 'professional') =>
    client.post('/regenerate', { campaign_id: campaignId, agent, tone }),

  generateVariations: (campaignId, agent, count = 3, tone = 'professional') =>
    client.post('/variations', { campaign_id: campaignId, agent, count, tone }),

  // ── Leads ─────────────────────────────────────────────────────────────
  createLead: (leadData) =>
    client.post('/leads', leadData),

  getLeads: (campaignId, skip = 0, limit = 50) =>
    client.get('/leads', { params: { campaign_id: campaignId, skip, limit } }),

  getLeadCount: (campaignId) =>
    client.get('/leads/count', { params: { campaign_id: campaignId } }),

  // ── WhatsApp ──────────────────────────────────────────────────────────
  simulateWhatsApp: (campaignId, userMessage, currentStep = null) =>
    client.post('/whatsapp/simulate', {
      campaign_id: campaignId,
      user_message: userMessage,
      current_step: currentStep,
    }),

  // ── Landing Page HTML ─────────────────────────────────────────────────
  downloadLandingPage: (campaignId, template = 'modern_gradient') =>
    client.get(`/campaign/${campaignId}/download/landing-page`, {
      params: { template },
      responseType: 'blob',
    }),

  previewLandingPage: (campaignId, template = 'modern_gradient') =>
    `/api/v1/campaign/${campaignId}/preview/landing-page?template=${template}`,

  generateLandingPageHTML: (campaignId) =>
    client.post(`/campaign/${campaignId}/generate-html`),

  // ── Health ────────────────────────────────────────────────────────────
  healthCheck: () =>
    client.get('/health'),
};

export default client;
