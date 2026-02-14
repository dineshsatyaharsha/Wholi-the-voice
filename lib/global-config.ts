/**
 * 🌍 GLOBAL CONFIGURATION
 * Multi-region deployment configuration
 */

export interface RegionConfig {
  name: string;
  code: string;
  livekitUrl: string;
  apiEndpoint: string;
  priority: number;
  healthCheckUrl: string;
}

export interface GlobalConfig {
  regions: RegionConfig[];
  primaryRegion: string;
  failoverEnabled: boolean;
  healthCheckInterval: number;
  maxRetries: number;
  retryDelay: number;
}

export const GLOBAL_CONFIG: GlobalConfig = {
  regions: [
    {
      name: "US West (Oregon)",
      code: "us-west-2",
      livekitUrl: process.env.LIVEKIT_URL_US_WEST || process.env.LIVEKIT_URL || "",
      apiEndpoint: process.env.API_ENDPOINT_US_WEST || "",
      priority: 1,
      healthCheckUrl: "/api/health",
    },
    {
      name: "EU West (Ireland)",
      code: "eu-west-1",
      livekitUrl: process.env.LIVEKIT_URL_EU_WEST || "",
      apiEndpoint: process.env.API_ENDPOINT_EU_WEST || "",
      priority: 2,
      healthCheckUrl: "/api/health",
    },
    {
      name: "Asia Pacific (Mumbai)",
      code: "ap-south-1",
      livekitUrl: process.env.LIVEKIT_URL_AP_SOUTH || "",
      apiEndpoint: process.env.API_ENDPOINT_AP_SOUTH || "",
      priority: 3,
      healthCheckUrl: "/api/health",
    },
    {
      name: "Asia Pacific (Hong Kong)",
      code: "ap-east-1",
      livekitUrl: process.env.LIVEKIT_URL_AP_EAST || "",
      apiEndpoint: process.env.API_ENDPOINT_AP_EAST || "",
      priority: 4,
      healthCheckUrl: "/api/health",
    },
  ],
  primaryRegion: process.env.PRIMARY_REGION || "us-west-2",
  failoverEnabled: process.env.FAILOVER_ENABLED !== "false",
  healthCheckInterval: parseInt(process.env.HEALTH_CHECK_INTERVAL || "30000"),
  maxRetries: parseInt(process.env.MAX_RETRIES || "3"),
  retryDelay: parseInt(process.env.RETRY_DELAY || "1000"),
};

/**
 * Get the nearest region based on user's location
 */
export function getNearestRegion(userTimezone?: string): RegionConfig {
  // Simple timezone-based region selection
  if (userTimezone) {
    if (userTimezone.includes("America")) {
      return GLOBAL_CONFIG.regions.find((r) => r.code === "us-west-2") || GLOBAL_CONFIG.regions[0];
    } else if (userTimezone.includes("Europe")) {
      return GLOBAL_CONFIG.regions.find((r) => r.code === "eu-west-1") || GLOBAL_CONFIG.regions[1];
    } else if (userTimezone.includes("Asia")) {
      return GLOBAL_CONFIG.regions.find((r) => r.code === "ap-south-1") || GLOBAL_CONFIG.regions[2];
    }
  }

  // Default to primary region
  return (
    GLOBAL_CONFIG.regions.find((r) => r.code === GLOBAL_CONFIG.primaryRegion) ||
    GLOBAL_CONFIG.regions[0]
  );
}

/**
 * Get failover regions in priority order
 */
export function getFailoverRegions(excludeRegion?: string): RegionConfig[] {
  return GLOBAL_CONFIG.regions
    .filter((r) => r.code !== excludeRegion && r.livekitUrl)
    .sort((a, b) => a.priority - b.priority);
}
