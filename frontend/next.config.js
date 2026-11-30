/** @type {import('next').NextConfig} */
const nextConfig = {
  eslint: {
    // Disable ESLint checking during production builds on CI runners
    ignoreDuringBuilds: true,
  },
  typescript: {
    ignoreBuildErrors: false,
  },
};

module.exports = nextConfig;
