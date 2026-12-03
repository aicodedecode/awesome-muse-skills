/** @type {import('next').NextConfig} */
const basePath = process.env.NEXT_PUBLIC_BASE_PATH || '';

const nextConfig = {
  output: 'export',
  ...(basePath ? { basePath, trailingSlash: true } : {}),
};

export default nextConfig;
