/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: {
        void: '#0a0a0f',
        surface: '#141419',
        'surface-hover': '#1c1c24',
        border: '#2a2a35',
        'text-primary': '#e8e8ed',
        'text-secondary': '#8b8b99',
        'text-dim': '#55556a',
        volt: '#c8ff00',
        'volt-dim': '#a3cc00',
        ember: '#ff6b35',
        ice: '#00d4ff',
      },
      fontFamily: {
        display: ['"Clash Display"', 'sans-serif'],
        body: ['Switzer', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
    },
  },
  plugins: [require('@tailwindcss/typography')],
};
