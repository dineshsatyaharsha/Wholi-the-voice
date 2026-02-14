import { NextResponse } from 'next/server';

/**
 * 🏥 HEALTH CHECK ENDPOINT
 * Used by load balancers and monitoring systems
 */

export const dynamic = 'force-dynamic';
export const revalidate = 0;

export async function GET() {
  const startTime = Date.now();

  try {
    // Check critical dependencies
    const checks = {
      api: true,
      timestamp: new Date().toISOString(),
      region: process.env.AWS_REGION || 'unknown',
      version: process.env.npm_package_version || '1.0.0',
    };

    // Check environment variables
    const requiredEnvVars = [
      'LIVEKIT_API_KEY',
      'LIVEKIT_API_SECRET',
      'LIVEKIT_URL',
      'OPENAI_API_KEY',
    ];

    const missingEnvVars = requiredEnvVars.filter((key) => !process.env[key]);

    if (missingEnvVars.length > 0) {
      return NextResponse.json(
        {
          status: 'unhealthy',
          error: 'Missing environment variables',
          missing: missingEnvVars,
          checks,
        },
        { status: 503 }
      );
    }

    const responseTime = Date.now() - startTime;

    return NextResponse.json(
      {
        status: 'healthy',
        responseTime: `${responseTime}ms`,
        checks,
      },
      {
        status: 200,
        headers: {
          'Cache-Control': 'no-store, no-cache, must-revalidate',
          'X-Health-Check': 'ok',
        },
      }
    );
  } catch (error) {
    console.error('Health check failed:', error);

    return NextResponse.json(
      {
        status: 'unhealthy',
        error: error instanceof Error ? error.message : 'Unknown error',
        timestamp: new Date().toISOString(),
      },
      { status: 503 }
    );
  }
}
