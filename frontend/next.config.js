/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',

  // Enable React strict mode for catching bugs early
  reactStrictMode: true,

  // Optimize images (if used)
  images: {
    formats: ['image/avif', 'image/webp'],
  },

  // Compiler optimizations
  compiler: {
    // Remove console.log in production
    removeConsole: process.env.NODE_ENV === 'production',
  },

  // Experimental features for better performance
  experimental: {
    // Optimize package imports
    optimizePackageImports: ['@heroicons/react'],
  },
}

module.exports = nextConfig
