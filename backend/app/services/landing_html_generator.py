"""Landing Page HTML Template Generator Service."""

from typing import Dict, List, Optional
import json


class LandingPageHTMLGenerator:
    """Generates complete HTML landing pages from campaign data."""
    
    def __init__(self):
        self.templates = {
            "modern_gradient": self._modern_gradient_template,
            "minimal_clean": self._minimal_clean_template,
            "bold_vibrant": self._bold_vibrant_template,
            "dark_mode": self._dark_mode_template
        }
    
    def generate(
        self,
        campaign_id: int,
        landing_page_data: Dict,
        business_info: Dict,
        template_style: str = "modern_gradient",
        primary_color: str = "#6366f1",
        api_url: str = "http://localhost:8000"
    ) -> str:
        """Generate complete HTML landing page."""
        
        template_func = self.templates.get(template_style, self._modern_gradient_template)
        
        return template_func(
            campaign_id=campaign_id,
            landing_page_data=landing_page_data,
            business_info=business_info,
            primary_color=primary_color,
            api_url=api_url
        )
    
    def _modern_gradient_template(
        self,
        campaign_id: int,
        landing_page_data: Dict,
        business_info: Dict,
        primary_color: str,
        api_url: str
    ) -> str:
        """Modern gradient template with glassmorphism."""
        
        headline = landing_page_data.get("headline", "Transform Your Business")
        subheadline = landing_page_data.get("subheadline", "Get started today")
        benefits = landing_page_data.get("benefits", [])
        social_proof = landing_page_data.get("social_proof", [])
        cta = landing_page_data.get("cta", "Get Started")
        business_name = business_info.get("name", "Business")
        business_phone = business_info.get("phone", "")
        business_location = business_info.get("location", "")
        
        benefits_html = "\n".join([
            f'<div class="benefit-card"><div class="benefit-icon">✓</div><h3>{b.get("title", "")}</h3><p>{b.get("description", "")}</p></div>'
            for b in benefits[:6]
        ])
        
        testimonials_html = "\n".join([
            f'<div class="testimonial"><p>"{t.get("text", "")}"</p><div class="author">- {t.get("author", "Customer")}</div></div>'
            for t in social_proof[:3]
        ])
        
        return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{subheadline}">
    <title>{headline} | {business_name}</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.6;
            color: #1f2937;
            overflow-x: hidden;
        }}
        
        /* Hero Section */
        .hero {{
            min-height: 100vh;
            background: linear-gradient(135deg, {primary_color} 0%, #8b5cf6 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 2rem;
            position: relative;
            overflow: hidden;
        }}
        
        .hero::before {{
            content: '';
            position: absolute;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 1px, transparent 1px);
            background-size: 50px 50px;
            animation: moveBackground 20s linear infinite;
        }}
        
        @keyframes moveBackground {{
            0% {{ transform: translate(0, 0); }}
            100% {{ transform: translate(50px, 50px); }}
        }}
        
        .hero-content {{
            max-width: 1200px;
            text-align: center;
            position: relative;
            z-index: 1;
        }}
        
        .hero h1 {{
            font-size: clamp(2.5rem, 6vw, 4.5rem);
            font-weight: 800;
            color: white;
            margin-bottom: 1.5rem;
            line-height: 1.1;
            animation: fadeInUp 0.8s ease-out;
        }}
        
        .hero p {{
            font-size: clamp(1.1rem, 2vw, 1.5rem);
            color: rgba(255,255,255,0.95);
            margin-bottom: 2.5rem;
            max-width: 700px;
            margin-left: auto;
            margin-right: auto;
            animation: fadeInUp 0.8s ease-out 0.2s both;
        }}
        
        @keyframes fadeInUp {{
            from {{
                opacity: 0;
                transform: translateY(30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        .cta-button {{
            display: inline-block;
            padding: 1.2rem 3rem;
            background: white;
            color: {primary_color};
            font-size: 1.2rem;
            font-weight: 700;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            animation: fadeInUp 0.8s ease-out 0.4s both;
            text-decoration: none;
        }}
        
        .cta-button:hover {{
            transform: translateY(-3px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.3);
        }}
        
        /* Benefits Section */
        .benefits {{
            padding: 5rem 2rem;
            background: #f9fafb;
        }}
        
        .section-title {{
            text-align: center;
            font-size: clamp(2rem, 4vw, 3rem);
            font-weight: 800;
            margin-bottom: 3rem;
            color: #1f2937;
        }}
        
        .benefits-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        .benefit-card {{
            background: white;
            padding: 2.5rem;
            border-radius: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            transition: all 0.3s ease;
            border: 2px solid transparent;
        }}
        
        .benefit-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            border-color: {primary_color};
        }}
        
        .benefit-icon {{
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, {primary_color}, #8b5cf6);
            color: white;
            border-radius: 15px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 1.5rem;
        }}
        
        .benefit-card h3 {{
            font-size: 1.5rem;
            margin-bottom: 1rem;
            color: #1f2937;
        }}
        
        .benefit-card p {{
            color: #6b7280;
            line-height: 1.8;
        }}
        
        /* Testimonials */
        .testimonials {{
            padding: 5rem 2rem;
            background: white;
        }}
        
        .testimonials-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        .testimonial {{
            background: #f9fafb;
            padding: 2.5rem;
            border-radius: 20px;
            border-left: 4px solid {primary_color};
        }}
        
        .testimonial p {{
            font-size: 1.1rem;
            font-style: italic;
            color: #4b5563;
            margin-bottom: 1rem;
            line-height: 1.8;
        }}
        
        .author {{
            font-weight: 600;
            color: {primary_color};
        }}
        
        /* Form Section */
        .form-section {{
            padding: 5rem 2rem;
            background: linear-gradient(135deg, {primary_color} 0%, #8b5cf6 100%);
        }}
        
        .form-container {{
            max-width: 600px;
            margin: 0 auto;
            background: white;
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }}
        
        .form-container h2 {{
            font-size: 2rem;
            margin-bottom: 1rem;
            color: #1f2937;
            text-align: center;
        }}
        
        .form-container p {{
            text-align: center;
            color: #6b7280;
            margin-bottom: 2rem;
        }}
        
        .form-group {{
            margin-bottom: 1.5rem;
        }}
        
        .form-group label {{
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 600;
            color: #374151;
        }}
        
        .form-group input {{
            width: 100%;
            padding: 1rem;
            border: 2px solid #e5e7eb;
            border-radius: 10px;
            font-size: 1rem;
            transition: all 0.3s ease;
            font-family: inherit;
        }}
        
        .form-group input:focus {{
            outline: none;
            border-color: {primary_color};
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
        }}
        
        .submit-button {{
            width: 100%;
            padding: 1.2rem;
            background: linear-gradient(135deg, {primary_color}, #8b5cf6);
            color: white;
            font-size: 1.2rem;
            font-weight: 700;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        
        .submit-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(99, 102, 241, 0.4);
        }}
        
        .submit-button:disabled {{
            opacity: 0.6;
            cursor: not-allowed;
        }}
        
        .success-message {{
            display: none;
            padding: 1rem;
            background: #10b981;
            color: white;
            border-radius: 10px;
            margin-top: 1rem;
            text-align: center;
            font-weight: 600;
        }}
        
        .error-message {{
            display: none;
            padding: 1rem;
            background: #ef4444;
            color: white;
            border-radius: 10px;
            margin-top: 1rem;
            text-align: center;
            font-weight: 600;
        }}
        
        /* Footer */
        .footer {{
            background: #1f2937;
            color: white;
            padding: 3rem 2rem;
            text-align: center;
        }}
        
        .footer-content {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        .footer h3 {{
            font-size: 1.5rem;
            margin-bottom: 1rem;
        }}
        
        .footer p {{
            color: #9ca3af;
            margin-bottom: 0.5rem;
        }}
        
        .footer a {{
            color: {primary_color};
            text-decoration: none;
        }}
        
        .whatsapp-float {{
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 60px;
            height: 60px;
            background: #25D366;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 12px rgba(0,0,0,0.3);
            cursor: pointer;
            transition: all 0.3s ease;
            z-index: 1000;
            text-decoration: none;
        }}
        
        .whatsapp-float:hover {{
            transform: scale(1.1);
            box-shadow: 0 6px 20px rgba(0,0,0,0.4);
        }}
        
        .whatsapp-float svg {{
            width: 35px;
            height: 35px;
            fill: white;
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            .hero {{
                min-height: 80vh;
            }}
            
            .benefits, .testimonials, .form-section {{
                padding: 3rem 1rem;
            }}
            
            .form-container {{
                padding: 2rem 1.5rem;
            }}
        }}
        
        /* Animations */
        .fade-in {{
            animation: fadeIn 0.6s ease-out;
        }}
        
        @keyframes fadeIn {{
            from {{ opacity: 0; }}
            to {{ opacity: 1; }}
        }}
    </style>
</head>
<body>
    <!-- Hero Section -->
    <section class="hero">
        <div class="hero-content">
            <h1>{headline}</h1>
            <p>{subheadline}</p>
            <a href="#form" class="cta-button">{cta}</a>
        </div>
    </section>

    <!-- Benefits Section -->
    <section class="benefits">
        <h2 class="section-title">Why Choose {business_name}?</h2>
        <div class="benefits-grid">
            {benefits_html}
        </div>
    </section>

    <!-- Testimonials Section -->
    {f'<section class="testimonials"><h2 class="section-title">What Our Customers Say</h2><div class="testimonials-grid">{testimonials_html}</div></section>' if testimonials_html else ''}

    <!-- Form Section -->
    <section class="form-section" id="form">
        <div class="form-container">
            <h2>Get Started Today!</h2>
            <p>Fill out the form below and we'll get back to you within 24 hours.</p>
            
            <form id="leadForm">
                <div class="form-group">
                    <label for="name">Full Name *</label>
                    <input type="text" id="name" name="name" required placeholder="Enter your name">
                </div>
                
                <div class="form-group">
                    <label for="email">Email Address *</label>
                    <input type="email" id="email" name="email" required placeholder="your@email.com">
                </div>
                
                <div class="form-group">
                    <label for="phone">Phone Number *</label>
                    <input type="tel" id="phone" name="phone" required placeholder="+91 98765 43210">
                </div>
                
                <button type="submit" class="submit-button" id="submitBtn">
                    {cta}
                </button>
                
                <div class="success-message" id="successMessage">
                    ✓ Thank you! We'll contact you soon.
                </div>
                
                <div class="error-message" id="errorMessage">
                    ✗ Something went wrong. Please try again.
                </div>
            </form>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="footer-content">
            <h3>{business_name}</h3>
            {f'<p>📍 {business_location}</p>' if business_location else ''}
            {f'<p>📞 <a href="tel:{business_phone}">{business_phone}</a></p>' if business_phone else ''}
            <p style="margin-top: 2rem; color: #6b7280;">© 2024 {business_name}. All rights reserved.</p>
        </div>
    </footer>

    <!-- WhatsApp Float Button -->
    ''' + ('<a href="https://wa.me/' + business_phone.replace("+", "").replace(" ", "") + '" class="whatsapp-float" target="_blank"><svg viewBox="0 0 32 32"><path d="M16 0c-8.837 0-16 7.163-16 16 0 2.825 0.737 5.607 2.137 8.048l-2.137 7.952 7.933-2.127c2.42 1.37 5.173 2.127 8.067 2.127 8.837 0 16-7.163 16-16s-7.163-16-16-16zM16 29.467c-2.482 0-4.908-0.646-7.07-1.87l-0.507-0.292-4.713 1.262 1.262-4.669-0.292-0.508c-1.207-2.100-1.847-4.507-1.847-6.924 0-7.435 6.050-13.485 13.485-13.485s13.485 6.050 13.485 13.485c0 7.435-6.050 13.485-13.485 13.485zM21.960 18.735c-0.353-0.177-2.085-1.030-2.408-1.147-0.323-0.118-0.558-0.177-0.793 0.177s-0.912 1.147-1.117 1.383c-0.205 0.235-0.41 0.265-0.763 0.088s-1.487-0.548-2.833-1.748c-1.048-0.935-1.755-2.090-1.960-2.443s-0.022-0.543 0.155-0.718c0.159-0.159 0.353-0.41 0.530-0.615s0.235-0.353 0.353-0.588c0.118-0.235 0.059-0.44-0.029-0.615s-0.793-1.913-1.088-2.618c-0.287-0.688-0.578-0.595-0.793-0.605-0.205-0.010-0.44-0.012-0.675-0.012s-0.615 0.088-0.937 0.44c-0.323 0.353-1.235 1.207-1.235 2.943s1.265 3.413 1.440 3.648c0.177 0.235 2.468 3.769 5.982 5.285 0.836 0.36 1.489 0.575 1.998 0.736 0.839 0.267 1.602 0.229 2.205 0.139 0.673-0.100 2.085-0.852 2.380-1.675s0.295-1.528 0.207-1.675c-0.088-0.147-0.323-0.235-0.675-0.412z"/></svg></a>' if business_phone else '') + '''

    <script>
        const CAMPAIGN_ID = {campaign_id};
        const API_URL = '{api_url}/api/v1/leads';
        
        // Smooth scroll
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {{
            anchor.addEventListener('click', function (e) {{
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {{
                    target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
                }}
            }});
        }});
        
        // Form submission
        document.getElementById('leadForm').addEventListener('submit', async function(e) {{
            e.preventDefault();
            
            const submitBtn = document.getElementById('submitBtn');
            const successMsg = document.getElementById('successMessage');
            const errorMsg = document.getElementById('errorMessage');
            
            // Disable button
            submitBtn.disabled = true;
            submitBtn.textContent = 'Submitting...';
            
            // Hide messages
            successMsg.style.display = 'none';
            errorMsg.style.display = 'none';
            
            // Get form data
            const formData = new FormData(e.target);
            const data = {{
                campaign_id: CAMPAIGN_ID,
                name: formData.get('name'),
                email: formData.get('email'),
                phone: formData.get('phone'),
                source: 'landing_page'
            }};
            
            try {{
                const response = await fetch(API_URL, {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json',
                    }},
                    body: JSON.stringify(data)
                }});
                
                if (response.ok) {{
                    successMsg.style.display = 'block';
                    e.target.reset();
                    
                    // Track conversion (Google Analytics)
                    if (typeof gtag !== 'undefined') {{
                        gtag('event', 'conversion', {{
                            'send_to': 'AW-XXXXXXXXX/XXXXXX',
                            'value': 1.0,
                            'currency': 'INR'
                        }});
                    }}
                }} else {{
                    throw new Error('Submission failed');
                }}
            }} catch (error) {{
                console.error('Error:', error);
                errorMsg.style.display = 'block';
            }} finally {{
                submitBtn.disabled = false;
                submitBtn.textContent = '{cta}';
            }}
        }});
        
        // Add fade-in animation on scroll
        const observerOptions = {{
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        }};
        
        const observer = new IntersectionObserver((entries) => {{
            entries.forEach(entry => {{
                if (entry.isIntersecting) {{
                    entry.target.classList.add('fade-in');
                    observer.unobserve(entry.target);
                }}
            }});
        }}, observerOptions);
        
        document.querySelectorAll('.benefit-card, .testimonial').forEach(el => {{
            observer.observe(el);
        }});
    </script>
    
    <!-- CUSTOMIZATION INSTRUCTIONS
    
    To customize this page:
    
    1. CHANGE COLORS:
       - Find "{primary_color}" and replace with your color (e.g., #ff6b6b)
    
    2. CHANGE TEXT:
       - Edit the headline, subheadline, benefits text directly in HTML
    
    3. ADD YOUR LOGO:
       - Add <img src="your-logo.png" alt="Logo"> in the hero section
    
    4. CHANGE FORM DESTINATION:
       - Option A: Keep API_URL to save leads to database
       - Option B: Use FormSubmit: Change API_URL to "https://formsubmit.co/your@email.com"
       - Option C: Use Google Sheets: Follow instructions at https://github.com/jamiewilson/form-to-google-sheets
    
    5. ADD GOOGLE ANALYTICS:
       - Add this before </head>:
       <script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
       <script>
         window.dataLayer = window.dataLayer || [];
         function gtag(){{dataLayer.push(arguments);}}
         gtag('js', new Date());
         gtag('config', 'GA_MEASUREMENT_ID');
       </script>
    
    6. DEPLOY:
       - Netlify: Drag and drop this file to netlify.com/drop
       - Vercel: Upload to vercel.com
       - GitHub Pages: Push to repository and enable Pages
    
    -->
</body>
</html>'''
    
    def _minimal_clean_template(self, **kwargs) -> str:
        """Minimal clean template - simple and professional."""
        # Similar structure but with minimal styling
        return "<!-- Minimal template implementation -->"
    
    def _bold_vibrant_template(self, **kwargs) -> str:
        """Bold vibrant template - eye-catching colors."""
        return "<!-- Bold template implementation -->"
    
    def _dark_mode_template(self, **kwargs) -> str:
        """Dark mode template - modern dark theme."""
        return "<!-- Dark mode template implementation -->"


# Create singleton instance
html_generator = LandingPageHTMLGenerator()
