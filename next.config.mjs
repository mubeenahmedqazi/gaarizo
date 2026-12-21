/** @type {import('next').NextConfig} */

// Set only when building the FRONTEND image (e.g. http://backend:4000).
// The frontend container then forwards every /api/* request to the backend
// container, so pages never talk to the database themselves.
const BACKEND_URL = process.env.BACKEND_URL;

const nextConfig = {
  output: "standalone",
  serverExternalPackages: ["@prisma/client", "bcryptjs"],
  async rewrites() {
    if (!BACKEND_URL) return [];
    return {
      beforeFiles: [{ source: "/api/:path*", destination: `${BACKEND_URL}/api/:path*` }],
    };
  },
};

export default nextConfig;
