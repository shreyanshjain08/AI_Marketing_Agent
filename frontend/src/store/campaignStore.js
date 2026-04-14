import { create } from 'zustand';
import { persist } from 'zustand/middleware';

export const useCampaignStore = create(
  persist(
    (set) => ({
      campaignId: null,
      campaignData: null,
      status: null,
      leads: [],
      
      setCampaignId: (id) => set({ campaignId: id }),
      setCampaignData: (data) => set({ campaignData: data }),
      setStatus: (status) => set({ status }),
      setLeads: (leads) => set({ leads }),
      
      reset: () => set({
        campaignId: null,
        campaignData: null,
        status: null,
        leads: []
      }),
    }),
    {
      name: 'campaign-storage',
    }
  )
);
