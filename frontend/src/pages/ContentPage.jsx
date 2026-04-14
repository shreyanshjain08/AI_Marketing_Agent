import ContentPanel from '../components/ContentPanel';

export default function ContentPage({ campaignData }) {
  return (
    <div className="animate-fade-in">
      <ContentPanel context={campaignData} />
    </div>
  );
}
