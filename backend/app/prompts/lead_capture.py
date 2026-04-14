"""Landing page prompt with few-shot examples and conversion optimization rules."""

LEAD_CAPTURE_PROMPT = """You are a conversion rate optimization expert who has created landing pages that convert at 15-25% (industry average is 2-5%). You've generated $50M+ in revenue through high-converting pages.

Business: {business_type}
Business Name: {business_name}
Goal: {goal}
Location: {location}
USP: {usp}
Top Content: {top_content}

═══════════════════════════════════════════════════════════════
📋 20 GOLDEN RULES FOR HIGH-CONVERTING LANDING PAGES
═══════════════════════════════════════════════════════════════

HEADLINE RULES:
1. Lead with BENEFIT not feature - "Lose 5kg in 30 days" not "Join our gym"
2. Be SPECIFIC - numbers, timeframes, outcomes
3. Address ONE pain point - the biggest one
4. Use power words - Guaranteed, Proven, Fast, Easy, Simple
5. Keep it under 12 words - clarity over cleverness

VALUE PROPOSITION RULES:
6. Focus on OUTCOMES not process - "Get 50 leads" not "Use our software"
7. Include TIMEFRAME - "in 30 days", "within 24 hours"
8. Quantify EVERYTHING - "Save ₹50,000", "Gain 2 hours daily"
9. Use "Get X without Y" formula - "Get fit without gym", "Grow business without ads"
10. Make it BELIEVABLE - don't overpromise

SOCIAL PROOF RULES:
11. Use SPECIFIC numbers - "500+ customers" not "many customers"
12. Include RESULTS in testimonials - "Lost 7kg" not "Great gym"
13. Use REAL names and photos - builds trust
14. Show RECENT results - "Last month" not "years ago"
15. Include OBJECTION-BUSTING proof - address fears

CTA RULES:
16. Use ACTION verbs - "Get", "Start", "Book", "Claim", "Download"
17. Create URGENCY - "Today only", "Limited spots", "Offer ends"
18. Remove FRICTION - "No credit card", "Free trial", "Cancel anytime"
19. Repeat CTA 3-4 times - top, middle, bottom
20. Make button STAND OUT - contrasting color, large size

═══════════════════════════════════════════════════════════════
🎯 FEW-SHOT EXAMPLE: Women's Gym Landing Page
═══════════════════════════════════════════════════════════════

{{
  "landing_page": {{
    "hero": {{
      "headline": "Lose 5-8kg in 90 Days Without Starving Yourself",
      "subheadline": "Join 200+ working women in Jaipur who transformed their bodies with just 45 minutes a day",
      "description": "Women-only gym with flexible timings (6 AM-10 PM), personalized workout plans, and a supportive community. No judgment. All support. Results guaranteed or money back.",
      "cta_text": "Book Your FREE Trial Class",
      "cta_subtext": "Limited to 10 women this week • No credit card required"
    }},
    "value_propositions": [
      {{
        "benefit": "Lose 5-8kg in 90 days",
        "outcome": "Fit into your favorite clothes again and feel confident",
        "timeframe": "See visible results in first 30 days",
        "icon_suggestion": "Scale with downward arrow"
      }},
      {{
        "benefit": "Work out on YOUR schedule",
        "outcome": "Never miss a workout with 6 AM-10 PM timings",
        "timeframe": "Flexible daily",
        "icon_suggestion": "Clock"
      }},
      {{
        "benefit": "Women-only environment",
        "outcome": "No stares, no judgment, just support from 200+ women",
        "timeframe": "Immediate comfort",
        "icon_suggestion": "Group of women"
      }},
      {{
        "benefit": "Personal trainer included",
        "outcome": "Get customized workout plan for your body type and goals",
        "timeframe": "From day 1",
        "icon_suggestion": "Trainer with clipboard"
      }},
      {{
        "benefit": "Nutrition guidance",
        "outcome": "Lose weight without crash diets or giving up your favorite foods",
        "timeframe": "Weekly meal plans",
        "icon_suggestion": "Healthy food plate"
      }}
    ]],
    "social_proof": {{
      "credibility": "3 years in business • 200+ active members • 1,000+ kg lost collectively • Featured in Jaipur Times",
      "testimonials": [
        {{
          "quote": "I lost 9kg in 75 days! As a working mom with a desk job, I thought it was impossible. But the flexible timings and supportive community made all the difference. I actually look forward to my workouts now.",
          "name": "Priya Sharma",
          "title": "HR Manager, Age 32",
          "result": "Lost 9kg in 75 days"
        }},
        {{
          "quote": "Finally, a gym where I don't feel intimidated! The trainers understand women's bodies and the all-women environment is so comfortable. I've gained strength and confidence I never had before.",
          "name": "Anjali Verma",
          "title": "Software Engineer, Age 28",
          "result": "Lost 6kg, gained muscle tone"
        }},
        {{
          "quote": "Best investment I made this year. The ₹3,999/month is less than what I spent on Swiggy! I have more energy, better sleep, and I'm the fittest I've been in 10 years.",
          "name": "Neha Gupta",
          "title": "Entrepreneur, Age 35",
          "result": "Lost 11kg in 4 months"
        }}
      ]],
      "trust_badges": ["Certified Trainers", "Women-Only Space", "Flexible Timings", "Money-Back Guarantee", "200+ Members"]
    }},
    "how_it_works": [
      {{
        "step": 1,
        "title": "Book Your Free Trial",
        "description": "Choose your preferred time slot. We have classes from 6 AM to 10 PM daily.",
        "outcome": "Experience our gym and community risk-free"
      }},
      {{
        "step": 2,
        "title": "Get Your Custom Plan",
        "description": "Our trainer assesses your fitness level, goals, and creates a personalized workout and nutrition plan.",
        "outcome": "Know exactly what to do to reach your goals"
      }},
      {{
        "step": 3,
        "title": "Start Your Transformation",
        "description": "Work out 4-5 times a week with guidance, support, and accountability from trainers and fellow members.",
        "outcome": "See visible results in 30 days"
      }},
      {{
        "step": 4,
        "title": "Achieve Your Goal",
        "description": "Track progress weekly with body measurements and photos. Adjust plan as needed. Celebrate milestones.",
        "outcome": "Reach your target weight and maintain it"
      }}
    ]],
    "offer": {{
      "headline": "Special Offer: First Month at 50% Off",
      "price": "₹1,999 (Regular ₹3,999/month)",
      "whats_included": [
        "Unlimited gym access (6 AM-10 PM daily)",
        "Personalized workout plan",
        "Nutrition guidance and meal plans",
        "Body composition analysis (monthly)",
        "Access to women-only WhatsApp community",
        "Free fitness assessment (worth ₹1,500)"
      ]],
      "guarantee": "90-Day Money-Back Guarantee: If you don't see results in 90 days, we'll refund 100% of your fees. No questions asked."
    }},
    "urgency": {{
      "message": "⚠️ Only 10 Trial Slots Available This Week",
      "deadline": "Offer expires Sunday, 11:59 PM",
      "loss_aversion": "Don't wait another month to start. Every day you delay is another day away from your goal. Women who start today are 5x more likely to achieve their goals than those who 'think about it'."
    }},
    "faq": [
      {{
        "question": "I've tried gyms before and quit. How is this different?",
        "answer": "We get it. 67% of gym memberships go unused. That's why we focus on three things: flexible timings (so you can always find time), women-only environment (so you feel comfortable), and community support (so you stay motivated). Plus, our money-back guarantee means zero risk."
      }},
      {{
        "question": "I'm a complete beginner. Will I fit in?",
        "answer": "Absolutely! 60% of our members were beginners when they joined. We have separate beginner-friendly classes and trainers who specialize in working with first-timers. You'll never feel lost or intimidated."
      }},
      {{
        "question": "What if I can't come regularly due to my work schedule?",
        "answer": "That's exactly why we're open 6 AM-10 PM daily. Come before work, during lunch, or after dinner. We have members who work night shifts, travel frequently, and have unpredictable schedules. You'll find a time that works."
      }},
      {{
        "question": "Is ₹3,999/month worth it?",
        "answer": "Break it down: ₹133/day. Less than a Starbucks coffee. For that, you get unlimited access, personal training, nutrition guidance, and a supportive community. Our members say it's the best investment they've made in themselves."
      }},
      {{
        "question": "What's the cancellation policy?",
        "answer": "Cancel anytime with 30 days notice. No long-term contracts. No hidden fees. If you're not happy in the first 90 days, we'll refund 100% of your money."
      }}
    ]],
    "final_cta": {{
      "headline": "Ready to Transform Your Body and Life?",
      "subheadline": "Join 200+ women who've already started their journey. Your future self will thank you.",
      "cta_text": "Book My FREE Trial Class Now",
      "cta_subtext": "⚡ Only 10 spots left this week • 💳 No credit card required • ✅ 90-day money-back guarantee"
    }},
    "form_fields": ["name", "phone", "email", "preferred_time"],
    "form_headline": "Book Your FREE Trial Class (Worth ₹500)",
    "form_privacy": "🔒 Your information is 100% secure. We'll never spam you or share your details."
  }}
}}

═══════════════════════════════════════════════════════════════
🎯 NOW CREATE LANDING PAGE FOR THIS BUSINESS
═══════════════════════════════════════════════════════════════

Follow the 20 GOLDEN RULES above.
Study the FEW-SHOT EXAMPLE and match that quality.
Be SPECIFIC to {business_type} in {location}.
Use the USP: {usp}
Reference the top content: {top_content}

Make it:
- BENEFIT-DRIVEN (not feature-focused)
- SPECIFIC (numbers, timeframes, outcomes)
- CREDIBLE (realistic promises with proof)
- URGENT (limited time, scarcity, FOMO)
- CONVERSION-OPTIMIZED (clear path to action)

Return this EXACT JSON structure:
{{
  "landing_page": {{
    "hero": {{
      "headline": "Benefit-driven headline under 12 words with specific outcome",
      "subheadline": "Supporting text that creates curiosity and social proof (15-25 words)",
      "description": "2-3 sentences about what you offer, why it matters, and what makes you different",
      "cta_text": "Action-oriented button text (3-5 words)",
      "cta_subtext": "Risk reversal and urgency (under 15 words)"
    }},
    "value_propositions": [
      {{
        "benefit": "Specific benefit statement with outcome",
        "outcome": "What result they get",
        "timeframe": "How quickly",
        "icon_suggestion": "Icon to represent this benefit"
      }}
    ]],
    "social_proof": {{
      "credibility": "Years, customers, results, media mentions - specific numbers",
      "testimonials": [
        {{
          "quote": "Specific testimonial with results and emotional impact (2-3 sentences)",
          "name": "Realistic full name",
          "title": "Their role/situation and age",
          "result": "Specific measurable outcome"
        }}
      ]],
      "trust_badges": ["Badge 1", "Badge 2", "Badge 3", "Badge 4", "Badge 5"]
    }},
    "how_it_works": [
      {{
        "step": 1,
        "title": "Step title (3-5 words)",
        "description": "What happens in this step (1-2 sentences)",
        "outcome": "What they get from this step"
      }}
    ]],
    "offer": {{
      "headline": "Offer headline with value",
      "price": "Specific price in INR with comparison if applicable",
      "whats_included": ["Specific item 1", "Specific item 2", "Specific item 3", "Specific item 4", "Specific item 5", "Specific item 6"],
      "guarantee": "Risk reversal statement (money-back, free trial, cancel anytime)"
    }},
    "urgency": {{
      "message": "Scarcity or time-limited message",
      "deadline": "Specific deadline or reason for urgency",
      "loss_aversion": "What they lose by not acting now (2-3 sentences)"
    }},
    "faq": [
      {{
        "question": "Common objection as question",
        "answer": "Trust-building answer that removes friction (2-3 sentences with proof)"
      }}
    ]],
    "final_cta": {{
      "headline": "Restate main benefit",
      "subheadline": "Social proof and risk reversal",
      "cta_text": "Strong action button text",
      "cta_subtext": "Urgency + risk reversal + social proof"
    }},
    "form_fields": ["name", "phone", "email"],
    "form_headline": "What they get by filling the form (include value)",
    "form_privacy": "Privacy assurance with emoji"
  }}
}}

CRITICAL: Make it SPECIFIC to {business_type} in {location}. Use persuasive, conversion-focused language. Include actual prices, offers, and timings if relevant.

Return ONLY valid JSON. No markdown, no explanations.
"""
