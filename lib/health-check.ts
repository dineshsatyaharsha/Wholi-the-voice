/**
 * 🏥 HEALTH CHECK SYSTEM
 * Multi-region health monitoring and failover
 */

import { GLOBAL_CONFIG, type RegionConfig } from './global-config';

interface HealthStatus {
  region: string;
  healthy: boolean;
  latency: number;
  lastCheck: number;
  errorCount: number;
}

class HealthCheckManager {
  private healthStatus: Map<string, HealthStatus> = new Map();
  private checkInterval: NodeJS.Timeout | null = null;

  constructor() {
    this.initializeHealthStatus();
  }

  private initializeHealthStatus() {
    GLOBAL_CONFIG.regions.forEach((region) => {
      this.healthStatus.set(region.code, {
        region: region.code,
        healthy: true,
        latency: 0,
        lastCheck: Date.now(),
        errorCount: 0,
      });
    });
  }

  /**
   * Start continuous health monitoring
   */
  startMonitoring() {
    if (this.checkInterval) return;

    this.checkInterval = setInterval(() => {
      this.checkAllRegions();
    }, GLOBAL_CONFIG.healthCheckInterval);

    // Initial check
    this.checkAllRegions();
  }

  /**
   * Stop health monitoring
   */
  stopMonitoring() {
    if (this.checkInterval) {
      clearInterval(this.checkInterval);
      this.checkInterval = null;
    }
  }

  /**
   * Check health of all regions
   */
  private async checkAllRegions() {
    const checks = GLOBAL_CONFIG.regions.map((region) => this.checkRegion(region));
    await Promise.allSettled(checks);
  }

  /**
   * Check health of a specific region
   */
  private async checkRegion(region: RegionConfig) {
    const startTime = Date.now();
    const status = this.healthStatus.get(region.code);

    if (!status) return;

    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 5000);

      const response = await fetch(
        `${region.apiEndpoint}${region.healthCheckUrl}`,
        {
          signal: controller.signal,
          method: 'GET',
        }
      );

      clearTimeout(timeoutId);

      const latency = Date.now() - startTime;
      const healthy = response.ok && latency < 2000;

      this.healthStatus.set(region.code, {
        ...status,
        healthy,
        latency,
        lastCheck: Date.now(),
        errorCount: healthy ? 0 : status.errorCount + 1,
      });

      if (!healthy) {
        console.warn(`Region ${region.code} unhealthy: ${response.status}, latency: ${latency}ms`);
      }
    } catch (error) {
      this.healthStatus.set(region.code, {
        ...status,
        healthy: false,
        latency: Date.now() - startTime,
        lastCheck: Date.now(),
        errorCount: status.errorCount + 1,
      });

      console.error(`Health check failed for ${region.code}:`, error);
    }
  }

  /**
   * Get health status of a specific region
   */
  getRegionHealth(regionCode: string): HealthStatus | undefined {
    return this.healthStatus.get(regionCode);
  }

  /**
   * Get all healthy regions
   */
  getHealthyRegions(): RegionConfig[] {
    return GLOBAL_CONFIG.regions.filter((region) => {
      const status = this.healthStatus.get(region.code);
      return status?.healthy && status.errorCount < 3;
    });
  }

  /**
   * Get the best available region based on health and latency
   */
  getBestRegion(preferredRegion?: string): RegionConfig | null {
    const healthyRegions = this.getHealthyRegions();

    if (healthyRegions.length === 0) {
      console.error('No healthy regions available!');
      return null;
    }

    // Try preferred region first
    if (preferredRegion) {
      const preferred = healthyRegions.find((r) => r.code === preferredRegion);
      if (preferred) return preferred;
    }

    // Sort by latency and return best
    return healthyRegions.sort((a, b) => {
      const statusA = this.healthStatus.get(a.code);
      const statusB = this.healthStatus.get(b.code);
      return (statusA?.latency || 9999) - (statusB?.latency || 9999);
    })[0];
  }

  /**
   * Get all health statuses for monitoring
   */
  getAllHealthStatuses(): HealthStatus[] {
    return Array.from(this.healthStatus.values());
  }
}

// Singleton instance
export const healthCheckManager = new HealthCheckManager();

// Auto-start monitoring in browser
if (typeof window !== 'undefined') {
  healthCheckManager.startMonitoring();
}
