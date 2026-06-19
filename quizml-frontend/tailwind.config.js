/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      fontFamily: {
        display:    ['"Plus Jakarta Sans"', 'sans-serif'],
        'body-md':  ['"Plus Jakarta Sans"', 'sans-serif'],
        'body-lg':  ['"Plus Jakarta Sans"', 'sans-serif'],
        'label-mono': ['"JetBrains Mono"', 'monospace'],
        'label-sm':   ['"JetBrains Mono"', 'monospace'],
      },
      fontSize: {
        'display':      ['48px', { lineHeight: '56px', letterSpacing: '-0.02em', fontWeight: '800' }],
        'headline-lg':  ['32px', { lineHeight: '40px', fontWeight: '800' }],
        'headline-lg-mobile': ['24px', { lineHeight: '32px', fontWeight: '800' }],
        'headline-md':  ['24px', { lineHeight: '32px', fontWeight: '700' }],
        'body-lg':      ['18px', { lineHeight: '28px', fontWeight: '500' }],
        'body-md':      ['16px', { lineHeight: '24px', fontWeight: '400' }],
        'label-mono':   ['14px', { lineHeight: '20px', letterSpacing: '0.05em', fontWeight: '500' }],
        'label-sm':     ['12px', { lineHeight: '16px', fontWeight: '500' }],
      },
      colors: {
        // ── Eureka Quiz LIGHT — Neo-brutalism, saturated accents ──
        'primary':                    '#00d9a3',  // mint saturated
        'on-primary':                 '#ffffff',
        'primary-container':          '#baffe9',  // mint pale (untuk pilihan jawaban)
        'on-primary-container':       '#00543d',
        'primary-fixed':              '#00d9a3',
        'primary-fixed-dim':          '#00b386',
        'on-primary-fixed':           '#ffffff',
        'on-primary-fixed-variant':   '#00543d',

        'secondary':                  '#8b5cf6',  // lavender saturated
        'on-secondary':               '#ffffff',
        'secondary-container':        '#e4d9ff',
        'on-secondary-container':     '#4527a0',
        'secondary-fixed':            '#8b5cf6',
        'secondary-fixed-dim':        '#7c4dff',
        'on-secondary-fixed':         '#ffffff',
        'on-secondary-fixed-variant': '#4527a0',

        'tertiary':                   '#f5a623',  // amber saturated
        'on-tertiary':                '#ffffff',
        'tertiary-container':         '#ffe1ad',
        'on-tertiary-container':      '#7a4a00',
        'tertiary-fixed':             '#f5a623',
        'tertiary-fixed-dim':         '#e0950f',
        'on-tertiary-fixed':          '#ffffff',
        'on-tertiary-fixed-variant':  '#7a4a00',

        'error':                      '#ef4444',
        'on-error':                   '#ffffff',
        'error-container':            '#ffd9d6',
        'on-error-container':         '#7a1d1d',

        // ── Surfaces — warm off-white base ──
        'background':                 '#f5f3ef',
        'on-background':              '#131313',
        'surface':                    '#ffffff',
        'surface-dim':                '#f5f3ef',
        'surface-bright':             '#ffffff',
        'surface-variant':            '#e8e4dc',
        'surface-container-lowest':   '#ffffff',
        'surface-container-low':      '#fbfaf7',
        'surface-container':          '#f3f1ec',
        'surface-container-high':     '#ebe8e1',
        'surface-container-highest':  '#e3dfd6',
        'on-surface':                 '#131313',
        'on-surface-variant':         '#5c5750',
        'outline':                    '#8a857c',
        'outline-variant':            '#d6d1c7',
        'inverse-surface':            '#131313',
        'inverse-on-surface':         '#f5f3ef',
        'inverse-primary':            '#00d9a3',
        'surface-tint':               '#00d9a3',
      },
      spacing: {
        'xs':             '8px',
        'sm':             '16px',
        'md':             '24px',
        'lg':             '32px',
        'xl':             '48px',
        'gutter':         '20px',
        'margin-mobile':  '16px',
        'margin-desktop': '40px',
      },
      borderRadius: {
        DEFAULT: '0.25rem',
        lg:      '0.5rem',
        xl:      '0.75rem',
        full:    '9999px',
      },
      boxShadow: {
        'neo':    '4px 4px 0px 0px rgba(0,0,0,1)',
        'neo-sm': '2px 2px 0px 0px rgba(0,0,0,1)',
        'neo-lg': '6px 6px 0px 0px rgba(0,0,0,1)',
        'neo-xl': '8px 8px 0px 0px rgba(0,0,0,1)',
        'neo-t':  '0px -4px 0px 0px rgba(0,0,0,1)',
      },
      animation: {
        'fade-up':    'fadeUp 0.4s ease forwards',
        'fade-in':    'fadeIn 0.3s ease forwards',
        'bounce-dot': 'bounceDot 1.4s ease-in-out infinite',
      },
      keyframes: {
        fadeUp:    { from: { opacity: 0, transform: 'translateY(12px)' }, to: { opacity: 1, transform: 'translateY(0)' } },
        fadeIn:    { from: { opacity: 0 }, to: { opacity: 1 } },
        bounceDot: { '0%,80%,100%': { transform: 'scale(0)' }, '40%': { transform: 'scale(1)' } },
      }
    }
  },
  plugins: []
}
