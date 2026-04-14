import { useState, useEffect, useRef } from 'react';
import { Send, Phone, MoreVertical, Check, CheckCheck } from 'lucide-react';
import { api } from '../api/client';

export default function WhatsAppSimulator({ context, campaignId }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [currentStep, setCurrentStep] = useState(null);
  const [typing, setTyping] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    const flow = context?.whatsapp_bot?.whatsapp_flow || context?.whatsapp_flow || [];
    if (flow.length > 0) {
      const greetStep = flow.find(s => s.step === 'greet') || flow[0];
      setMessages([{
        type: 'bot',
        text: greetStep.message,
        options: greetStep.options || [],
        time: new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: true }),
      }]);
      setCurrentStep(greetStep.step);
    }
  }, [context]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, typing]);

  const handleSend = async (text) => {
    const msgText = text || input;
    if (!msgText.trim()) return;

    const now = new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: true });
    setMessages(prev => [...prev, { type: 'user', text: msgText, time: now }]);
    setInput('');
    setTyping(true);

    try {
      const response = await api.simulateWhatsApp(campaignId, msgText, currentStep);
      setTimeout(() => {
        setTyping(false);
        setMessages(prev => [...prev, {
          type: 'bot',
          text: response.data.bot_message,
          options: response.data.options,
          time: new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: true }),
        }]);
        setCurrentStep(response.data.next_step);
      }, 800 + Math.random() * 700);
    } catch (error) {
      setTyping(false);
      console.error('WhatsApp simulation error:', error);
    }
  };

  if (!context?.whatsapp_flow && !context?.whatsapp_bot?.whatsapp_flow) {
    return (
      <div className="card p-12 text-center animate-fade-in">
        <span className="text-4xl mb-4 block">💬</span>
        <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>No WhatsApp Bot Yet</h3>
        <p className="text-sm" style={{ color: 'var(--text-muted)' }}>Bot flow is still being generated...</p>
      </div>
    );
  }

  const businessName = context?.whatsapp_bot?.business_info?.name || context?.business_name || 'Business';

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="card p-5 flex items-center gap-3">
        <span className="text-2xl">💬</span>
        <div>
          <h2 className="text-xl font-bold" style={{ color: 'var(--text-primary)' }}>WhatsApp Bot Simulator</h2>
          <p className="text-xs" style={{ color: 'var(--text-muted)' }}>Test the conversation flow interactively</p>
        </div>
      </div>

      {/* Phone frame */}
      <div className="flex justify-center">
        <div
          className="w-full max-w-sm rounded-3xl overflow-hidden"
          style={{
            boxShadow: 'var(--shadow-xl)',
            border: '1px solid var(--border)',
          }}
        >
          {/* WhatsApp header */}
          <div
            className="px-4 py-3 flex items-center gap-3"
            style={{ background: '#075E54' }}
          >
            <div className="w-10 h-10 rounded-full flex items-center justify-center bg-white/20 text-white font-bold text-sm">
              {businessName.charAt(0)}
            </div>
            <div className="flex-1">
              <h3 className="text-white font-semibold text-sm">{businessName}</h3>
              <p className="text-green-200 text-[11px]">
                {typing ? 'typing...' : 'online'}
              </p>
            </div>
            <div className="flex items-center gap-4 text-white/70">
              <Phone className="w-4 h-4" />
              <MoreVertical className="w-4 h-4" />
            </div>
          </div>

          {/* Chat area */}
          <div className="wa-bg h-[440px] overflow-y-auto px-3 py-3 space-y-2">
            {/* Date badge */}
            <div className="flex justify-center mb-2">
              <span
                className="text-[10px] px-3 py-1 rounded-lg font-medium"
                style={{
                  background: 'rgba(255,255,255,0.08)',
                  color: 'rgba(255,255,255,0.5)',
                }}
              >
                Today
              </span>
            </div>

            {messages.map((msg, idx) => (
              <div key={idx} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
                <div className="max-w-[85%]">
                  <div
                    className="px-3 py-2 rounded-xl text-sm relative"
                    style={{
                      background: msg.type === 'user' ? '#005C4B' : '#202C33',
                      color: '#E9EDEF',
                      borderTopRightRadius: msg.type === 'user' ? '4px' : '12px',
                      borderTopLeftRadius: msg.type === 'user' ? '12px' : '4px',
                    }}
                  >
                    <p className="text-[13px] leading-relaxed whitespace-pre-line">{msg.text}</p>
                    <div className="flex items-center justify-end gap-1 mt-1">
                      <span className="text-[10px] opacity-50">{msg.time}</span>
                      {msg.type === 'user' && (
                        <CheckCheck className="w-3.5 h-3.5" style={{ color: '#53BDEB' }} />
                      )}
                    </div>
                  </div>

                  {/* Options */}
                  {msg.options && msg.type === 'bot' && (
                    <div className="mt-1.5 space-y-1">
                      {msg.options.map((option, i) => (
                        <button
                          key={i}
                          onClick={() => handleSend(option)}
                          className="block w-full text-left px-3 py-2 rounded-xl text-[12px] font-medium transition-all duration-200 hover:scale-[1.01]"
                          style={{
                            background: '#202C33',
                            color: '#00A884',
                            border: '1px solid rgba(0, 168, 132, 0.3)',
                          }}
                          onMouseEnter={e => {
                            e.target.style.background = '#2A3942';
                            e.target.style.borderColor = 'rgba(0, 168, 132, 0.6)';
                          }}
                          onMouseLeave={e => {
                            e.target.style.background = '#202C33';
                            e.target.style.borderColor = 'rgba(0, 168, 132, 0.3)';
                          }}
                        >
                          {option}
                        </button>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {/* Typing indicator */}
            {typing && (
              <div className="flex justify-start">
                <div
                  className="px-4 py-3 rounded-xl"
                  style={{ background: '#202C33' }}
                >
                  <div className="flex items-center gap-1">
                    <span className="typing-dot" style={{ background: '#8696A0' }} />
                    <span className="typing-dot" style={{ background: '#8696A0' }} />
                    <span className="typing-dot" style={{ background: '#8696A0' }} />
                  </div>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          {/* Input bar */}
          <div
            className="px-3 py-2.5 flex items-center gap-2"
            style={{ background: '#1F2C34' }}
          >
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
              placeholder="Type a message"
              className="flex-1 py-2.5 px-4 rounded-full text-[13px] outline-none"
              style={{
                background: '#2A3942',
                color: '#E9EDEF',
                border: 'none',
              }}
            />
            <button
              onClick={() => handleSend()}
              className="w-10 h-10 rounded-full flex items-center justify-center transition-all duration-200 hover:scale-105"
              style={{ background: '#00A884' }}
            >
              <Send className="w-4 h-4 text-white" style={{ transform: 'rotate(-30deg) translateX(1px)' }} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
