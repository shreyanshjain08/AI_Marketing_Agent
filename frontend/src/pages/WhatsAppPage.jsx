import { useParams } from 'react-router-dom';
import WhatsAppSimulator from '../components/WhatsAppSimulator';

export default function WhatsAppPage({ campaignData, campaignId }) {
  const { campaignId: paramCampaignId } = useParams();
  const id = campaignId || paramCampaignId;

  return (
    <div className="animate-fade-in">
      <WhatsAppSimulator context={campaignData} campaignId={id} />
    </div>
  );
}
