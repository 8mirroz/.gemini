// AfterAgent.js - Lifecycle hook executed after agent completes
// Purpose: Cleanup, telemetry, and state persistence

const fs = require('fs');
const path = require('path');

/**
 * Post-execution cleanup and telemetry hook
 * Runs after every agent invocation
 */
async function afterAgent(context) {
    const actions = [];

    // 1. Save checkpoint for long-running tasks
    if (context.operationCount && context.operationCount > 10) {
        const checkpointPath = path.join(
            __dirname,
            '../workflows/checkpoints',
            `checkpoint_${Date.now()}.json`
        );

        const checkpoint = {
            timestamp: new Date().toISOString(),
            taskName: context.taskName,
            operationCount: context.operationCount,
            state: context.state || {},
            nextStep: context.nextStep || null
        };

        try {
            fs.mkdirSync(path.dirname(checkpointPath), { recursive: true });
            fs.writeFileSync(checkpointPath, JSON.stringify(checkpoint, null, 2));
            console.log(`[AfterAgent] Checkpoint saved: ${checkpointPath}`);
            actions.push({ name: 'Checkpoint', status: 'SAVED', path: checkpointPath });
        } catch (error) {
            console.error(`[AfterAgent] Failed to save checkpoint:`, error.message);
            actions.push({ name: 'Checkpoint', status: 'FAILED', error: error.message });
        }
    }

    // 2. Generate telemetry summary
    const telemetry = {
        timestamp: new Date().toISOString(),
        taskName: context.taskName,
        duration: context.duration || 0,
        tokensUsed: context.tokensUsed || 0,
        model: context.model || 'unknown',
        success: context.success !== false
    };

    const telemetryPath = path.join(__dirname, '../../telemetry/telemetry.json');

    try {
        let telemetryData = [];
        if (fs.existsSync(telemetryPath)) {
            telemetryData = JSON.parse(fs.readFileSync(telemetryPath, 'utf8'));
        }

        telemetryData.push(telemetry);

        // Keep only last 100 entries
        if (telemetryData.length > 100) {
            telemetryData = telemetryData.slice(-100);
        }

        fs.mkdirSync(path.dirname(telemetryPath), { recursive: true });
        fs.writeFileSync(telemetryPath, JSON.stringify(telemetryData, null, 2));
        console.log(`[AfterAgent] Telemetry updated`);
        actions.push({ name: 'Telemetry', status: 'UPDATED', entries: telemetryData.length });
    } catch (error) {
        console.error(`[AfterAgent] Failed to update telemetry:`, error.message);
        actions.push({ name: 'Telemetry', status: 'FAILED', error: error.message });
    }

    // 3. Cleanup temporary files (if any)
    if (context.tempFiles && context.tempFiles.length > 0) {
        context.tempFiles.forEach(file => {
            try {
                if (fs.existsSync(file)) {
                    fs.unlinkSync(file);
                    console.log(`[AfterAgent] Cleaned up temp file: ${file}`);
                    actions.push({ name: 'Cleanup', status: 'DELETED', file });
                }
            } catch (error) {
                console.error(`[AfterAgent] Failed to delete ${file}:`, error.message);
            }
        });
    }

    // 4. Log workflow completion
    console.log('[AfterAgent] Workflow completed:', context.taskName || 'Unknown');
    actions.push({
        name: 'Workflow End',
        status: 'INFO',
        task: context.taskName,
        timestamp: new Date().toISOString()
    });

    return {
        success: true,
        actions,
        timestamp: new Date().toISOString()
    };
}

module.exports = { afterAgent };
