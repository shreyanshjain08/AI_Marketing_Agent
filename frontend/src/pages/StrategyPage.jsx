import { useNavigate, useParams } from 'react-router-dom';
import StrategyPanel from '../components/StrategyPanel';

export default function StrategyPage({ campaignData }) {
  return (
    <div className="animate-fade-in">
      <StrategyPanel context={campaignData} />
    </div>
  );
}
