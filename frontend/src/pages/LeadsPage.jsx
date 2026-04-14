import { useParams } from 'react-router-dom';
import LeadsTable from '../components/LeadsTable';

export default function LeadsPage({ campaignId }) {
  const { campaignId: paramCampaignId } = useParams();
  const id = campaignId || paramCampaignId;

  return (
    <div className="animate-fade-in">
      <LeadsTable campaignId={id} />
    </div>
  );
}
