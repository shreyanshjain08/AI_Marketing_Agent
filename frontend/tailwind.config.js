/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: ['selector', '[data-theme="dark"]'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
      colors: {
        brand: {
          DEFAULT: 'hsl(252, 78%, 60%)',
          hover: 'hsl(252, 78%, 52%)',
          subtle: 'var(--brand-subtle)',
          50: 'hsl(252, 80%, 96%)',
          100: 'hsl(252, 78%, 90%)',
          200: 'hsl(252, 78%, 80%)',
          300: 'hsl(252, 78%, 70%)',
          400: 'hsl(252, 78%, 65%)',
          500: 'hsl(252, 78%, 60%)',
          600: 'hsl(252, 78%, 52%)',
          700: 'hsl(252, 78%, 44%)',
          800: 'hsl(252, 78%, 36%)',
          900: 'hsl(252, 78%, 28%)',
        },
        surface: {
          primary: 'var(--bg-primary)',
          card: 'var(--bg-card)',
          elevated: 'var(--bg-elevated)',
          inset: 'var(--bg-inset)',
        },
      },
      borderRadius: {
        'xl': '16px',
        '2xl': '24px',
      },
      animation: {
        'fade-in': 'fadeIn 0.4s ease-out',
        'fade-in-up': 'fadeInUp 0.5s ease-out',
        'fade-in-scale': 'fadeInScale 0.3s ease-out',
        'bounce-in': 'bounceIn 0.5s ease-out',
        'float': 'float 3s ease-in-out infinite',
        'pulse-glow': 'pulse-glow 2s ease-in-out infinite',
        'shimmer': 'shimmer 1.5s ease-in-out infinite',
        'gradient': 'gradient-shift 8s ease-in-out infinite',
      },
    },
  },
  plugins: [],
}
