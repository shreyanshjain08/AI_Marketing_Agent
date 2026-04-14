import json
import logging
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from sqlalchemy.orm import Session
from ..schemas.context import MarketingContext, AgentStatus
from ..services.llm_service import llm_service
from ..config import settings
from ..prompts import (
    EXTRACTOR_PROMPT, STRATEGY_PROMPT, CONTENT_PROMPT, 
    LEAD_CAPTURE_PROMPT, WHATSAPP_PROMPT
)
from ..models import Campaign, CampaignStatus
from datetime import datetime

logger = logging.getLogger(__name__)


class GraphState(TypedDict):
    """State object for LangGraph workflow."""
    context: MarketingContext
    campaign_id: int
    db: Session


class MarketingOrchestrator:
    """
    LangGraph-based orchestrator that coordinates all marketing agents.
    Each agent is a node in the graph, processing the shared MarketingContext.
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.graph = self._build_graph()
        self.llm = llm_service
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow."""
        workflow = StateGraph(GraphState)
        
        # Add nodes
        workflow.add_node("extract", self._extract_node)
        workflow.add_node("strategy", self._strategy_node)
        workflow.add_node("content", self._content_node)
        workflow.add_node("lead_capture", self._lead_capture_node)
        workflow.add_node("whatsapp", self._whatsapp_node)
        workflow.add_node("landing_html", self._landing_html_node)
        
        # Define edges
        workflow.set_entry_point("extract")
        workflow.add_edge("extract", "strategy")
        workflow.add_edge("strategy", "content")
        workflow.add_edge("content", "lead_capture")
        workflow.add_edge("lead_capture", "whatsapp")
        workflow.add_edge("whatsapp", "landing_html")
        workflow.add_edge("landing_html", END)
        
        return workflow.compile()
    
    async def run(self, raw_input: str, campaign_id: int) -> MarketingContext:
        """
        Execute the complete marketing pipeline.
        
        Args:
            raw_input: Natural language business description
            campaign_id: Database campaign ID
        
        Returns:
            Complete MarketingContext with all agent outputs
        """
        initial_state = GraphState(
            context=MarketingContext(raw_input=raw_input),
            campaign_id=campaign_id,
            db=self.db
        )
        
        try:
            final_state = await self.graph.ainvoke(initial_state)
            return final_state["context"]
        except Exception as e:
            logger.error(f"Pipeline failed: {str(e)}")
            raise
    
    async def _extract_node(self, state: GraphState) -> GraphState:
        """Extract business information from raw input."""
        logger.info("Running extraction agent")
        context = state["context"]
        
        try:
            prompt = EXTRACTOR_PROMPT.format(input=context.raw_input)
            result = await self.llm.generate(
                prompt,
                "",
                "json"
            )
            
            context.business_type = result.get("business_type", "business")
            context.business_name = result.get("business_name")
            context.goal = result.get("goal", "growth")
            context.location = result.get("location")
            context.target_audience_hint = result.get("target_audience_hint")
            context.budget_hint = result.get("budget_hint")
            context.timeline_hint = result.get("timeline_hint")
            
            # Fallback if empty
            if not context.business_type or context.business_type.strip() == "":
                context.business_type = "business"
            if not context.goal or context.goal.strip() == "":
                context.goal = "customer acquisition"
            
            logger.info(f"Extracted: {context.business_type} - {context.goal}")
        except Exception as e:
            logger.error(f"Extraction failed: {e}")
            context.errors["extract"] = str(e)
        
        state["context"] = context
        return state
    
    async def _strategy_node(self, state: GraphState) -> GraphState:
        """Generate marketing strategy with personas and channels."""
        logger.info("Running strategy agent")
        context = state["context"]
        context.status.strategy = AgentStatus.running
        await self._update_campaign(state["campaign_id"], context)
        
        try:
            prompt = STRATEGY_PROMPT.format(
                business_type=context.business_type,
                business_name=context.business_name or "the business",
                goal=context.goal,
                location=context.location or "local area"
            )
            
            result = await self.llm.generate(prompt, "", "json")
            
            from ..schemas.context import Persona, Channel, PricingStrategy, ActionPlan
            context.market_analysis = result.get("market_analysis", "")
            context.personas = [Persona(**p) for p in result.get("personas", [])]
            context.channels = [Channel(**c) for c in result.get("channels", [])]
            context.usp = result.get("usp", "")
            context.competitive_advantage = result.get("competitive_advantage", "")
            context.competitor_gap = result.get("competitor_gap", "")  # Legacy
            
            if "pricing_strategy" in result:
                context.pricing_strategy = PricingStrategy(**result["pricing_strategy"])
            if "action_plan" in result:
                context.action_plan = ActionPlan(**result["action_plan"])
            
            context.status.strategy = AgentStatus.done
            logger.info(f"Generated {len(context.personas)} personas, {len(context.channels)} channels")
        except Exception as e:
            logger.error(f"Strategy failed: {e}")
            context.status.strategy = AgentStatus.failed
            context.errors["strategy"] = str(e)
        
        await self._update_campaign(state["campaign_id"], context)
        state["context"] = context
        return state
    
    async def _content_node(self, state: GraphState) -> GraphState:
        """Generate content pieces for all channels."""
        logger.info("Running content agent")
        context = state["context"]
        context.status.content = AgentStatus.running
        await self._update_campaign(state["campaign_id"], context)
        
        try:
            personas_summary = ", ".join([p.segment_name for p in context.personas])
            channels_summary = ", ".join([c.name for c in context.channels])
            
            prompt = CONTENT_PROMPT.format(
                business_type=context.business_type,
                business_name=context.business_name or "the business",
                goal=context.goal,
                location=context.location or "local area",
                usp=context.usp,
                personas=personas_summary,
                channels=channels_summary
            )
            
            result = await self.llm.generate(prompt, "", "json")
            
            from ..schemas.context import ContentPiece
            context.content_pieces = [ContentPiece(**c) for c in result.get("content_pieces", [])]
            
            context.status.content = AgentStatus.done
            logger.info(f"Generated {len(context.content_pieces)} content pieces")
        except Exception as e:
            logger.error(f"Content generation failed: {e}")
            context.status.content = AgentStatus.failed
            context.errors["content"] = str(e)
        
        await self._update_campaign(state["campaign_id"], context)
        state["context"] = context
        return state
    
    async def _lead_capture_node(self, state: GraphState) -> GraphState:
        """Generate landing page copy."""
        logger.info("Running lead capture agent")
        context = state["context"]
        context.status.lead_capture = AgentStatus.running
        await self._update_campaign(state["campaign_id"], context)
        
        try:
            top_content = context.content_pieces[0] if context.content_pieces else None
            top_content_summary = f"{top_content.headline}: {top_content.body[:100]}" if top_content else "N/A"
            
            prompt = LEAD_CAPTURE_PROMPT.format(
                business_type=context.business_type,
                business_name=context.business_name or "the business",
                goal=context.goal,
                location=context.location or "local area",
                usp=context.usp,
                top_content=top_content_summary
            )
            
            result = await self.llm.generate(prompt, "", "json")
            
            from ..schemas.context import LandingPage
            context.landing_page = LandingPage(**result.get("landing_page", {}))
            
            context.status.lead_capture = AgentStatus.done
            logger.info("Landing page generated")
        except Exception as e:
            logger.error(f"Lead capture failed: {e}")
            context.status.lead_capture = AgentStatus.failed
            context.errors["lead_capture"] = str(e)
        
        await self._update_campaign(state["campaign_id"], context)
        state["context"] = context
        return state
    
    async def _whatsapp_node(self, state: GraphState) -> GraphState:
        """Generate WhatsApp bot conversation flow."""
        logger.info("Running WhatsApp agent")
        context = state["context"]
        context.status.whatsapp = AgentStatus.running
        await self._update_campaign(state["campaign_id"], context)
        
        try:
            prompt = WHATSAPP_PROMPT.format(
                business_type=context.business_type,
                business_name=context.business_name or "the business",
                goal=context.goal,
                location=context.location or "local area",
                usp=context.usp
            )
            
            result = await self.llm.generate(prompt, "", "json")
            
            from ..schemas.context import WhatsAppBot, WhatsAppMessage
            
            # Parse whatsapp_flow properly
            if "whatsapp_flow" in result and "business_info" in result:
                # Full WhatsAppBot structure
                whatsapp_flow_data = result["whatsapp_flow"]
                if isinstance(whatsapp_flow_data, list):
                    # Convert dicts to WhatsAppMessage objects
                    whatsapp_messages = [WhatsAppMessage(**msg) if isinstance(msg, dict) else msg for msg in whatsapp_flow_data]
                    result["whatsapp_flow"] = whatsapp_messages
                
                context.whatsapp_bot = WhatsAppBot(**result)
                context.whatsapp_flow = whatsapp_messages
            else:
                # Fallback to legacy format
                whatsapp_flow_data = result.get("whatsapp_flow", [])
                context.whatsapp_flow = [WhatsAppMessage(**m) if isinstance(m, dict) else m for m in whatsapp_flow_data]
            
            context.status.whatsapp = AgentStatus.done
            logger.info(f"WhatsApp flow with {len(context.whatsapp_flow)} steps generated")
        except Exception as e:
            logger.error(f"WhatsApp agent failed: {e}")
            context.status.whatsapp = AgentStatus.failed
            context.errors["whatsapp"] = str(e)
        
        await self._update_campaign(state["campaign_id"], context)
        state["context"] = context
        return state
    
    async def _landing_html_node(self, state: GraphState) -> GraphState:
        """Generate downloadable HTML landing pages."""
        logger.info("Running landing HTML generator")
        context = state["context"]
        
        try:
            from ..services.landing_html_generator import html_generator
            
            # Extract data
            landing_page_data = {
                "headline": context.landing_page.headline if context.landing_page else "",
                "subheadline": context.landing_page.subheadline if context.landing_page else "",
                "benefits": [b.model_dump() for b in context.landing_page.benefits] if context.landing_page and context.landing_page.benefits else [],
                "social_proof": [s.model_dump() for s in context.landing_page.social_proof] if context.landing_page and context.landing_page.social_proof else [],
                "cta": context.landing_page.cta if context.landing_page else "Get Started"
            }
            
            business_info = {
                "name": context.business_name or "Business",
                "phone": "",
                "location": context.location or ""
            }
            
            # Generate HTML for all templates
            templates = {}
            for template_name in ["modern_gradient", "minimal_clean", "bold_vibrant", "dark_mode"]:
                html_content = html_generator.generate(
                    campaign_id=state["campaign_id"],
                    landing_page_data=landing_page_data,
                    business_info=business_info,
                    template_style=template_name,
                    primary_color="#6366f1",
                    api_url="http://localhost:8000"
                )
                templates[template_name] = html_content
            
            # Store in context
            context.landing_page_html = templates
            context.status.dashboard = AgentStatus.done
            
            logger.info("HTML landing pages generated successfully")
            
        except Exception as e:
            logger.error(f"Landing HTML generation failed: {e}")
            context.errors["landing_html"] = str(e)
        
        await self._update_campaign(state["campaign_id"], context)
        state["context"] = context
        return state
    
    async def _update_campaign(self, campaign_id: int, context: MarketingContext):
        """Update campaign in database with current context."""
        campaign = self.db.query(Campaign).filter(Campaign.id == campaign_id).first()
        if campaign:
            campaign.context_json = context.model_dump_json()
            
            # Update overall status
            if any(s == AgentStatus.failed for s in [
                context.status.strategy, context.status.content,
                context.status.lead_capture, context.status.whatsapp
            ]):
                campaign.status = CampaignStatus.failed
            elif context.status.dashboard == AgentStatus.done:
                campaign.status = CampaignStatus.done
                campaign.completed_at = datetime.utcnow()
            else:
                campaign.status = CampaignStatus.running
            
            self.db.commit()
