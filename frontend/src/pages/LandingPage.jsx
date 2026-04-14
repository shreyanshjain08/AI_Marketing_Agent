import { useParams } from 'react-router-dom';
import LandingPagePreview from '../components/LandingPagePreview';
import LandingPageDownload from '../components/LandingPageDownload';

export default function LandingPage({ campaignData, campaignId }) {
  const { campaignId: paramCampaignId } = useParams();
  const id = campaignId || paramCampaignId;

  return (
    <div className="animate-fade-in space-y-6">
      <LandingPageDownload campaignId={id} />
      <LandingPagePreview context={campaignData} campaignId={id} />
    </div>
  );
}
