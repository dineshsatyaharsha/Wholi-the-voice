/**
 * 🔌 CONNECTION MANAGER
 * Handles multi-region connections with automatic failover
 */

import { GLOBAL_CONFIG, getNearestRegion, getFailoverRegions } from './global-config';
import { healthCheckManager } from './health-check';
import { toast } from 'sonner';

export interface ConnectionOptions {
  preferredRegion?: string;
  maxRetries?: number;
  retryDelay?: number;
  onRegionChange?: (region: string) => void;
}

export class ConnectionManager {
  private currentRegion: string | null = null;
  private retryCount: number = 0;
  private isConnecting: boolean = false;

  /**
   * Connect to the best available region
   */
  async connect(options: ConnectionOptions = {}): Promise<any> {
    if (this.isConnecting) {
      console.warn('Connection already in progress');
      return null;
    }

    this.isConnecting = true;
    this.retryCount = 0;

    const maxRetries = options.maxRetries || GLOBAL_CONFIG.maxRetries;
    const retryDelay = options.retryDelay || GLOBAL_CONFIG.retryDelay;

    try {
      // Get nearest region based on user location
      const userTimezone = Intl.DateTimeFormat().resolvedOptions().timeZone;
      const nearestRegion = getNearestRegion(userTimezone);

      // Try preferred region first
      const preferredRegion = options.preferredRegion || nearestRegion.code;

      // Attempt connection with retries
      while (this.retryCount < maxRetries) {
        try {
          const region = this.retryCount === 0
            ? preferredRegion
            : this.getNextFailoverRegion(preferredRegion);

          if (!region) {
            throw new Error('No available regions');
          }

          console.log(`Attempting connection to ${region} (attempt ${this.retryCount + 1}/${maxRetries})`);
          toast.info(`Connecting to ${region}...`);

          const result = await this.connectToRegion(region);

          this.currentRegion = region;
          this.isConnecting = false;

          if (options.onRegionChange) {
            options.onRegionChange(region);
          }

          toast.success(`Connected to ${region}`);
          return result;

        } catch (error) {
          console.error(`Connection failed (attempt ${this.retryCount + 1}):`, error);

          this.retryCount++;

          if (this.retryCount < maxRetries) {
            toast.warning(`Connection failed, retrying in ${retryDelay / 1000}s...`);
            await this.delay(retryDelay * this.retryCount); // Exponential backoff
          }
        }
      }

      throw new Error('Failed to connect to any region');

    } catch (error) {
      this.isConnecting = false;
      toast.error('Connection failed. Please try again.');
      throw error;
    }
  }

  /**
   * Connect to a specific region
   */
  private async connectToRegion(regionCode: string): Promise<any> {
    const region = GLOBAL_CONFIG.regions.find((r) => r.code === regionCode);

    if (!region) {
      throw new Error(`Region ${regionCode} not found`);
    }

    // Check region health
    const health = healthCheckManager.getRegionHealth(regionCode);
    if (health && !health.healthy) {
      throw new Error(`Region ${regionCode} is unhealthy`);
    }

    // Make connection request
    const response = await fetch('/api/connection-details', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        region: regionCode,
        room_config: {
          agents: [{ agent_name: process.env.AGENT_NAME }],
        },
      }),
    });

    if (!response.ok) {
      throw new Error(`Connection request failed: ${response.status}`);
    }

    return await response.json();
  }

  /**
   * Get next failover region
   */
  private getNextFailoverRegion(excludeRegion: string): string | null {
    const failoverRegions = getFailoverRegions(excludeRegion);
    const healthyRegions = healthCheckManager.getHealthyRegions();

    // Find first healthy failover region
    for (const region of failoverRegions) {
      if (healthyRegions.some((hr) => hr.code === region.code)) {
        return region.code;
      }
    }

    return null;
  }

  /**
   * Reconnect to current or best available region
   */
  async reconnect(options: ConnectionOptions = {}): Promise<any> {
    console.log('Reconnecting...');
    toast.info('Reconnecting...');

    // Try current region first
    if (this.currentRegion) {
      options.preferredRegion = this.currentRegion;
    }

    return this.connect(options);
  }

  /**
   * Disconnect from current region
   */
  disconnect() {
    this.currentRegion = null;
    this.retryCount = 0;
    this.isConnecting = false;
  }

  /**
   * Get current connected region
   */
  getCurrentRegion(): string | null {
    return this.currentRegion;
  }

  /**
   * Delay helper
   */
  private delay(ms: number): Promise<void> {
    return new Promise((resolve) => setTimeout(resolve, ms));
  }
}

// Singleton instance
export const connectionManager = new ConnectionManager();
