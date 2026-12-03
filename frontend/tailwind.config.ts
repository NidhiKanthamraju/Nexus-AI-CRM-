import type { Config } from 'tailwindcss';
const config: Config = { content: ['./app/**/*.{js,ts,jsx,tsx,mdx}','./components/**/*.{js,ts,jsx,tsx,mdx}'], theme: { extend: { colors: { ink:'#090B14', panel:'#111522', line:'#242A3A', muted:'#8992A8', accent:'#8B7CFF' }, boxShadow: { glow:'0 0 50px rgba(139,124,255,.12)' } } }, plugins: [] };
export default config;
