/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./*.html",
    "./src/**/*.{js,ts,jsx,tsx,html}",
    "./components/**/*.{js,ts,jsx,tsx,html}"
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        primary: "#b10e6b",
        "primary-container": "#d23284",
        "primary-fixed": "#ffd9e4",
        "primary-fixed-dim": "#ffb0cd",
        "on-primary": "#ffffff",
        "on-primary-container": "#fffbff",
        "on-primary-fixed": "#3e0022",
        "on-primary-fixed-variant": "#8c0053",
        "inverse-primary": "#ffb0cd",

        secondary: "#795649",
        "secondary-container": "#ffd0bf",
        "secondary-fixed": "#ffdbce",
        "secondary-fixed-dim": "#eabdac",
        "on-secondary": "#ffffff",
        "on-secondary-container": "#7a574a",
        "on-secondary-fixed": "#2d150b",
        "on-secondary-fixed-variant": "#5f3f33",

        tertiary: "#38645c",
        "tertiary-container": "#517d75",
        "tertiary-fixed": "#bdece2",
        "tertiary-fixed-dim": "#a2d0c6",
        "on-tertiary": "#ffffff",
        "on-tertiary-container": "#f4fffb",
        "on-tertiary-fixed": "#00201c",
        "on-tertiary-fixed-variant": "#224e47",

        surface: "#fff8f8",
        "surface-dim": "#f1d2dc",
        "surface-bright": "#fff8f8",
        "surface-container-lowest": "#ffffff",
        "surface-container-low": "#fff0f3",
        "surface-container": "#ffe8ee",
        "surface-container-high": "#ffe0ea",
        "surface-container-highest": "#fadae4",
        "surface-variant": "#fadae4",
        "surface-tint": "#b4136d",
        "on-surface": "#28161d",
        "on-surface-variant": "#574048",
        "inverse-surface": "#3f2b32",
        "inverse-on-surface": "#ffecf1",

        background: "#fff8f8",
        "on-background": "#28161d",

        outline: "#8b7079",
        "outline-variant": "#debec8",

        error: "#ba1a1a",
        "error-container": "#ffdad6",
        "on-error": "#ffffff",
        "on-error-container": "#93000a",

        // Specialized luxury brand accents
        "rosegold": "#E5B8A8",
        "lilac": "#EDE9FE",
        "aqua": "#CCFBF1"
      },
      borderRadius: {
        DEFAULT: "1rem",
        sm: "0.5rem",
        md: "1.5rem",
        lg: "2rem",
        xl: "3rem",
        full: "9999px"
      },
      spacing: {
        "space-xs": "0.375rem",
        "space-sm": "0.75rem",
        "space-md": "1.25rem",
        "space-lg": "2rem",
        "space-xl": "3rem",
        gutter: "1.5rem",
        "gutter-mobile": "1rem",
        margin: "3rem",
        "margin-mobile": "1.25rem"
      },
      fontFamily: {
        sans: ["Vazirmatn", "Be Vietnam Pro", "sans-serif"],
        display: ["Plus Jakarta Sans", "Vazirmatn", "sans-serif"],
        "display-lg": ["Plus Jakarta Sans", "Vazirmatn", "sans-serif"],
        "headline-xl": ["Plus Jakarta Sans", "Vazirmatn", "sans-serif"],
        "headline-lg": ["Plus Jakarta Sans", "Vazirmatn", "sans-serif"],
        "headline-md": ["Plus Jakarta Sans", "Vazirmatn", "sans-serif"],
        "headline-sm": ["Plus Jakarta Sans", "Vazirmatn", "sans-serif"],
        "body-lg": ["Be Vietnam Pro", "Vazirmatn", "sans-serif"],
        "body-md": ["Be Vietnam Pro", "Vazirmatn", "sans-serif"],
        "body-sm": ["Be Vietnam Pro", "Vazirmatn", "sans-serif"],
        "label-lg": ["Be Vietnam Pro", "Vazirmatn", "sans-serif"],
        "label-md": ["Be Vietnam Pro", "Vazirmatn", "sans-serif"],
        "label-sm": ["Be Vietnam Pro", "Vazirmatn", "sans-serif"]
      }
    }
  },
  plugins: []
};
