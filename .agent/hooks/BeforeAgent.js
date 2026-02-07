// BeforeAgent.js - Lifecycle hook executed before agent starts
// Purpose: Validate environment and check prerequisites

const fs = require('fs');
const path = require('path');

/**
 * Pre-execution validation hook
 * Runs before every agent invocation
 */
async function beforeAgent(context) {
    const checks = [];

    // 1. Date/Time Check (from core-principles.md)
    const currentDate = new Date().toISOString().split('T')[0];
    console.log(`[BeforeAgent] Current date: ${currentDate}`);
    checks.push({ name: 'Date Check', status: 'PASS', value: currentDate });

    // 2. Environment Variables Validation
    const requiredEnvVars = ['NODE_ENV'];
    const missingVars = requiredEnvVars.filter(v => !process.env[v]);

    if (missingVars.length > 0) {
        console.warn(`[BeforeAgent] Missing env vars: ${missingVars.join(', ')}`);
        checks.push({ name: 'Env Vars', status: 'WARN', missing: missingVars });
    } else {
        checks.push({ name: 'Env Vars', status: 'PASS' });
    }

    // 3. Check for .env file in project (if in workspace)
    if (context.workspaceRoot) {
        const envPath = path.join(context.workspaceRoot, '.env');
        const envExists = fs.existsSync(envPath);

        if (!envExists) {
            console.warn(`[BeforeAgent] No .env file found at ${envPath}`);
            checks.push({ name: '.env File', status: 'WARN', path: envPath });
        } else {
            checks.push({ name: '.env File', status: 'PASS', path: envPath });
        }
    }

    // 4. Log workflow start
    console.log('[BeforeAgent] Starting workflow:', context.taskName || 'Unknown');
    checks.push({
        name: 'Workflow Start',
        status: 'INFO',
        task: context.taskName,
        timestamp: new Date().toISOString()
    });

    // Return validation results
    return {
        success: true,
        checks,
        timestamp: new Date().toISOString()
    };
}

module.exports = { beforeAgent };
