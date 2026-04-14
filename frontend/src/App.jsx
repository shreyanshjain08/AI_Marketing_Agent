import { useState, useEffect } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { api } from './api/client';
import { useCampaignStore } from './store/campaignStore';
import { ToastProvider, useToast } from './components/Toast';
import InputPanel from './components/InputPanel';
import DashboardLayout from './components/DashboardLayout';
import CampaignDashboard from './pages/CampaignDashboard';
import StrategyPage from './pages/StrategyPage';
import ContentPage from './pages/ContentPage';
import LandingPage from './pages/LandingPage';
import WhatsAppPage from './pages/WhatsAppPage';
import LeadsPage from './pages/LeadsPage';

function CampaignRoutes() {
  const [loading, setLoading] = useState(false);
  const [polling, setPolling] = useState(false);
  const toast = useToast();
  const { campaignId, campaignData, status, setCampaignId, setCampaignData, setStatus, reset } = useCampaignStore();

  useEffect(() => {
    if (!campaignId || !polling) return;

    const pollStatus = async () => {
      try {
        const statusRes = await api.getCampaignStatus(campaignId);
        setStatus(statusRes.data.pipeline_status);

        const pipelineStatus = statusRes.data.pipeline_status;
        const anyAgentDone = Object.values(pipelineStatus).some(s => s === 'done');

        if (anyAgentDone || statusRes.data.overall_status === 'done') {
          const campaignRes = await api.getCampaign(campaignId);
          setCampaignData(campaignRes.data.context);
        }

        if (statusRes.data.overall_status === 'done') {
          setPolling(false);
          toast.success('Campaign generated successfully!', '🎉 Complete');
        } else if (statusRes.data.overall_status === 'failed') {
          setPolling(false);
          toast.error('Campaign generation failed. Check the dashboard for details.');
        }
      } catch (error) {
        console.error('Polling error:', error);
      }
    };

    pollStatus();
    const interval = setInterval(pollStatus, 3000);
    return () => clearInterval(interval);
  }, [campaignId, polling]);

  const handleSubmit = async (input) => {
    setLoading(true);
    try {
      const response = await api.generateCampaign(input);
      setCampaignId(response.data.campaign_id);
      setPolling(true);
      toast.info('Campaign generation started — this takes about 60 seconds.');
    } catch (error) {
      console.error('Campaign generation failed:', error);
      toast.error('Failed to generate campaign. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleBack = () => {
    reset();
    setPolling(false);
  };

  if (!campaignId) {
    return <InputPanel onSubmit={handleSubmit} loading={loading} />;
  }

  return (
    <DashboardLayout onBack={handleBack}>
      <Routes>
        <Route path="/campaign/:campaignId" element={
          <CampaignDashboard status={status} campaignData={campaignData} />
        } />
        <Route path="/campaign/:campaignId/strategy" element={
          <StrategyPage campaignData={campaignData} />
        } />
        <Route path="/campaign/:campaignId/content" element={
          <ContentPage campaignData={campaignData} />
        } />
        <Route path="/campaign/:campaignId/landing" element={
          <LandingPage campaignData={campaignData} campaignId={campaignId} />
        } />
        <Route path="/campaign/:campaignId/whatsapp" element={
          <WhatsAppPage campaignData={campaignData} campaignId={campaignId} />
        } />
        <Route path="/campaign/:campaignId/leads" element={
          <LeadsPage campaignId={campaignId} />
        } />
        <Route path="*" element={<Navigate to={`/campaign/${campaignId}`} replace />} />
      </Routes>
    </DashboardLayout>
  );
}

function App() {
  return (
    <BrowserRouter>
      <ToastProvider>
        <CampaignRoutes />
      </ToastProvider>
    </BrowserRouter>
  );
}

export default App;
