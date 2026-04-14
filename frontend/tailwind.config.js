/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/app/**/*.{js,jsx}",
    "./src/components/**/*.{js,jsx}",
    "./src/lib/**/*.{js,jsx}"
  ],
  theme: {
    extend: {
      colors: {
        ink: "#171717",
        sand: "#f5efe5",
        brass: "#b7791f",
        rust: "#8c3b2a",
        pine: "#214b43"
      },
      boxShadow: {
        card: "0 18px 50px rgba(23, 23, 23, 0.12)"
      }
    }
  },
  plugins: []
};
